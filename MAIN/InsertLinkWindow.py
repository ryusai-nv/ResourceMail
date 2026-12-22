from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt

from UI.Ui_Insert_Link_window import Ui_Insert_Link_window
from MODULES.MessageBoxHandler import MessageBoxHandler

import webbrowser

class Insert_Link_window(QWidget, Ui_Insert_Link_window):
    def __init__(self, parent_dialog):
        super().__init__()
        self.setupUi(self)

        self.parent_dialog = parent_dialog

        self.action_confirmation_pushButton.clicked.connect(self.addLinkToCompose)
        self.check_link_pushButton.clicked.connect(self.check_link)
        self.mouse_move_active = False
        self.__old_pos = None
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def addLinkToCompose(self):
        display_text = self.display_text_lineEdit.text()
        url = self.url_lineEdit.text()
        if display_text and url:
            cursor = self.parent_dialog.description_textEdit.textCursor()
            cursor.insertHtml('<a href="{}">{}</a>'.format(url, display_text))
        self.close()

    def check_link(self):
        link = self.url_lineEdit.text()
        if not link:
            MessageBoxHandler.show_link_open_failed_error()
            return
        try:
            webbrowser.open(link)
        except Exception as e:
            MessageBoxHandler.show_invalid_link_error()

    def mousePressEvent(self, event):
        if event.buttons() == Qt.LeftButton and self.drag_all_widgets_lbl.underMouse():
            self.mouse_move_active = True
            self.__old_pos = event.globalPosition()

    def mouseMoveEvent(self, event):
        if self.mouse_move_active:
            delta = event.globalPosition() - self.__old_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.__old_pos = event.globalPosition()

    def mouseReleaseEvent(self, event):
        self.mouse_move_active = False