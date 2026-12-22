from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
from PySide6.QtCore import Qt, QEvent
from PySide6.QtGui import QPainter

from UI.Ui_Email_Main_window import Ui_Email_Main_window
from MODULES.Settings import Email_Main_Window_settings, Window_Frame_settings
from MODULES.library import Resource_mail
from MODULES.Styles import Styles

import sys

class Email_Main_window(QMainWindow, Ui_Email_Main_window, Email_Main_Window_settings, Window_Frame_settings, Styles, Resource_mail):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setupEmailMainWindowSettings()
        self.changeEmailMainWindowImages()
        self.setupEmailMainWindowIcons()
        self.setupTheme()
        self.create_tables()
        self.load_tasks()

    def custom_eventFilter(self, obj, event):
        if event.type() == QEvent.MouseButtonPress and event.button() == Qt.LeftButton:
            if isinstance(obj, QLabel) or isinstance(obj, QPushButton):
                category = obj.property("category")
                if category == 'sent':     self.show_sending_window()
                if not category == 'sent': self.get_gmail_category(category)

        return super().eventFilter(obj, event)
    
    def custom_paintEvent(self, event):
        if not self.background_image == None:
            painter = QPainter(self.Pages_Content_frame)
            scaled_background = self.background_image.scaled(self.Pages_Content_frame.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.drawPixmap(self.Pages_Content_frame.rect(), scaled_background)

        super().paintEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Email_Main_window()
    window.show()
    app.exec()