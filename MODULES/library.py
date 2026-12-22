from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel, QListWidgetItem, QDialog
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QFont

from MODULES.MessageBoxHandler import MessageBoxHandler
from MODULES.singlebuild import GmailService

from MAIN.EmailItemWidget import Email_Item_widget
from MAIN.EmailDisplayMessageWindow import Email_Display_Message_window
from MAIN.EmailMessageThreadsWindow import Email_Message_Threads_window
from MAIN.EmailSendWindow import Email_Send_window

from datetime import datetime, timedelta
from googleapiclient.errors import HttpError
import os

class Resource_mail:
    def move_item_to_category(parent, item_id, category, item_category):
        service = GmailService()
        if service.service is None:
            MessageBoxHandler.show_service_unavailable_error()
            return

        try:
            if item_category == 'drafts':
                return
                # if category == 'spam' or category == 'unread' or category == 'snoozed': print('return because its draft'); return

                # if category == 'trash':
                #     service.users().drafts().delete(userId='me', id=item_id).execute()
                #     print("Draft deleted")
                #     return

                # Assuming there are other categories for drafts, but Gmail typically only allows trashing of drafts.
            else:
                if category == 'spam':
                    service.users().messages().modify(userId='me', id=item_id, body={'addLabelIds': ['SPAM'], 'removeLabelIds': []}).execute()
                    print("Message moved to spam.")
                    return

                if category == 'trash':
                    service.users().messages().trash(userId='me', id=item_id).execute()
                    print("Message moved to trash.")
                    return

                if category == 'unread':
                    service.users().messages().modify(userId='me', id=item_id, body={'addLabelIds': ['UNREAD']}).execute()
                    print("Message marked as unread.")
                    return

                if category == 'snoozed':
                    print("Snooze functionality is not natively supported by the Gmail API.")
                    return
        except HttpError as error:
            print(f"An error occurred: {error}")
            if error.resp.status == 404:
                print(f"Item with ID {item_id}")

    def move_item_to(parent, item, category):
        if parent.is_inbox:
            selected_items = parent.inbox_email_widgets_listWidget.selectedItems()
        else:
            selected_items = parent.email_widgets_listWidget.selectedItems()

        if selected_items:
            for item in selected_items:
                if parent.is_inbox:
                    item_widget = parent.inbox_email_widgets_listWidget.itemWidget(item)
                else:
                    item_widget = parent.email_widgets_listWidget.itemWidget(item)

                if not isinstance(item_widget, Email_Item_widget):
                    return
                
                item_id = item_widget.item_id
                parent.move_item_to_category(item_id, category, item_widget.category)
        else:
            pass











    def item_clicked(parent, item):
        if parent.is_inbox:
            item_widget = parent.inbox_email_widgets_listWidget.itemWidget(item)
        else:
            item_widget = parent.email_widgets_listWidget.itemWidget(item)

        if not isinstance(item_widget, Email_Item_widget): 
            return

        if item_widget.category == 'drafts': item = item_widget.saved_item;                      thread_id = item.get('message', {}).get('threadId')
        else:                                item = parent.get_item_by_id(item_widget.item_id);  thread_id = item.get('threadId')

        if not thread_id:
            return

        service = GmailService()
        threads = service.users().threads().get(userId='me', id=thread_id, format='full').execute()
        threads_messages = threads.get('messages', [])

        if len(threads_messages) == 1:
            for message in threads_messages: extracted_thread = message

            if item_widget.category == 'drafts': 
                parent.sending_window = Email_Send_window(item)
                parent.sending_window.setWindowModality(Qt.ApplicationModal)
                parent.sending_window.exec()
                parent.get_gmail_category('drafts')
            else:
                parent.display_message = Email_Display_Message_window(extracted_thread, item_widget.saved_data)
                parent.display_message.setWindowModality(Qt.ApplicationModal)
                parent.display_message.show()
        else:
            extracted_threads = []
            for message in threads_messages: extracted_threads.append(parent.extract_item_data(message))

            parent.display_threads = Email_Message_Threads_window(threads_messages, extracted_threads, item_widget.category, parent.current_theme)
            parent.display_threads.setWindowModality(Qt.ApplicationModal)
            parent.display_threads.show()

    def extract_item_data(parent, item):
        data = {
            'id': '',
            'subject': '',
            'sender': '',
            'snippet': '',
            'internalDate': '',
            'is_draft': ''
        }
        if 'DRAFT' in item.get('labelIds', []): data['is_draft'] = True

        if 'message' in item.keys():
            # Извлекаем данные из черновика
            headers = item.get('message', {}).get('payload', {}).get('headers', [])
            for header in headers:
                if header['name'] == 'Subject':
                    data['subject'] = header['value']
                elif header['name'] == 'From':
                    data['sender'] = header['value']

            data['id'] = item.get('message', {}).get('id', '')
            data['snippet'] = item.get('message', {}).get('snippet', '')
            data['internalDate'] = parent.convert_internal_date_to_readable_date(item.get('message', {}).get('internalDate', ''))
        else:
            headers = item.get('payload', {}).get('headers', [])
            for header in headers:
                if header['name'] == 'Subject':
                    data['subject'] = header['value']
                elif header['name'] == 'From':
                    data['sender'] = header['value']

            data['id'] = item.get('id', '')
            data['snippet'] = item.get('snippet', '')
            data['internalDate'] = parent.convert_internal_date_to_readable_date(item.get('internalDate', ''))

        return data











    def get_gmail_category(parent, category):
        service = GmailService()
        if service.service is None:
            MessageBoxHandler.show_service_unavailable_error()
            return

        parent.items = []
        parent.current_category = category
        parent.next_page_token = None
        parent.items_count = parent.get_message_count(service, category)
        parent.current_item_index = 0
        parent.item_index = 0
        parent.item_batch_size = 15

        if parent.items_count == 0:
            parent.display_no_messages_warning()
            return
        
        parent.Inbox_Top_Content_frame.setEnabled(True)
        parent.Top_Content_frame.setEnabled(True)
        parent.enableEmailMainWindowMailActionsframeIcons()

        if category == 'drafts':
            results = service.users().drafts().list(userId='me', maxResults=parent.item_batch_size).execute()
            messages = results.get('drafts', [])
        else:
            results = service.users().messages().list(userId='me', q=category, maxResults=parent.item_batch_size).execute()
            messages = results.get('messages', [])
        parent.next_page_token = results.get('nextPageToken')

        for message in messages:
            if category == 'drafts':
                item = service.users().drafts().get(userId='me', id=message['id'], format='full').execute()
            else:
                item = service.users().messages().get(userId='me', id=message['id'], format='metadata', metadataHeaders=['id', 'subject', 'from', 'snippet', 'internalDate']).execute()
            parent.items.append(item)

        parent.display_items()

    def get_next_page(parent):
        service = GmailService()
        if service.service is None:
            MessageBoxHandler.show_service_unavailable_error()
            return

        if  parent.current_category  == 'drafts':
            results = service.users().drafts().list(userId='me', maxResults=parent.item_batch_size, pageToken=parent.next_page_token).execute()
            messages = results.get('drafts', [])
        else:
            results = service.users().messages().list(userId='me', q=parent.current_category, maxResults=parent.item_batch_size, pageToken=parent.next_page_token).execute()
            messages = results.get('messages', [])
        parent.next_page_token = results.get('nextPageToken')
        
        # Добавляем все сообщения в список
        for message in messages:
            if parent.current_category  == 'drafts':
                item = service.users().drafts().get(userId='me', id=message['id'], format='full').execute()
            else:
                item = service.users().messages().get(userId='me', id=message['id'], format='metadata', metadataHeaders=['id', 'subject', 'from', 'snippet', 'internalDate']).execute()
            parent.items.append(item)

    def display_items(parent):
        end_index = parent.current_item_index + parent.item_batch_size if parent.current_item_index + parent.item_batch_size < parent.items_count else parent.items_count
        if parent.is_inbox:
            parent.inbox_email_widgets_listWidget.clear()
            parent.inbox_step_count_and_all_items_label.setText(f"{parent.current_item_index + 1}-{end_index} из {parent.items_count}")
            if parent.current_theme == 'white':
                parent.inbox_step_count_and_all_items_label.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
            else:
                parent.inbox_step_count_and_all_items_label.setStyleSheet("color: black; font-size: 14px; font-weight: bold;")

        else:
            parent.email_widgets_listWidget.clear()
            parent.step_count_and_all_items_label.setText(f"{parent.current_item_index + 1}-{end_index} из {parent.items_count}")
            if parent.current_theme == 'white':
                parent.step_count_and_all_items_label.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
            else:
                parent.step_count_and_all_items_label.setStyleSheet("color: black; font-size: 14px; font-weight: bold;")



        if parent.current_item_index == len(parent.items): parent.get_next_page()

        for item in parent.items[parent.current_item_index:end_index]:
            item_widget = Email_Item_widget(item, parent.extract_item_data(item), parent.current_category, parent.current_theme)#,parent.item_index, parent, parent.is_inbox
            list_item = QListWidgetItem()

            if parent.is_inbox:
                list_item.setSizeHint(QSize(670, 50))
                parent.inbox_email_widgets_listWidget.addItem(list_item)
                parent.inbox_email_widgets_listWidget.setItemWidget(list_item, item_widget)
            else:
                list_item.setSizeHint(QSize(670, 50))
                parent.email_widgets_listWidget.addItem(list_item)
                parent.email_widgets_listWidget.setItemWidget(list_item, item_widget)

            #print(f"Added item: {item}, item_widget type: {type(item_widget)}")










    def get_item_by_id(parent, item_id):
        service = GmailService()
        return service.users().messages().get(userId='me', id=item_id, format='full').execute()

    def show_previous_messages(parent):
        if parent.current_item_index >= parent.item_batch_size:
            parent.current_item_index -= parent.item_batch_size
            parent.display_items()

    def show_next_messages(parent):
        if parent.current_item_index + parent.item_batch_size < parent.items_count:
            parent.current_item_index += parent.item_batch_size
            parent.display_items()

    def get_message_count(parent, service, category):
        """
        Получает количество сообщений по метке или поисковому запросу.

        :param service: Объект сервиса Gmail API
        :param category: Поисковый запрос или название метки
        :return: Количество сообщений
        """
        labels = {
            'in:sent': 'SENT',
            'is:important': 'IMPORTANT',
            'in:trash': 'TRASH',
            'drafts': 'DRAFT',
            'in:spam': 'SPAM',
            'category:forums': 'CATEGORY_FORUMS',
            'category:updates': 'CATEGORY_UPDATES',
            'category:personal': 'CATEGORY_PERSONAL',
            'category:promotions': 'CATEGORY_PROMOTIONS',
            'category:social': 'CATEGORY_SOCIAL',
            'is:starred': 'STARRED'
        }
        label_id = labels.get(category)
        
        if label_id:
            label_info = service.users().labels().get(userId='me', id=label_id).execute()
            message_count = label_info.get('messagesTotal', 0)
        else:
            message_count = 0
            page_token = None
            while True:
                response = service.users().messages().list(userId='me', q=category, maxResults=500, pageToken=page_token).execute()
                messages = response.get('messages', [])
                message_count += len(messages)
                page_token = response.get('nextPageToken')
                if not page_token:
                    break

        return message_count

    def convert_internal_date_to_readable_date(parent, internal_date):
        """
        Преобразует время в миллисекундах с 1 января 1970 года в читаемую дату.
        Если дата в пределах суток, отображается в формате 'часы:минуты'.
        Если дата в пределах года, отображается в формате 'день:месяц(текстом)'.
        Если дата старше года, отображается в формате 'YYYY.MM.DD'.
        
        :param internal_date: Время в миллисекундах с 1 января 1970 года.
        :return: Строка с датой в нужном формате.
        """
        if not internal_date: return ''
        
        # Преобразуем внутреннюю дату в секунды
        timestamp = int(internal_date) / 1000.0
        # Преобразуем в объект datetime
        date_time = datetime.fromtimestamp(timestamp)
        now = datetime.now()
        
        if now.date() == date_time.date():          return date_time.strftime('%H:%M')    # Проверяем, если дата в пределах суток
        elif now - date_time < timedelta(days=365): return date_time.strftime('%d %B')    # Проверяем, если дата в пределах года
        else:                                       return date_time.strftime('%Y.%m.%d') # Если дата старше года

    def display_no_messages_warning(parent):
        empty_widget = QWidget()
        empty_label = QLabel("Нет сообщений")
        empty_label.setAlignment(Qt.AlignCenter)
        empty_label.setStyleSheet("color: white;")
        font = QFont("Arial", 14)
        font.setBold(True)
        empty_label.setFont(font)
        layout = QHBoxLayout()
        layout.addWidget(empty_label)
        empty_widget.setLayout(layout)
        empty_item = QListWidgetItem()
        empty_item.setSizeHint(QSize(parent.email_widgets_listWidget.width()-10, 50))
        parent.set_current_index(parent.current_page_index)
        if parent.is_inbox:
            parent.inbox_email_widgets_listWidget.addItem(empty_item)
            parent.inbox_email_widgets_listWidget.setItemWidget(empty_item, empty_widget)
        else:
            parent.email_widgets_listWidget.addItem(empty_item)
            parent.email_widgets_listWidget.setItemWidget(empty_item, empty_widget)