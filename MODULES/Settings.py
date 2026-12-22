
from PySide6.QtWidgets import QApplication, QFrame, QListWidgetItem, QDialog, QGraphicsDropShadowEffect
from PySide6.QtGui import QIcon, QMouseEvent, QPixmap, QPainter, QColor
from PySide6.QtCore import Qt, QRect, QPropertyAnimation

from MAIN.EmailSendWindow import Email_Send_window
from MAIN.ProjectsWindow import Projects_window
from MAIN.TaskDetailsWindow import Task_Details_window

import sqlite3
import os
from datetime import datetime

class Email_Main_Window_settings: 
    def setupEmailMainWindowSettings(self):
        self.show_sending_window_pushButton.setProperty              ("category", 'sent'); self.show_sending_window_label.setProperty              ("category", 'sent'); self.show_sending_window_pushButton.installEventFilter(self);        self.show_sending_window_label.installEventFilter(self)
        self.get_unread_messages_pushButton.setProperty         ("category", 'is:unread'); self.get_unread_messages_label.setProperty         ("category", 'is:unread'); self.get_unread_messages_pushButton.installEventFilter(self);        self.get_unread_messages_label.installEventFilter(self)
        self.get_sent_messages_pushButton.setProperty             ("category", 'in:sent'); self.get_sent_messages_label.setProperty             ("category", 'in:sent'); self.get_sent_messages_pushButton.installEventFilter(self);          self.get_sent_messages_label.installEventFilter(self)
        self.get_drafts_pushButton.setProperty                     ("category", 'drafts'); self.get_drafts_label.setProperty                     ("category", 'drafts'); self.get_drafts_pushButton.installEventFilter(self);                 self.get_drafts_label.installEventFilter(self)
        self.get_scheduled_messages_pushButton.setProperty   ("category", 'in:scheduled'); self.get_scheduled_messages_label.setProperty   ("category", 'in:scheduled'); self.get_scheduled_messages_pushButton.installEventFilter(self);     self.get_scheduled_messages_label.installEventFilter(self)
        self.get_starred_messages_pushButton.setProperty       ("category", 'is:starred'); self.get_starred_messages_label.setProperty       ("category", 'is:starred'); self.get_starred_messages_pushButton.installEventFilter(self);       self.get_starred_messages_label.installEventFilter(self)
        self.get_delayed_messages_pushButton.setProperty       ("category", 'in:snoozed'); self.get_delayed_messages_label.setProperty       ("category", 'in:snoozed'); self.get_delayed_messages_pushButton.installEventFilter(self);       self.get_delayed_messages_label.installEventFilter(self)
        self.get_important_messages_pushButton.setProperty   ("category", 'is:important'); self.get_important_messages_label.setProperty   ("category", 'is:important'); self.get_important_messages_pushButton.installEventFilter(self);     self.get_important_messages_label.installEventFilter(self)
        self.get_spam_messages_pushButton.setProperty             ("category", 'in:spam'); self.get_spam_messages_label.setProperty             ("category", 'in:spam'); self.get_spam_messages_pushButton.installEventFilter(self);          self.get_spam_messages_label.installEventFilter(self)
        self.get_trash_messages_pushButton.setProperty           ("category", 'in:trash'); self.get_trash_messages_label.setProperty           ("category", 'in:trash'); self.get_trash_messages_pushButton.installEventFilter(self);         self.get_trash_messages_label.installEventFilter(self)

        self.inbox_show_sending_window_label.setProperty             ("category", 'sent'); self.inbox_show_sending_window_pushButton.setProperty   ("category", 'sent'); self.inbox_show_sending_window_label.installEventFilter(self);       self.inbox_show_sending_window_pushButton.installEventFilter(self)
        self.get_uncategorized_messages_pushButton.setProperty("category", 'label:inbox'); self.get_uncategorized_messages_label.setProperty("category", 'label:inbox'); self.get_uncategorized_messages_pushButton.installEventFilter(self); self.get_uncategorized_messages_label.installEventFilter(self)
        self.get_personal_pushButton.setProperty        ("category", 'category:personal'); self.get_personal_label.setProperty        ("category", 'category:personal'); self.get_personal_pushButton.installEventFilter(self);               self.get_personal_label.installEventFilter(self)
        self.get_updates_pushButton.setProperty          ("category", 'category:updates'); self.get_updates_label.setProperty          ("category", 'category:updates'); self.get_updates_pushButton.installEventFilter(self);                self.get_updates_label.installEventFilter(self)
        self.get_promotions_pushButton.setProperty    ("category", 'category:promotions'); self.get_promotions_label.setProperty    ("category", 'category:promotions'); self.get_promotions_pushButton.installEventFilter(self);             self.get_promotions_label.installEventFilter(self)
        self.get_social_pushButton.setProperty            ("category", 'category:social'); self.get_social_label.setProperty            ("category", 'category:social'); self.get_social_pushButton.installEventFilter(self);                 self.get_social_label.installEventFilter(self)
        self.get_forums_pushButton.setProperty                ("category", 'label:inbox'); self.get_forums_label.setProperty            ("category", 'category:forums'); self.get_forums_pushButton.installEventFilter(self);                 self.get_forums_label.installEventFilter(self)

        self.email_widgets_listWidget.itemDoubleClicked.connect     (lambda item: self.item_clicked(item));            self.inbox_email_widgets_listWidget.itemDoubleClicked.connect(lambda item: self.item_clicked(item))
        
        self.show_previous_messages_pushButton.clicked.connect      (lambda: self.show_previous_messages());           self.inbox_show_previous_messages_pushButton.clicked.connect (lambda: self.show_previous_messages())
        self.show_next_messages_pushButton.clicked.connect          (lambda: self.show_next_messages());               self.inbox_show_next_messages_pushButton.clicked.connect     (lambda: self.show_next_messages())

        # self.send_to_spam_pushButton.clicked.connect                (lambda item: self.move_item_to(item, 'spam'));    self.inbox_send_to_spam_pushButton.clicked.connect           (lambda item: self.move_item_to(item, 'spam'))
        # self.send_to_trash_pushButton.clicked.connect               (lambda item: self.move_item_to(item, 'trash'));   self.inbox_send_to_trash_pushButton.clicked.connect          (lambda item: self.move_item_to(item, 'trash'))
        # self.mark_as_unread_pushButton.clicked.connect              (lambda item: self.move_item_to(item, 'unread'));  self.inbox_mark_as_unread_pushButton.clicked.connect         (lambda item: self.move_item_to(item, 'unread'))

        self.inbox_select_all_toolButton.clicked.connect            (lambda: self.changeEmailMainWindowSelectAllIcon())
        self.select_all_toolButton.clicked.connect                  (lambda: self.changeEmailMainWindowSelectAllIcon())
        self.window_settings_pushButton.clicked.connect             (lambda: self.changeEmailMainWindowStyleSheet())
        self.settings_pushButton.clicked.connect                    (lambda: self.changeEmailMainWindowImages())

        self.toggle_pushButton.clicked.connect                      (lambda: self.setDefaultImages())

        self.home_pushButton.clicked.connect                        (lambda: self.set_current_index(0))
        self.go_to_inbox_page_pushButton.clicked.connect            (lambda: self.set_current_index(1))
        self.open_universal_tasks_manager_pushButton.clicked.connect(lambda: self.set_current_index(2))

        self.future_pushButton.clicked.connect                      (lambda: self.setupTheme())

        self.window_maximize_pushButton.clicked.connect             (lambda: self.toggleMaximized())
        self.window_minimize_pushButton.clicked.connect             (self.showMinimized)
        self.window_close_pushButton.clicked.connect                (self.close)
        
        
    

        self.task_listWidget.itemDoubleClicked.connect              (self.show_task_details)
        self.open_projects_pushButton.clicked.connect               (self.show_projects)


        self.Pages_Content_frame.paintEvent =                        lambda      event: self.custom_paintEvent(event)
        self.mouseMoveEvent =                                        lambda      event: self.custom_mouseMoveEvent(event)
        self.mousePressEvent =                                       lambda      event: self.custom_mousePressEvent(event)
        self.mouseReleaseEvent =                                     lambda      event: self.custom_mouseReleaseEvent(event)
        self.eventFilter =                                           lambda obj, event: self.custom_eventFilter(obj, event)

        self.resizing = False
        self.resizing_edge = None

        self.dragging = False
        self.drag_position = None
        
        self.start_pos = None
        self.start_rect = None
        self.current_page_index = 0

        self.all_items_selected = False
        self.all_inbox_items_selected = False

        self.is_inbox = False
        
        self.conn = sqlite3.connect("tasks.db")
        
        self.change_style_sheet = 2
        self.current_image_theme = 10
        self.current_theme = 'black'


        self.icons_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MainWindowICONS")
        self.images_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "IMAGES")
        self.page_0_background_image = None
        self.page_1_background_image = None
        self.page_2_background_image = None
        self.background_image = None


        shadow_effect = QGraphicsDropShadowEffect(self)

        shadow_effect.setBlurRadius(20)
        shadow_effect.setXOffset(0)
        shadow_effect.setYOffset(0)
        shadow_effect.setColor(QColor(255, 255, 255, 150))

        self.setGraphicsEffect(shadow_effect)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.Inbox_Top_Content_frame.setEnabled(False)
        self.Top_Content_frame.setEnabled(False)

    def set_current_index(self, index):
        self.stacked_widget.setCurrentIndex(index)
        self.current_page_index = index

        if index == 0:
            self.background_image = self.page_0_background_image
            self.is_inbox = False
            self.inbox_email_widgets_listWidget.clear()
            self.email_widgets_listWidget.clear()
            self.items = []
            self.Inbox_Top_Content_frame.setEnabled(False)
            self.Top_Content_frame.setEnabled(False)
            self.step_count_and_all_items_label.setText         ('')
            self.select_all_toolButton.setIcon                  (QIcon())
            self.archive_pushButton.setIcon                     (QIcon())
            self.send_to_spam_pushButton.setIcon                (QIcon())
            self.mark_as_unread_pushButton.setIcon              (QIcon())
            self.more_actions_pushButton.setIcon                (QIcon())
            self.send_to_trash_pushButton.setIcon               (QIcon())
            self.show_previous_messages_pushButton.setIcon      (QIcon())
            self.show_next_messages_pushButton.setIcon          (QIcon())
        elif index == 1:
            self.inbox_email_widgets_listWidget.clear()
            self.email_widgets_listWidget.clear()
            self.items = []
            self.Inbox_Top_Content_frame.setEnabled(False)
            self.Top_Content_frame.setEnabled(False)
            self.background_image = self.page_1_background_image
            self.is_inbox = True
            self.inbox_step_count_and_all_items_label.setText   ('')
            self.inbox_select_all_toolButton.setIcon            (QIcon())
            self.inbox_archive_pushButton.setIcon               (QIcon())
            self.inbox_send_to_spam_pushButton.setIcon          (QIcon())
            self.inbox_mark_as_unread_pushButton.setIcon        (QIcon())
            self.inbox_more_actions_pushButton.setIcon          (QIcon())
            self.inbox_send_to_trash_pushButton.setIcon         (QIcon())
            self.inbox_show_previous_messages_pushButton.setIcon(QIcon())
            self.inbox_show_next_messages_pushButton.setIcon    (QIcon())
        elif index == 2:
            self.background_image = self.page_2_background_image
            self.is_inbox = False

    def show_task_details(self, item):
        task_name = item.data(Qt.UserRole)
        self.task_details_window = Task_Details_window(task_name, self.conn)
        if self.task_details_window.exec() == QDialog.Accepted:
            self.load_tasks()

    def show_projects(self):
        self.projects_window = Projects_window(self.conn)
        self.projects_window.exec()
        self.load_tasks()

    def show_sending_window(self):
        self.sending_window = Email_Send_window()
        self.sending_window.show()


    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY,
                name TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                project_id INTEGER,
                task TEXT,
                deadline DATE,
                description TEXT,
                FOREIGN KEY(project_id) REFERENCES projects(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS task_files (
                id INTEGER PRIMARY KEY,
                task_id INTEGER,
                file_name TEXT,
                file_data BLOB,
                FOREIGN KEY(task_id) REFERENCES tasks(id)
            )
        """)
        self.conn.commit()

    def load_tasks(self):
        self.task_listWidget.clear()
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT task, deadline, projects.name
            FROM tasks
            JOIN projects ON tasks.project_id = projects.id
            ORDER BY deadline
        """)
        tasks = cursor.fetchall()

        for task_name, deadline_str, project_name in tasks:
            # Преобразование строки даты в объект datetime
            try:
                deadline_date = datetime.strptime(deadline_str, "%Y-%m-%d")
            except ValueError:
                raise ValueError(f"time data '{deadline_str}' does not match format '%Y-%m-%d'")

            days_left = (deadline_date - datetime.now()).days

            if days_left >= 0:
                deadline_info = f" (осталось {days_left} дней)"
            else:
                deadline_info = f" (просрочено на {abs(days_left)} дней)"

            item = QListWidgetItem()
            item.setData(Qt.UserRole, task_name)
            item.setText(f"Проект: {project_name}\nЗадача: {task_name} {deadline_info}")

            if days_left < 0:
                item.setForeground(Qt.red)

            self.task_listWidget.addItem(item)

    def setupEmailMainWindowIcons(self):
        if self.current_theme == 'white':       
            self.resource_mail_logo_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'gmail')))

            self.toggle_pushButton.setIcon                      (QIcon(os.path.join(self.icons_dir, 'меню_white.png')))
            self.home_pushButton.setIcon                        (QIcon(os.path.join(self.icons_dir, 'основная_страница_white.png')))
            self.open_universal_tasks_manager_pushButton.setIcon(QIcon(os.path.join(self.icons_dir, 'универсальный_планировщик_white.png')))
            self.go_to_inbox_page_pushButton.setIcon            (QIcon(os.path.join(self.icons_dir, 'входящие_white.png')))

            self.settings_pushButton.setIcon                    (QIcon(os.path.join(self.icons_dir, 'сменить_картинки_white.png')))

            self.future_pushButton.setIcon                      (QIcon(os.path.join(self.icons_dir, 'светлая_тема.png')))
            self.window_settings_pushButton.setIcon             (QIcon(os.path.join(self.icons_dir, 'изменить_стили_white.png')))
            self.window_minimize_pushButton.setIcon             (QIcon(os.path.join(self.icons_dir, 'свернуть_white.png')))
            self.window_maximize_pushButton.setIcon             (QIcon(os.path.join(self.icons_dir, 'максимизировать_white.png')))
            self.window_close_pushButton.setIcon                (QIcon(os.path.join(self.icons_dir, 'закрыть_white.png')))
    
            self.show_sending_window_pushButton.setIcon         (QIcon(os.path.join(self.icons_dir, 'написать_white.png')))
            self.inbox_show_sending_window_pushButton.setIcon   (QIcon(os.path.join(self.icons_dir, 'написать_white.png')))
            
            self.get_unread_messages_pushButton.setIcon         (QIcon(os.path.join(self.icons_dir, 'непрочитанные_white.png')))
            self.get_sent_messages_pushButton.setIcon           (QIcon(os.path.join(self.icons_dir, 'отправленные_white.png')))
            self.get_drafts_pushButton.setIcon                  (QIcon(os.path.join(self.icons_dir, 'черновик_white.png')))
            self.get_scheduled_messages_pushButton.setIcon      (QIcon(os.path.join(self.icons_dir, 'запланированные_white.png')))
            self.get_starred_messages_pushButton.setIcon        (QIcon(os.path.join(self.icons_dir, 'помеченные_white.png')))
            self.get_delayed_messages_pushButton.setIcon        (QIcon(os.path.join(self.icons_dir, 'отложенные_white.png')))
            self.get_important_messages_pushButton.setIcon      (QIcon(os.path.join(self.icons_dir, 'важные_white.png')))
            self.get_spam_messages_pushButton.setIcon           (QIcon(os.path.join(self.icons_dir, 'спам_white.png')))
            self.get_trash_messages_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'корзина_white.png')))

            self.get_uncategorized_messages_pushButton.setIcon  (QIcon(os.path.join(self.icons_dir, 'вся_почта_white.png')))
            self.get_personal_pushButton.setIcon                (QIcon(os.path.join(self.icons_dir, 'персональные_white.png')))
            self.get_updates_pushButton.setIcon                 (QIcon(os.path.join(self.icons_dir, 'оповещения_white.png')))
            self.get_promotions_pushButton.setIcon              (QIcon(os.path.join(self.icons_dir, 'промоакции_white.png')))
            self.get_social_pushButton.setIcon                  (QIcon(os.path.join(self.icons_dir, 'соцсети_white.png')))
            self.get_forums_pushButton.setIcon                  (QIcon(os.path.join(self.icons_dir, 'форумы_white.png')))
        else:
            self.resource_mail_logo_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'gmail')))

            self.toggle_pushButton.setIcon                      (QIcon(os.path.join(self.icons_dir, 'меню_black.png')))
            self.home_pushButton.setIcon                        (QIcon(os.path.join(self.icons_dir, 'основная_страница_black.png')))
            self.open_universal_tasks_manager_pushButton.setIcon(QIcon(os.path.join(self.icons_dir, 'универсальный_планировщик_black.png')))
            self.go_to_inbox_page_pushButton.setIcon            (QIcon(os.path.join(self.icons_dir, 'входящие_black.png')))

            self.settings_pushButton.setIcon                    (QIcon(os.path.join(self.icons_dir, 'сменить_картинки_black.png')))

            self.future_pushButton.setIcon                      (QIcon(os.path.join(self.icons_dir, 'темная_тема.png')))
            self.window_settings_pushButton.setIcon             (QIcon(os.path.join(self.icons_dir, 'изменить_стили_black.png')))
            self.window_minimize_pushButton.setIcon             (QIcon(os.path.join(self.icons_dir, 'свернуть_black.png')))
            self.window_maximize_pushButton.setIcon             (QIcon(os.path.join(self.icons_dir, 'максимизировать_black.png')))
            self.window_close_pushButton.setIcon                (QIcon(os.path.join(self.icons_dir, 'закрыть_black.png')))
    
            self.show_sending_window_pushButton.setIcon         (QIcon(os.path.join(self.icons_dir, 'написать_black.png')))
            self.inbox_show_sending_window_pushButton.setIcon   (QIcon(os.path.join(self.icons_dir, 'написать_black.png')))
            
            self.get_unread_messages_pushButton.setIcon         (QIcon(os.path.join(self.icons_dir, 'непрочитанные_black.png')))
            self.get_sent_messages_pushButton.setIcon           (QIcon(os.path.join(self.icons_dir, 'отправленные_black.png')))
            self.get_drafts_pushButton.setIcon                  (QIcon(os.path.join(self.icons_dir, 'черновик_black.png')))
            self.get_scheduled_messages_pushButton.setIcon      (QIcon(os.path.join(self.icons_dir, 'запланированные_black.png')))
            self.get_starred_messages_pushButton.setIcon        (QIcon(os.path.join(self.icons_dir, 'помеченные_black.png')))
            self.get_delayed_messages_pushButton.setIcon        (QIcon(os.path.join(self.icons_dir, 'отложенные_black.png')))
            self.get_important_messages_pushButton.setIcon      (QIcon(os.path.join(self.icons_dir, 'важные_black.png')))
            self.get_spam_messages_pushButton.setIcon           (QIcon(os.path.join(self.icons_dir, 'спам_black.png')))
            self.get_trash_messages_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'корзина_black.png')))

            self.get_uncategorized_messages_pushButton.setIcon  (QIcon(os.path.join(self.icons_dir, 'вся_почта_black.png')))
            self.get_personal_pushButton.setIcon                (QIcon(os.path.join(self.icons_dir, 'персональные_black.png')))
            self.get_updates_pushButton.setIcon                 (QIcon(os.path.join(self.icons_dir, 'оповещения_black.png')))
            self.get_promotions_pushButton.setIcon              (QIcon(os.path.join(self.icons_dir, 'промоакции_black.png')))
            self.get_social_pushButton.setIcon                  (QIcon(os.path.join(self.icons_dir, 'соцсети_black.png')))
            self.get_forums_pushButton.setIcon                  (QIcon(os.path.join(self.icons_dir, 'форумы_black.png')))

        if self.Inbox_Top_Content_frame.isEnabled() or self.Top_Content_frame.isEnabled(): 
            self.changeEmailItemWidgetsTheme()
            self.enableEmailMainWindowMailActionsframeIcons()
            if self.is_inbox:
                if self.current_theme == 'white':
                    self.inbox_step_count_and_all_items_label.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
                else:
                    self.inbox_step_count_and_all_items_label.setStyleSheet("color: black; font-size: 14px; font-weight: bold;")
            else:
                if self.current_theme == 'white':
                    self.step_count_and_all_items_label.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
                else:
                    self.step_count_and_all_items_label.setStyleSheet("color: black; font-size: 14px; font-weight: bold;")
    def changeEmailItemWidgetsTheme(self):
        if self.is_inbox:
            for i in range(self.inbox_email_widgets_listWidget.count()):
                item = self.inbox_email_widgets_listWidget.item(i)
                item_widget = self.inbox_email_widgets_listWidget.itemWidget(item)
                item_widget.current_theme = self.current_theme
                item_widget.setupEmailItemWidgetTheme()
        else:
            for i in range(self.email_widgets_listWidget.count()):
                item = self.email_widgets_listWidget.item(i)
                item_widget = self.email_widgets_listWidget.itemWidget(item)
                item_widget.current_theme = self.current_theme
                item_widget.setupEmailItemWidgetTheme()
    def enableEmailMainWindowMailActionsframeIcons(self):
        if self.is_inbox: 
            if self.current_theme == 'white':
                self.inbox_select_all_toolButton.setIcon            (QIcon(os.path.join(self.icons_dir, 'снять_все_white.png')))
                self.inbox_archive_pushButton.setIcon               (QIcon(os.path.join(self.icons_dir, 'архивировать_white.png')))
                self.inbox_send_to_spam_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'спам_white.png')))
                self.inbox_mark_as_unread_pushButton.setIcon        (QIcon(os.path.join(self.icons_dir, 'непрочитанные_white.png')))
                self.inbox_more_actions_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'ещё_white.png')))
                self.inbox_send_to_trash_pushButton.setIcon         (QIcon(os.path.join(self.icons_dir, 'корзина_white.png')))
                self.inbox_show_previous_messages_pushButton.setIcon(QIcon(os.path.join(self.icons_dir, 'предыдущие_white.png')))
                self.inbox_show_next_messages_pushButton.setIcon    (QIcon(os.path.join(self.icons_dir, 'следующие_white.png')))
            else:
                self.inbox_select_all_toolButton.setIcon            (QIcon(os.path.join(self.icons_dir, 'снять_все_black.png')))
                self.inbox_archive_pushButton.setIcon               (QIcon(os.path.join(self.icons_dir, 'архивировать_black.png')))
                self.inbox_send_to_spam_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'спам_black.png')))
                self.inbox_mark_as_unread_pushButton.setIcon        (QIcon(os.path.join(self.icons_dir, 'непрочитанные_black.png')))
                self.inbox_more_actions_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'ещё_black.png')))
                self.inbox_send_to_trash_pushButton.setIcon         (QIcon(os.path.join(self.icons_dir, 'корзина_black.png')))
                self.inbox_show_previous_messages_pushButton.setIcon(QIcon(os.path.join(self.icons_dir, 'предыдущие_black.png')))
                self.inbox_show_next_messages_pushButton.setIcon    (QIcon(os.path.join(self.icons_dir, 'следующие_black.png')))
        else:
            if self.current_theme == 'white':
                self.select_all_toolButton.setIcon                  (QIcon(os.path.join(self.icons_dir, 'снять_все_white.png')))
                self.archive_pushButton.setIcon                     (QIcon(os.path.join(self.icons_dir, 'архивировать_white.png')))
                self.send_to_spam_pushButton.setIcon                (QIcon(os.path.join(self.icons_dir, 'спам_white.png')))
                self.mark_as_unread_pushButton.setIcon              (QIcon(os.path.join(self.icons_dir, 'непрочитанные_white.png')))
                self.more_actions_pushButton.setIcon                (QIcon(os.path.join(self.icons_dir, 'ещё_white.png')))
                self.send_to_trash_pushButton.setIcon               (QIcon(os.path.join(self.icons_dir, 'корзина_white.png')))
                self.show_previous_messages_pushButton.setIcon      (QIcon(os.path.join(self.icons_dir, 'предыдущие_white.png')))
                self.show_next_messages_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'следующие_white.png')))
            else:
                self.select_all_toolButton.setIcon            (QIcon(os.path.join(self.icons_dir, 'снять_все_black.png')))
                self.archive_pushButton.setIcon               (QIcon(os.path.join(self.icons_dir, 'архивировать_black.png')))
                self.send_to_spam_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'спам_black.png')))
                self.mark_as_unread_pushButton.setIcon        (QIcon(os.path.join(self.icons_dir, 'непрочитанные_black.png')))
                self.more_actions_pushButton.setIcon          (QIcon(os.path.join(self.icons_dir, 'ещё_black.png')))
                self.send_to_trash_pushButton.setIcon         (QIcon(os.path.join(self.icons_dir, 'корзина_black.png')))
                self.show_previous_messages_pushButton.setIcon(QIcon(os.path.join(self.icons_dir, 'предыдущие_black.png')))
                self.show_next_messages_pushButton.setIcon    (QIcon(os.path.join(self.icons_dir, 'следующие_black.png')))

    def changeEmailMainWindowSelectAllIcon(self):
        if self.is_inbox:
            self.all_inbox_items_selected = not self.all_inbox_items_selected
        else:
            self.all_items_selected = not self.all_items_selected

        if self.all_inbox_items_selected and self.Inbox_Top_Content_frame.isEnabled():
            if self.current_theme == 'white':
                self.inbox_select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'выбрать_все_white.png')))
            else:
                self.inbox_select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'выбрать_все_black.png')))

        elif self.Inbox_Top_Content_frame.isEnabled():
            if self.current_theme == 'white':
                self.inbox_select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'снять_все_white.png')))
            else:
                self.inbox_select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'снять_все_black.png')))

        if self.all_items_selected and self.Top_Content_frame.isEnabled():
            if self.current_theme == 'white':
                self.select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'выбрать_все_white.png')))
            else:
                self.select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'выбрать_все_black.png')))

        elif self.Top_Content_frame.isEnabled():
            if self.current_theme == 'white':
                self.select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'снять_все_white.png')))
            else:
                self.select_all_toolButton.setIcon(QIcon(os.path.join(self.icons_dir, 'снять_все_black.png')))
    
    def changeEmailMainWindowImages(self):
        if self.current_image_theme == 1:
            self.current_image_folder = 'black_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "black_1.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "black_1.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "black_1.jpg"))
            self.setupBlackStyles()
            
        elif self.current_image_theme == 2:
            self.current_image_folder = 'blue_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "blue_1.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "blue_2.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "blue_3.jpg"))
            self.setupBlueStyles()

        elif self.current_image_theme == 3:
            self.current_image_folder = 'green_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "green_1.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "green_2.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "green_6.jpg"))
            self.setupGreenStyles()

        elif self.current_image_theme == 4:
            self.current_image_folder = 'pink_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "pink_6.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "pink_5.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "pink_5.jpg"))
            self.setupPinkStyles(); 

        elif self.current_image_theme == 5:
            self.current_image_folder = 'orange_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "orange_4.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "orange_2.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "orange_5.jpg"))
            self.setupOrangeStyles()

        elif self.current_image_theme == 6:
            self.current_image_folder = 'yellow_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "yellow_2.jpeg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "yellow_2.jpeg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "yellow_3.jpeg"))
            self.setupYellowStyles(); self.current_image_theme += 3

        elif self.current_image_theme == 7:
            self.current_image_folder = 'purple_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "purple_1.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "purple_2.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "purple_2.jpg"))
            self.setupPurpleStyles()

        elif self.current_image_theme == 8:
            self.current_image_folder = 'red_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "red_1.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "red_2.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "red_2.jpg"))
            self.setupRedStyles()

        elif self.current_image_theme == 9:
            self.current_image_folder = 'white_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "white_1.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "white_1.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "white_1.jpg"))
            self.setupWhiteStyles()

        elif self.current_image_theme == 10:
            self.current_image_folder = 'grey_images'
            self.page_0_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "grey_1.jpg"))
            self.page_1_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "grey_3.jpg"))
            self.page_2_background_image = QPixmap(os.path.join(self.images_dir, self.current_image_folder, "grey_4.jpg"))
            self.current_image_theme = 2
            self.setupGreyStyles()

        self.current_image_theme += 1
        self.set_current_index(self.current_page_index)
        self.change_window_size()

    def changeEmailMainWindowStyleSheet(self):
        if self.change_style_sheet == 1:
            self.setupBlackStyles()
        elif self.change_style_sheet == 2:
            self.setupBlueStyles()
        elif self.change_style_sheet == 3:
            self.setupGreenStyles()
        elif self.change_style_sheet == 4:
            self.setupGreyStyles()
        elif self.change_style_sheet == 5:
            self.setupOrangeStyles()
        elif self.change_style_sheet == 6:
            self.setupPinkStyles(); self.change_style_sheet += 3
        elif self.change_style_sheet == 7:
            self.setupPurpleStyles()
        elif self.change_style_sheet == 8:
            self.setupRedStyles()
        elif self.change_style_sheet == 9:
            self.setupWhiteStyles()
        elif self.change_style_sheet == 10:
            self.setupYellowStyles()
            self.change_style_sheet = 1
        self.change_style_sheet += 1
        self.change_window_size()

    def setDefaultImages(self):
        self.page_0_background_image = None
        self.page_1_background_image = None
        self.page_2_background_image = None
        self.background_image = None
        self.change_window_size()

    def change_window_size(self):
        self.resize(self.width() + 1, self.height() + 1)
        self.resize(self.width() - 1, self.height() - 1)

