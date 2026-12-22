from PySide6.QtWidgets import QWidget, QDialog, QMessageBox, QListWidgetItem, QAbstractItemView
from PySide6.QtCore import Qt
from PySide6.QtGui import QKeyEvent

from UI.Ui_Tasks_window import Ui_Tasks_window

from MAIN.TaskCreateWindow import Task_Create_window
from MAIN.TaskDetailsWindow import Task_Details_window

from datetime import datetime

class Tasks_window(QWidget, Ui_Tasks_window):
    def __init__(self, project_name, conn):
        super().__init__()
        self.setupUi(self)

        self.project_name = project_name
        self.setWindowTitle(f"Задачи проекта: {project_name}")
        self.project_lbl.setText(f"Проект: {project_name}")
        self.task_listWidget.setSelectionMode(QAbstractItemView.MultiSelection)

        self.create_task_pushButton.clicked.connect(self.open_task_dialog)
        self.task_listWidget.itemDoubleClicked.connect(self.show_task_details)

        self.conn = conn

        self.load_tasks()
        
    def open_task_dialog(self):
        self.task_dialog = Task_Create_window(self.project_name, self.conn)
        if self.task_dialog.exec() == QDialog.Accepted:
            self.load_tasks()

    def show_task_details(self, item):
        task_name = item.data(Qt.UserRole)
        self.tasks_details = Task_Details_window(task_name, self.conn)
        if self.tasks_details.exec() == QDialog.Accepted:
            self.load_tasks()

    def load_tasks(self):
        # Загружаем задачи выбранного проекта из базы данных и отображаем их в списке
        self.task_listWidget.clear()
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT task, deadline
            FROM tasks
            JOIN projects ON tasks.project_id = projects.id
            WHERE projects.name = ?
            ORDER BY deadline
        """, (self.project_name,))
        tasks = cursor.fetchall()

        for task_name, deadline_str in tasks:
            try:
                deadline_date = datetime.strptime(deadline_str, "%Y-%m-%d")
            except ValueError:
                raise ValueError(f"time data '{deadline_str}' does not match format '%Y-%m-%d'")
            
            days_left = (deadline_date - datetime.now()).days
            
            if days_left >= 0:
                deadline_info = f" (осталось {days_left} дней)"
            else:
                deadline_info = f" (просрочено на {abs(days_left)} дней)"
            
            item = QListWidgetItem()
            item.setData(Qt.UserRole, task_name)
            item.setText(task_name + deadline_info)

            if days_left < 0:
                item.setForeground(Qt.red)
            
            self.task_listWidget.addItem(item)

    def keyPressEvent(self, event: QKeyEvent):
        selected_items = self.task_listWidget.selectedItems()
        if selected_items and event.key() == Qt.Key.Key_Delete:
            self.remove_task()
    
    def remove_task(self):
        # Создание окна с предупреждением
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Warning)
        msg_box.setWindowTitle("Подтверждение удаления")
        msg_box.setText("Вы уверены, что хотите удалить выбранные задачи?")
        msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg_box.setDefaultButton(QMessageBox.No)

        if msg_box.exec() == QMessageBox.No:
            return
    
        selected_items = self.task_listWidget.selectedItems()
        cursor = self.conn.cursor()
        for item in selected_items:
            task_name_to_remove = item.data(Qt.UserRole)
            
            # Получить task_id по имени задачи из таблицы tasks
            cursor.execute("SELECT id FROM tasks WHERE task = ?", (task_name_to_remove,))
            task_id_result = cursor.fetchone()
          
            if task_id_result:
                task_id = task_id_result[0]
                
                # Удалить записи из task_files, связанные с task_id
                cursor.execute("DELETE FROM task_files WHERE task_id = ?", (task_id,))
                
                # Удалить запись из tasks
                cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            
            # Удалить элемент из QListWidget
            self.task_listWidget.takeItem(self.task_listWidget.row(item))
        
        self.conn.commit()