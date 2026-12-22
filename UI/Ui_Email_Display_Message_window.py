from PySide6.QtWidgets import QVBoxLayout, QTextBrowser, QTextEdit, QLabel
from PySide6.QtCore import QMetaObject
from PySide6.QtWebEngineWidgets import QWebEngineView

class Ui_Email_Display_Message_window(object):
    def setupUi(self, Email_Display_Message_window):
        if not Email_Display_Message_window.objectName():
            Email_Display_Message_window.setObjectName(u"Email_Display_Message_window")
        Email_Display_Message_window.resize(1381, 551)
        self.main_layout = QVBoxLayout(Email_Display_Message_window)
        #self.textEdit = QLabel(Email_Display_Message_window)
        self.textEdit = QWebEngineView(Email_Display_Message_window)
        #self.textEdit = QTextEdit(Email_Display_Message_window)
        #self.textEdit = QTextBrowser(Email_Display_Message_window)
        #self.textEdit.setReadOnly(True)  # Устанавливаем режим только для чтения
#         self.textEdit.setStyleSheet(u"QTextBrowser {\n"
# "	color:#999999; \n"
# "    background-color: #ffffff;\n"
# "    border: 1px solid #d3d3d3;\n"
# "    padding: 5px;\n"
# "}\n"
# "\n"
# "QTextBrowser:focus {\n"
# "    border: 1px solid #000000;\n"
# "}\n"
# "\n"
# "QScrollBar:vertical {\n"
# "    width: 10px;\n"
# "    border: 1px solid #ffffff;\n"
# "    background: #ffffff;\n"
# "}\n"
# "\n"
# "QScrollBar:vertical:hover {\n"
# "    background: #e0e0e0;\n"
# "    border: 1px solid #c0c0c0;\n"
# "    width: 10px;\n"
# "}\n"
# "\n"
# "QScrollBar::handle:vertical {\n"
# "    background: #c0c0c0;\n"
# "    min-height: 60px;\n"
# "	margin: 0px;\n"
# "}\n"
# "\n"
# "QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
# "    height: 0;\n"
# "}")
        self.main_layout.addWidget(self.textEdit)
        #self.main_layout.addWidget(self.textEdit)

        self.retranslateUi(Email_Display_Message_window)

        QMetaObject.connectSlotsByName(Email_Display_Message_window)
    # setupUi

    def retranslateUi(self, Email_Display_Message_window):
        Email_Display_Message_window.setWindowTitle("")
    # retranslateUi