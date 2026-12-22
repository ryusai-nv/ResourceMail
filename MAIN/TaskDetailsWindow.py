from PySide6.QtWidgets import QDialog, QFileDialog

from UI.Ui_Task_Details_window import Ui_Task_Details_window
from MODULES.TextEditor import TextEditor

from MAIN.CalendarDialog import  Calendar_dialog
from MAIN.NameDialogWindow import Name_Dialog_window

from datetime import datetime
import os

class Task_Details_window(QDialog, Ui_Task_Details_window, TextEditor):
    def __init__(self, task_name, conn):
        super().__init__()
        self.setupUi(self)
        self.setupFont()
        self.setupIcons()
        self.setup_key_press_event()

        self.start_set_link_window_toolButton.clicked.connect (lambda: self.start_set_link_window())
        self.edit_attachments_pushButton.clicked.connect      (lambda: self.edit_attachments_window(False))
        self.description_textEdit.selectionChanged.connect    (lambda:         self.update_text_format_buttons())
        self.font_type_comboBox.currentIndexChanged.connect   (lambda index:   self.change_font_type(index))
        self.font_size_comboBox.currentIndexChanged.connect   (lambda index:   self.change_font_size(index))
        self.bold_toolButton.toggled.connect                  (lambda checked: self.make_text_bold(checked))
        self.italic_toolButton.toggled.connect                (lambda checked: self.make_text_italic(checked))
        self.underline_toolButton.toggled.connect             (lambda checked: self.make_text_underline(checked))
        self.text_color_toolButton.clicked.connect            (lambda:         self.select_text_color())
        self.background_color_toolButton.clicked.connect      (lambda:         self.select_background_color())
        self.align_left_toolButton.clicked.connect            (lambda:         self.align_text_left())
        self.align_center_toolButton.clicked.connect          (lambda:         self.align_text_center())
        self.align_right_toolButton.clicked.connect           (lambda:         self.align_text_right())
        self.numbered_list_toolButton.clicked.connect         (lambda:         self.make_numbered_list())
        self.bulleted_list_toolButton.clicked.connect         (lambda:         self.make_bulleted_list())

        self.accept_changes_pushButton.clicked.connect        (self.accept_changes)
        self.show_calendar_pushButton.clicked.connect         (self.show_calendar)
        self.edit_task_pushButton.clicked.connect             (self.edit_task)
        self.add_attachments_pushButton.clicked.connect       (self.select_files)
        self.download_attachments_pushButton.clicked.connect  (self.download_attachments)

        self.attachments_names = []
        self.conn = conn
        self.task_name = task_name
        self.selected_date = None
    
        self.setWindowTitle(f"Детали задачи: {self.task_name}")
        self.load_task_data()

    def select_files(self):
        options = QFileDialog.Options()
        attachments_names, _ = QFileDialog.getOpenFileNames(self, "Выбрать файл", "", "All Files (*);;Текстовые файлы (*.txt)", options=options)
        if attachments_names:
            self.attachments_names.extend(attachments_names)
            for file_path in attachments_names:
                print("Выбран файл:", file_path)

    def accept_changes(self):
        new_task = self.task_name
        description = self.description_textEdit.toHtml()
        deadline_date = datetime.strptime(self.selected_date, "%Y-%m-%d").strftime("%Y-%m-%d")

        cursor = self.conn.cursor()

        # Обновляем задачу
        cursor.execute("UPDATE tasks SET task = ?, deadline = ?, description = ? WHERE id = ?",
                    (new_task, deadline_date, description, self.task_id))

        # Удаляем старые файлы задачи из базы данных
        cursor.execute("DELETE FROM task_files WHERE task_id = ?", (self.task_id,))

        # Добавляем новые файлы задачи в базу данных
        if self.attachments_names:
            for attachment_name in self.attachments_names:
                with open(attachment_name, "rb") as file:
                    file_data = file.read()
                cursor.execute("INSERT INTO task_files (task_id, file_name, file_data) VALUES (?, ?, ?)",
                            (self.task_id, os.path.basename(attachment_name), file_data))
        
        self.conn.commit()
        self.accept()

    def download_attachments(self):
        cursor_task = self.conn.cursor()
        cursor_task.execute("SELECT id FROM tasks WHERE task = ?", (self.task_name,))
        task_data = cursor_task.fetchone()
        print(task_data)
        
        if task_data is None:
            return

        task_id = task_data[0]
        cursor_files = self.conn.cursor()
        cursor_files.execute("SELECT file_name, file_data FROM task_files WHERE task_id = ?", (task_id,))
        files = cursor_files.fetchall()

        if files == []:
            return
        
        # Запрашиваем у пользователя папку для сохранения файлов
        options = QFileDialog.Options()
        directory = QFileDialog.getExistingDirectory(self, "Выберите папку для сохранения файлов", options=options)
        
        if directory:
            for file_name, file_data in files:
                file_path = os.path.join(directory, file_name)
                with open(file_path, 'wb') as file:
                    file.write(file_data)
                print(f"Файл {file_name} сохранен в {directory}")

    def edit_task(self):
        # Создаем и отображаем диалоговое окно с календарем
        task_name_edit_dialog = Name_Dialog_window()
        if task_name_edit_dialog.exec():
            new_task_name = task_name_edit_dialog.get_task_name()
        else: 
            return

        cursor = self.conn.cursor()
        cursor.execute("SELECT id FROM tasks WHERE task = ?", (self.task_name,))
        task_data = cursor.fetchone()
        
        if task_data is None:
            return

        task_id = task_data[0]
        
        cursor.execute("UPDATE tasks SET task = ? WHERE id = ?", (new_task_name, task_id))
        self.conn.commit()

        self.setWindowTitle(f"Детали задачи: {new_task_name}")

        # Сохранение нового названия в атрибуте класса для будущих изменений
        self.task_name = new_task_name

    def show_calendar(self):
        # Создаем и отображаем диалоговое окно с календарем
        calendar_dialog = Calendar_dialog(self)
        if calendar_dialog.exec() == QDialog.Accepted:
            self.selected_date = calendar_dialog.get_selected_date()

    def load_task_data(self):
        cursor_task = self.conn.cursor()
        cursor_task.execute("""
            SELECT * FROM tasks WHERE task = ?
        """, (self.task_name,))
        task_data = cursor_task.fetchone()
        
        if task_data is None:
            return
        
        self.task_id = task_data[0]

        description = task_data[4]

        self.selected_date = task_data[3]

        # Загрузка описания задачи в QTextEdit
        self.description_textEdit.setHtml(description)

        # Форматирование срока
        self.task_deadline_time_lbl.setText(f"Срок: {datetime.strptime(task_data[3], '%Y-%m-%d').strftime('%d.%m.%Y')}")

        # Загрузка списка файлов из базы данных файлов
        cursor_files = self.conn.cursor()
        cursor_files.execute("""
            SELECT file_name FROM task_files WHERE task_id = ?
        """, (task_data[0],))
        # Преобразование результата запроса из списка кортежей в список строк
        self.attachments_names = [attachments_name[0] for attachments_name in cursor_files.fetchall()]