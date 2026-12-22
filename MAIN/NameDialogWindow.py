from PySide6.QtWidgets import QDialog

from UI.Ui_Name_Dialog_window import Ui_Name_Dialog_window

class Name_Dialog_window(QDialog, Ui_Name_Dialog_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowTitle("Введите название")

        self.accept_pushButton.clicked.connect(self.accept)
        self.cancel_pushButton.clicked.connect(self.reject)

    def get_task_name(self):
        return self.task_name_lineEdit.text()
    
    def closeEvent(self, event):
        self.reject()