class Email_Item_Widget_settings:
    def setupEmailItemWidgetIcons(self):
        self.pushButton.setIcon                    (QIcon(os.path.join(self.icons_dir, 'gmail.png')))
        self.pushButton_2.setIcon                  (QIcon(os.path.join(self.icons_dir, 'gmail.png')))
        self.pushButton_3.setIcon                  (QIcon(os.path.join(self.icons_dir, 'gmail.png')))
        self.pushButton_4.setIcon                  (QIcon(os.path.join(self.icons_dir, 'gmail.png')))
    
    def setupEmailItemWidgetSettings(self, item, data, category, current_theme):
        self.pushButton.clicked.connect            (lambda: self.button_clicked(0))
        self.pushButton_2.clicked.connect          (lambda: self.button_clicked(1))
        self.pushButton_3.clicked.connect          (lambda: self.button_clicked(2))
        self.pushButton_4.clicked.connect          (lambda: self.button_clicked(3))

        self.item_subject_lbl.setText     (f'{data.get("subject")}')
        self.item_from_lbl.setText        (f'{data.get("sender")}')
        self.item_snippet_lbl.setText     (f'{data.get("snippet")}')
        self.item_internalDate_lbl.setText(f'{data.get("internalDate")}')

        self.button_animation = QPropertyAnimation (self.Manipulation_Buttons_frame, b"minimumWidth")
        self.button_animation.setDuration(200)
        self.enterEvent =                           lambda      event: self.custom_enterEvent(event)
        self.leaveEvent =                           lambda      event: self.custom_leaveEvent(event)

        self.item_id = data.get("id")
        self.saved_item = item
        self.saved_data = data
        self.category = category
        self.current_theme = current_theme
        self.icons_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MainWindowICONS")

    def button_clicked(self, index):
        label_texts = [
            self.item_from_lbl.text(),
            self.item_subject_lbl.text(),
            self.item_snippet_lbl.text(),
            self.item_internalDate_lbl.text()
        ]
        print(label_texts[index])

    def setupEmailItemWidgetTheme(self):
        if self.current_theme == 'white':
            self.setStyleSheet('''
                QFrame QLabel {
                    color: white; 
                    font-size: 14px;
                    font-weight: bold;
                }
            ''')
        if self.current_theme == 'black':
            self.setStyleSheet('''
                QFrame QLabel {
                    color: black; 
                    font-size: 14px;
                    font-weight: bold;
                }
            ''')

