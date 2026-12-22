from PySide6.QtWidgets import QMessageBox

class MessageBoxHandler:
    @staticmethod
    def show_message(text, icon=QMessageBox.Information): msg_box = QMessageBox(); msg_box.setIcon(icon); msg_box.setText(text); msg_box.exec()     
    @staticmethod
    def show_service_unavailable_error():   MessageBoxHandler.show_message('Ошибка: Сервис недоступен', QMessageBox.Critical)
    @staticmethod
    def show_sender_missing_error():        MessageBoxHandler.show_message('Ошибка: Отправитель не указан', QMessageBox.Critical)
    @staticmethod
    def show_message_sent_success():        MessageBoxHandler.show_message('Сообщение отправлено!', QMessageBox.Information)
    @staticmethod
    def show_message_send_failed():         MessageBoxHandler.show_message('Не удалось отправить сообщение!', QMessageBox.Critical)
    @staticmethod
    def show_link_open_failed_error():      MessageBoxHandler.show_message('Ошибка: Не удалось открыть ссылку!', QMessageBox.Critical)
    @staticmethod
    def show_invalid_link_error():          MessageBoxHandler.show_message('Ошибка: Введена некорректная ссылка!', QMessageBox.Critical)
    @staticmethod
    def show_task_deadline_missing_error(): MessageBoxHandler.show_message('Ошибка: Выберите срок выполнения задачи!', QMessageBox.Critical)
    @staticmethod
    def show_task_name_missing_error():     MessageBoxHandler.show_message('Ошибка: Укажите название задачи!', QMessageBox.Critical)
    @staticmethod
    def show_task_creation_success():       MessageBoxHandler.show_message('Задача создана!', QMessageBox.Information)
    @staticmethod
    def show_link_open_failed_error():      MessageBoxHandler.show_message('Ошибка: Не удалось открыть ссылку!', QMessageBox.Critical)
    @staticmethod
    def show_invalid_link_error():          MessageBoxHandler.show_message('Ошибка: Введена некорректная ссылка!', QMessageBox.Critical)