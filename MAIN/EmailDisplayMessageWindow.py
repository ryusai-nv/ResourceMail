from PySide6.QtWidgets import QWidget
from UI.Ui_Email_Display_Message_window import Ui_Email_Display_Message_window

import base64
import webbrowser

class Email_Display_Message_window(QWidget, Ui_Email_Display_Message_window):
    def __init__(self, extracted_thread, message_data):
        super().__init__()
        self.setupUi(self)

        self.extracted_thread = extracted_thread
        
        # self.textEdit.anchorClicked.connect(self.openLink)
        # self.textEdit.setOpenExternalLinks(True)

        self.init_message_data()
        self.load_gmail_message()

    def init_message_data(self):
        pass

    def openLink(self, url):
        webbrowser.open(url.toString())

    def load_gmail_message(self):
        if self.extracted_thread:
            payload = self.extracted_thread.get('payload', {})
            content = self.process_message(payload)
            self.textEdit.setHtml(content)
            print("HTML content set in QTextEdit.")
        else:
            self.textEdit.setHtml("<p>No text content found in the Gmail message.</p>")
            print("No text content found in the Gmail message.")

    def process_message(self, payload):
        text_content = ""
        html_content = ""

        for part in self.iterate_message_parts(payload):
            content_type = part.get('mimeType')

            if content_type == 'text/plain':
                body_data = part.get('body', {}).get('data', '')
                if body_data:
                    decoded_body = base64.urlsafe_b64decode(body_data).decode('utf-8', errors='replace')
                    text_content += decoded_body

            elif content_type == 'text/html':
                body_data = part.get('body', {}).get('data', '')
                if body_data:
                    decoded_body = base64.urlsafe_b64decode(body_data).decode('utf-8', errors='replace')
                    html_content += decoded_body
            
        content = ""
        if html_content:
            content = html_content
        else:
            content = text_content

        return content

    def iterate_message_parts(self, payload):
        parts = payload.get('parts', [])
        if not parts:
            yield payload
        for part in parts:
            if 'parts' in part:
                yield from self.iterate_message_parts(part)
            else:
                yield part