class Window_Frame_settings:
    def custom_mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            pos = event.globalPosition().toPoint()


            if self.Top_content.geometry().contains(self.Top_content.mapFromGlobal(pos)):
                self.drag_position = pos - self.frameGeometry().topLeft()
                self.dragging = True
                return
            
            self.drag_position = None
            self.dragging = False

            geo = self.geometry()
            border_width = 15

            if geo.adjusted(-border_width, -border_width, border_width, border_width).contains(pos):
                left = geo.left()
                right = geo.right()
                top = geo.top()
                bottom = geo.bottom()

                if pos.x() <= left + border_width:
                    self.resizing_edge = 'left'
                elif pos.x() >= right - border_width:
                    self.resizing_edge = 'right'
                if pos.y() <= top + border_width:
                    self.resizing_edge = 'top'
                elif pos.y() >= bottom - border_width:
                    self.resizing_edge = 'bottom'

                if pos.x() <= left + border_width and pos.y() <= top + border_width:
                    self.resizing_edge = 'top-left'
                elif pos.x() >= right - border_width and pos.y() <= top + border_width:
                    self.resizing_edge = 'top-right'
                elif pos.x() <= left + border_width and pos.y() >= bottom - border_width:
                    self.resizing_edge = 'bottom-left'
                elif pos.x() >= right - border_width and pos.y() >= bottom - border_width:
                    self.resizing_edge = 'bottom-right'

                if self.resizing_edge:
                    self.resizing = True
                    self.start_pos = pos
                    self.start_rect = self.geometry()
                return
            
    def custom_mouseMoveEvent(self, event: QMouseEvent):
        pos = event.globalPosition().toPoint()
        if event.buttons() & Qt.LeftButton and self.dragging:
            if not self.drag_position == None:
                self.move(event.globalPosition().toPoint() - self.drag_position)
                return
        else:
            self.unsetCursor()

        geo = self.geometry()

        border_width = 15


        if geo.adjusted(-border_width, -border_width, border_width, border_width).contains(pos):
            
            self.dragging = True
            left = geo.left()
            right = geo.right()
            top = geo.top()
            bottom = geo.bottom()

            cursor_shape = Qt.ArrowCursor

            if pos.x() <= left + border_width:
                cursor_shape = Qt.SizeHorCursor
            elif pos.x() >= right - border_width:
                cursor_shape = Qt.SizeHorCursor
            elif pos.y() <= top + border_width:
                cursor_shape = Qt.SizeVerCursor
            elif pos.y() >= bottom - border_width:
                cursor_shape = Qt.SizeVerCursor

            if pos.x() <= left + border_width and pos.y() <= top + border_width:
                cursor_shape = Qt.SizeFDiagCursor
            elif pos.x() >= right - border_width and pos.y() <= top + border_width:
                cursor_shape = Qt.SizeBDiagCursor
            elif pos.x() <= left + border_width and pos.y() >= bottom - border_width:
                cursor_shape = Qt.SizeBDiagCursor
            elif pos.x() >= right - border_width and pos.y() >= bottom - border_width:
                cursor_shape = Qt.SizeFDiagCursor

            self.setCursor(cursor_shape)
        else:
            self.unsetCursor()
            

        if self.resizing:
            delta = event.globalPosition().toPoint() - self.start_pos
            new_rect = QRect(self.start_rect)

            min_width, min_height = self.minimumSize().width() - 1, self.minimumSize().height() - 1

            if self.resizing_edge == 'top-left':
                new_rect.setTopLeft(self.start_rect.topLeft() + delta)
                if new_rect.width() < min_width:
                    new_rect.setLeft(self.start_rect.right() - min_width)
                if new_rect.height() < min_height:
                    new_rect.setTop(self.start_rect.bottom() - min_height)
            elif self.resizing_edge == 'top-right':
                new_rect.setTopRight(self.start_rect.topRight() + delta)
                if new_rect.width() < min_width:
                    new_rect.setRight(self.start_rect.left() + min_width)
                if new_rect.height() < min_height:
                    new_rect.setTop(self.start_rect.bottom() - min_height)
            elif self.resizing_edge == 'bottom-left':
                new_rect.setBottomLeft(self.start_rect.bottomLeft() + delta)
                if new_rect.width() < min_width:
                    new_rect.setLeft(self.start_rect.right() - min_width)
                if new_rect.height() < min_height:
                    new_rect.setBottom(self.start_rect.top() + min_height)
            elif self.resizing_edge == 'bottom-right':
                new_rect.setBottomRight(self.start_rect.bottomRight() + delta)
                if new_rect.width() < min_width:
                    new_rect.setRight(self.start_rect.left() + min_width)
                if new_rect.height() < min_height:
                    new_rect.setBottom(self.start_rect.top() + min_height)
            elif self.resizing_edge == 'left':
                new_rect.setLeft(self.start_rect.left() + delta.x())
                if new_rect.width() < min_width:
                    new_rect.setLeft(self.start_rect.right() - min_width)
            elif self.resizing_edge == 'right':
                new_rect.setRight(self.start_rect.right() + delta.x())
                if new_rect.width() < min_width:
                    new_rect.setRight(self.start_rect.left() + min_width)
            elif self.resizing_edge == 'top':
                new_rect.setTop(self.start_rect.top() + delta.y())
                if new_rect.height() < min_height:
                    new_rect.setTop(self.start_rect.bottom() - min_height)
            elif self.resizing_edge == 'bottom':
                new_rect.setBottom(self.start_rect.bottom() + delta.y())
                if new_rect.height() < min_height:
                    new_rect.setBottom(self.start_rect.top() + min_height)

            self.setGeometry(new_rect)

    def custom_mouseReleaseEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.dragging = False
            self.resizing = False
            self.resizing_edge = None
            self.drag_position = None
            self.unsetCursor()

    def toggleMaximized(self):
        screen = QApplication.primaryScreen()
        screen_size = screen.availableGeometry()

        screen_width = screen_size.width()
        screen_height = screen_size.height()

        if self.width() == screen_width + 30 and self.height() == screen_height + 30:
            self.resize(830, 472)
            self.move((screen_width / 2) - 415, (screen_height / 2)  - 236)
        else:
            self.resize(screen_width + 30, screen_height + 30)
            self.move(-15,-15)