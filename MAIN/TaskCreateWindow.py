from PySide6.QtWidgets import QDialog, QFileDialog

from UI.Ui_Task_Create_window import Ui_Task_Create_window
from MODULES.MessageBoxHandler import MessageBoxHandler
from MODULES.TextEditor import TextEditor

from MAIN.CalendarDialog import Calendar_dialog

from datetime import datetime
import os

class Task_Create_window(QDialog, Ui_Task_Create_window, TextEditor):
    def __init__(self, project_name, conn):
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

        self.create_task_pushButton.clicked.connect           (self.create_task)
        self.add_attachments_pushButton.clicked.connect       (self.select_files)
        self.show_calendar_pushButton.clicked.connect         (self.show_calendar)
        
        self.attachments_names = []
        self.conn = conn
        self.project_name = project_name
        self.selected_date = None

        self.setWindowTitle("Создание задачи")

    def show_calendar(self):
        # Создаем и отображаем диалоговое окно с календарем
        calendar_dialog = Calendar_dialog(self)
        if calendar_dialog.exec() == QDialog.Accepted:
            self.selected_date = calendar_dialog.get_selected_date()


    def select_files(self):
        options = QFileDialog.Options()
        attachments_names, _ = QFileDialog.getOpenFileNames(self, "Выбрать файл", "", "All Files (*);;Текстовые файлы (*.txt)", options=options)
        if attachments_names:
            self.attachments_names.extend(attachments_names)
            for file_path in attachments_names:
                print("Выбран файл:", file_path)

    def create_task(self):
        new_task = self.task_name_lineEdit.text()

        if new_task == "":
            MessageBoxHandler.show_task_name_missing_error()
            return
        
        if self.selected_date == None:
            MessageBoxHandler.show_task_deadline_missing_error()
            return
        
        deadline_date = datetime.strptime(self.selected_date, "%Y-%m-%d").strftime("%Y-%m-%d")
        description = self.description_textEdit.toHtml()
        #Создаем задачу
        cursor = self.conn.cursor()
        cursor.execute("SELECT id FROM projects WHERE name = ?", (self.project_name,))
        project_id = cursor.fetchone()[0]

        cursor.execute("INSERT INTO tasks (project_id, task, deadline, description) VALUES (?, ?, ?, ?)",
                        (project_id, new_task, deadline_date, description))
        # Получаем ID только что созданной задачи
        self.task_id = cursor.lastrowid  

        if self.attachments_names:
            for attachment_name in self.attachments_names:
                with open(attachment_name, "rb") as file:
                    file_data = file.read()
                cursor.execute("INSERT INTO task_files (task_id, file_name, file_data) VALUES (?, ?, ?)",
                                (self.task_id, os.path.basename(attachment_name), file_data))
        self.conn.commit()
        self.accept()
        MessageBoxHandler.show_task_creation_success()