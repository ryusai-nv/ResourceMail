from PySide6.QtWidgets import QWidget, QMenu, QAbstractItemView
from PySide6.QtCore import Qt
from PySide6.QtGui import QKeyEvent

from UI.Ui_Attachments_window import Ui_Attachments_window

import os

class Attachments_window(QWidget, Ui_Attachments_window):
    def __init__(self, parent_dialog, is_msg):
        super().__init__()
        self.setupUi(self)

        self.setWindowTitle('Вложения')
        self.parent_dialog = parent_dialog
        self.is_msg = is_msg

        self.attachments_widgets_listWidget.addItems(self.parent_dialog.attachments_names)
        self.attachments_widgets_listWidget.setSelectionMode(QAbstractItemView.MultiSelection)
        self.attachments_widgets_listWidget.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.attachments_widgets_listWidget.customContextMenuRequested.connect(self.open_menu)

    def open_menu(self, position):
        menu = QMenu()
        menu.addAction("Удалить", self.remove_attachment)
        menu.exec(self.attachments_widgets_listWidget.mapToGlobal(position))

    def remove_attachment(self):
        selected_items = self.attachments_widgets_listWidget.selectedItems()
        for item in selected_items:
            file_name_to_remove = item.text()

            if self.is_msg == True:
                for i, part in enumerate(self.parent_dialog.msg.get_payload()):
                    if part.get_filename() == os.path.basename(file_name_to_remove):
                        self.parent_dialog.msg.get_payload().pop(i)

            self.parent_dialog.attachments_names.remove(file_name_to_remove)
            self.attachments_widgets_listWidget.takeItem(self.attachments_widgets_listWidget.row(item))
    
    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key.Key_Delete:
            self.remove_attachment()