from PySide6.QtWidgets import QDialog, QMessageBox, QAbstractItemView
from PySide6.QtCore import Qt

from UI.Ui_Projects_window import Ui_Projects_window

from MAIN.NameDialogWindow import Name_Dialog_window
from MAIN.TasksWindow import Tasks_window

class Projects_window(QDialog, Ui_Projects_window):
    def __init__(self, conn):
        super().__init__()
        self.setupUi(self)

        self.setWindowTitle("Менеджер проектов")

        self.create_project_pushButton.clicked.connect(self.create_project)

        self.delete_project_pushButton.clicked.connect(self.delete_project)

        self.projects_listWidget.itemDoubleClicked.connect(self.show_tasks)

        self.projects_listWidget.setSelectionMode(QAbstractItemView.MultiSelection)

        self.conn = conn
        self.load_projects()

    def show_tasks(self, item):
        project_name = item.text()
        self.tasks_window = Tasks_window(project_name, self.conn)
        self.tasks_window.setWindowModality(Qt.ApplicationModal)
        self.tasks_window.show()

    def load_projects(self):
        # Загружаем проекты из базы данных и отображаем их в списке
        self.projects_listWidget.clear()
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM projects")
        projects = cursor.fetchall()
        for project in projects:
            self.projects_listWidget.addItem(project[1])

    def create_project(self):
        # Открываем диалоговое окно для ввода названия нового проекта
        task_name_edit_dialog = Name_Dialog_window()
        if task_name_edit_dialog.exec():
            new_project_name = task_name_edit_dialog.get_task_name()
        else: 
            return
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO projects (name) VALUES (?)", (new_project_name,))
        self.conn.commit()
        self.load_projects()

    def delete_project(self):
        # Удаляем выбранный проект из базы данных и все его задачи
        selected_items = self.projects_listWidget.selectedItems()
        if selected_items:
            project_names = [item.text() for item in selected_items]
            reply = QMessageBox.question(self, 'Удаление проектов', f'Вы уверены, что хотите удалить выбранные проекты: {", ".join(project_names)}?',
                                         QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply == QMessageBox.Yes:
                cursor = self.conn.cursor()
                for project_name in project_names:
                    cursor.execute("SELECT id FROM projects WHERE name = ?", (project_name,))
                    project_id = cursor.fetchone()[0]
                    cursor.execute("DELETE FROM tasks WHERE project_id = ?", (project_id,))
                    cursor.execute("DELETE FROM projects WHERE name = ?", (project_name,))
                self.conn.commit()
                self.load_projects()