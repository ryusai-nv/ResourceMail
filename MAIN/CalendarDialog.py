from PySide6.QtWidgets import QPushButton, QDialog, QVBoxLayout, QCalendarWidget
from PySide6.QtGui import QFont

class Calendar_dialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Календарь")

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.calendar = QCalendarWidget()
        self.calendar.setStyleSheet("""
            QCalendarWidget {
                background-color: white;
                color: black;
            }
            QCalendarWidget QAbstractItemView {
                background-color: white;
                color: black;
            }
            QCalendarWidget QWidget {
                color: black;
            }
        """)
        layout.addWidget(self.calendar)

        # Кнопка "Подтвердить срок"
        confirm_button = QPushButton("Подтвердить срок")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setBold(True)
        confirm_button.setFont(font)
        confirm_button.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #999999;
                text-align: center;
                font-size: 14px; /* Увеличенный размер шрифта */
                border: 1px solid #d3d3d3;
                border-radius: 12px; /* Увеличенный радиус скругления */
                padding: 8px 16px; /* Увеличенный внутренний отступ */
            }
            QPushButton:hover {
                background-color:#eff6ff;
                color:#999999;
            }
            QPushButton:pressed {
                background-color: #9ac2ff;
                color: #3a3a56;
                border: 1px solid #32324a;
            }
        """)
        confirm_button.clicked.connect(self.accept)
        layout.addWidget(confirm_button)

    def get_selected_date(self):
        return self.calendar.selectedDate().toString("yyyy-MM-dd")