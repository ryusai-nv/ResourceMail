from PySide6.QtWidgets import QDialog, QFileDialog

from UI.Ui_Email_Send_window import Ui_Email_Send_window
from MODULES.MessageBoxHandler import MessageBoxHandler
from MODULES.singlebuild import GmailService
from MODULES.TextEditor import TextEditor

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import base64
import os
import re

class Email_Send_window(QDialog, Ui_Email_Send_window, TextEditor):
    def __init__(self, current_draft=None):
        super().__init__()
        self.setupUi(self)
        self.setupFont()
        self.setupIcons()
        self.setup_key_press_event()

        self.start_set_link_window_toolButton.clicked.connect (lambda: self.start_set_link_window())
        self.edit_attachments_pushButton.clicked.connect      (lambda: self.edit_attachments_window(True))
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
    
        self.attachments_pushButton.clicked.connect           (self.attach_sth)
        self.send_message_pushButton.clicked.connect          (self.send_mail)
        self.save_draft_pushButton.clicked.connect        (self.draft_save_on_close)

        print(current_draft, '\n\n\n\n\n')
        self.attachments_names = []
        self.msg = MIMEMultipart()
        self.current_draft = current_draft

        self.load_draft()

        self.setWindowTitle("Создание сообщения")

    def attach_sth(self):
        options = QFileDialog.Options()
        filenames, _ = QFileDialog.getOpenFileNames(self, 'Открыть файл', '', 'All Files (*.*);;Текстовые файлы (*.txt)', options=options)
        if filenames != []:
            for filename in filenames:
                attachment_name = os.path.basename(filename)
                self.attachments_names.append(attachment_name)

                p = MIMEBase('application', 'octet-stream')
                p.set_payload(open(filename, 'rb').read())
                encoders.encode_base64(p)

                p.add_header('Content-Disposition', f'attachment; filename={attachment_name}')
                self.msg.attach(p)

    def send_mail(self):
        service = GmailService()
        if service.service is None:
            MessageBoxHandler.show_service_unavailable_error()
            return
        if not self.message_to_lineEdit.text():
            MessageBoxHandler.show_sender_missing_error()
            return
        try:
            self.msg['Subject'] = self.message_subject_lineEdit.text()
            self.msg['To'] = ', '.join(self.message_to_lineEdit.text().split(", "))
            self.msg.attach(MIMEText(f'<p>{self.description_textEdit.toHtml()}</p>', 'html'))
            encoded_message = base64.urlsafe_b64encode(self.msg.as_bytes()).decode('utf-8')
            service.users().messages().send(userId='me', body={'raw': encoded_message}).execute()
            self.reject()
            MessageBoxHandler.show_message_sent_success()
        except:
            MessageBoxHandler.show_message_send_failed()
            self.reject()

    def draft_save_on_close(self):
        if self.message_subject_lineEdit.text() or self.message_to_lineEdit.text() or self.description_textEdit.toPlainText() or self.msg.get_payload() or self.attachments_names:

            def is_valid_email_list(emails):
                email_list = [email.strip() for email in emails.split(",")]  # преобразование строки в список адресов
                for email in email_list:
                    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                        return False
                return True

            service = GmailService()
            if service.service is None:
                MessageBoxHandler.show_service_unavailable_error()
                return
            
            if not is_valid_email_list(self.message_to_lineEdit.text()):
                self.message_to_lineEdit.setText('')

            self.msg['Subject'] = self.message_subject_lineEdit.text()
            self.msg['To'] = ', '.join(self.message_to_lineEdit.text().split(", "))
            self.msg.attach(MIMEText(f'<p>{self.description_textEdit.toHtml()}</p>', 'html'))

            draft_body = {
                'message': {
                    'raw': base64.urlsafe_b64encode(self.msg.as_bytes()).decode('utf-8'),
                    'payload': {
                        'headers': [
                            {'name': 'To', 'value': self.message_to_lineEdit.text()},
                            {'name': 'Subject', 'value': self.message_subject_lineEdit.text()}
                        ],
                        'mimeType': 'multipart/alternative',
                        'body': {
                            'data': base64.urlsafe_b64encode(self.msg.as_bytes()).decode('utf-8')
                        }
                    }

                }
            }
            if self.current_draft:
                service.users().drafts().update(userId='me', id=self.current_draft['id'], body=draft_body).execute()
            else:
                service.users().drafts().create(userId='me', body=draft_body).execute()
            self.close()
        else:
            self.close()

    def load_draft(self):
        if self.current_draft == None:
            return
        
        service = GmailService()
        if service.service is None:
            MessageBoxHandler.show_service_unavailable_error()
            return
        
        headers = self.current_draft.get('message', {}).get('payload', {}).get('headers', [])

        subject = None
        to = None
        for header in headers:
            if header['name'] == 'Subject':
                subject = header['value']
            elif header['name'] == 'To':
                to = header['value']
        
        body = self.process_payload(self.current_draft.get('message', {}).get('payload', {}))
        self.message_subject_lineEdit.setText(subject)
        self.message_to_lineEdit.setText(to)
        self.description_textEdit.setHtml(body)   

    def process_payload(self, payload):
        def iterate_message_parts(payload):
            parts = payload.get('parts', [])
            if not parts:
                yield payload
            for part in parts:
                if 'parts' in part:
                    yield from iterate_message_parts(part)
                else:
                    yield part

        text_content = ""
        html_content = ""

        for part in iterate_message_parts(payload):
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
            
            if 'filename' in part and part['filename']:
                self.attachments_names.append(part['filename'])
            
        content = ""
        if html_content:
            content = html_content
        else:
            content = text_content

        return content