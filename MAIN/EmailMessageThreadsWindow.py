from PySide6.QtWidgets import QWidget, QDialog, QListWidgetItem
from PySide6.QtCore import Qt, QSize 

from UI.Ui_Email_Message_Threads_window import Ui_Email_Message_Threads_window

from MAIN.EmailDisplayMessageWindow import Email_Display_Message_window
from MAIN.EmailSendWindow import Email_Send_window
from MAIN.EmailItemWidget import Email_Item_widget

class Email_Message_Threads_window(QWidget, Ui_Email_Message_Threads_window):
    def __init__(self, threads_messages, extracted_threads, threads_category, current_theme):
        super().__init__()
        self.setupUi(self)
        self.threads_messages = threads_messages
        self.extracted_threads = extracted_threads
        self.threads_category = threads_category
        self.current_theme = current_theme
        self.email_widgets_listWidget.itemClicked.connect(self.item_clicked)
        self.setupThreads()

    def setupThreads(self):
        for extracted_thread in self.extracted_threads:
            thread_widget = Email_Item_widget(self.get_thread_by_id(extracted_thread['id'], extracted_thread['is_draft']), extracted_thread, extracted_thread['is_draft'], self.current_theme)
            list_item = QListWidgetItem()
            list_item.setSizeHint(QSize(1, 73)) # attension
            self.email_widgets_listWidget.addItem(list_item)
            self.email_widgets_listWidget.setItemWidget(list_item, thread_widget)

    def get_thread_by_id(self, thread_id, is_draft):
        for thread_message in self.threads_messages:
            if thread_message.get('id', '') == thread_id:
                return thread_message

    def item_clicked(self, item):
        item_widget = self.email_widgets_listWidget.itemWidget(item)

        if not isinstance(item_widget, Email_Item_widget): return

        if not item_widget.saved_item: return

        if item_widget.category == True:
            self.sending_window = Email_Send_window(item_widget.saved_item)
            self.sending_window.setWindowModality(Qt.ApplicationModal)
            if self.sending_window.exec() == QDialog.Accepted:
                pass
            #     get_gmail_category(self, 'drafts')
        else:
            self.display_message = Email_Display_Message_window(item_widget.saved_item, item_widget.saved_data)
            self.display_message.setWindowModality(Qt.ApplicationModal)
            self.display_message.show()