# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'EmailSendWindowzTmKWj.ui'
##
## Created by: Qt User Interface Compiler version 6.4.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTextEdit, QToolButton,
    QWidget)

class Ui_Email_Send_window(object):
    def setupUi(self, Email_Send_window):
        if not Email_Send_window.objectName():
            Email_Send_window.setObjectName(u"Email_Send_window")
        Email_Send_window.resize(809, 459)
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Email_Send_window.sizePolicy().hasHeightForWidth())
        Email_Send_window.setSizePolicy(sizePolicy)
        Email_Send_window.setMinimumSize(QSize(809, 459))
        Email_Send_window.setMaximumSize(QSize(809, 459))
        Email_Send_window.setWindowOpacity(1.000000000000000)
        Email_Send_window.setStyleSheet(u"")
        self.message_subject_lineEdit = QLineEdit(Email_Send_window)
        self.message_subject_lineEdit.setObjectName(u"message_subject_lineEdit")
        self.message_subject_lineEdit.setGeometry(QRect(70, 50, 731, 31))
        self.message_subject_lineEdit.setMinimumSize(QSize(113, 22))
        palette = QPalette()
        brush = QBrush(QColor(153, 153, 153, 255))
        brush.setStyle(Qt.SolidPattern)
        palette.setBrush(QPalette.Active, QPalette.WindowText, brush)
        brush1 = QBrush(QColor(255, 255, 255, 255))
        brush1.setStyle(Qt.SolidPattern)
        palette.setBrush(QPalette.Active, QPalette.Button, brush1)
        palette.setBrush(QPalette.Active, QPalette.Text, brush)
        palette.setBrush(QPalette.Active, QPalette.ButtonText, brush)
        palette.setBrush(QPalette.Active, QPalette.Base, brush1)
        palette.setBrush(QPalette.Active, QPalette.Window, brush1)
        brush2 = QBrush(QColor(143, 148, 215, 255))
        brush2.setStyle(Qt.SolidPattern)
        palette.setBrush(QPalette.Active, QPalette.Highlight, brush2)
        palette.setBrush(QPalette.Active, QPalette.HighlightedText, brush1)
        brush3 = QBrush(QColor(153, 153, 153, 128))
        brush3.setStyle(Qt.SolidPattern)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.Active, QPalette.PlaceholderText, brush3)
#endif
        palette.setBrush(QPalette.Inactive, QPalette.WindowText, brush)
        palette.setBrush(QPalette.Inactive, QPalette.Button, brush1)
        palette.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette.setBrush(QPalette.Inactive, QPalette.ButtonText, brush)
        palette.setBrush(QPalette.Inactive, QPalette.Base, brush1)
        palette.setBrush(QPalette.Inactive, QPalette.Window, brush1)
        palette.setBrush(QPalette.Inactive, QPalette.Highlight, brush2)
        palette.setBrush(QPalette.Inactive, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.Inactive, QPalette.PlaceholderText, brush3)
#endif
        palette.setBrush(QPalette.Disabled, QPalette.WindowText, brush)
        palette.setBrush(QPalette.Disabled, QPalette.Button, brush1)
        palette.setBrush(QPalette.Disabled, QPalette.Text, brush)
        palette.setBrush(QPalette.Disabled, QPalette.ButtonText, brush)
        palette.setBrush(QPalette.Disabled, QPalette.Base, brush1)
        palette.setBrush(QPalette.Disabled, QPalette.Window, brush1)
        palette.setBrush(QPalette.Disabled, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.Disabled, QPalette.PlaceholderText, brush3)
#endif
        self.message_subject_lineEdit.setPalette(palette)
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.message_subject_lineEdit.setFont(font)
        self.message_subject_lineEdit.setStyleSheet(u"QLineEdit {\n"
"	color:#999999; \n"
"	border-radius: 10px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #000000;\n"
"}")
        self.message_to_lbl = QLabel(Email_Send_window)
        self.message_to_lbl.setObjectName(u"message_to_lbl")
        self.message_to_lbl.setGeometry(QRect(10, 10, 61, 31))
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setBold(True)
        self.message_to_lbl.setFont(font1)
        self.message_to_lbl.setStyleSheet(u"color: #999999;")
        self.attachments_pushButton = QPushButton(Email_Send_window)
        self.attachments_pushButton.setObjectName(u"attachments_pushButton")
        self.attachments_pushButton.setGeometry(QRect(170, 420, 161, 31))
        font2 = QFont()
        font2.setFamilies([u"Arial"])
        font2.setBold(True)
        font2.setUnderline(False)
        font2.setStrikeOut(False)
        self.attachments_pushButton.setFont(font2)
        self.attachments_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 14px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"    background-color:#eff6ff;\n"
"    color:#999999;\n"
"}\n"
"\n"
"QPushButton::pressed {\n"
"    background-color: #9ac2ff;\n"
"    color: #3a3a56;\n"
"    border: 1px solid #32324a;\n"
"}")
        self.message_subject_lbl = QLabel(Email_Send_window)
        self.message_subject_lbl.setObjectName(u"message_subject_lbl")
        self.message_subject_lbl.setGeometry(QRect(10, 50, 61, 31))
        self.message_subject_lbl.setFont(font1)
        self.message_subject_lbl.setStyleSheet(u"color: #999999;")
        self.send_message_pushButton = QPushButton(Email_Send_window)
        self.send_message_pushButton.setObjectName(u"send_message_pushButton")
        self.send_message_pushButton.setGeometry(QRect(10, 420, 151, 31))
        self.send_message_pushButton.setFont(font2)
        self.send_message_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 14px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"    background-color:#eff6ff;\n"
"    color:#999999;\n"
"}\n"
"\n"
"QPushButton::pressed {\n"
"    background-color: #9ac2ff;\n"
"    color: #3a3a56;\n"
"    border: 1px solid #32324a;\n"
"}")
        self.message_to_lineEdit = QLineEdit(Email_Send_window)
        self.message_to_lineEdit.setObjectName(u"message_to_lineEdit")
        self.message_to_lineEdit.setGeometry(QRect(70, 10, 731, 31))
        self.message_to_lineEdit.setMinimumSize(QSize(113, 22))
        palette1 = QPalette()
        palette1.setBrush(QPalette.Active, QPalette.WindowText, brush)
        palette1.setBrush(QPalette.Active, QPalette.Button, brush1)
        palette1.setBrush(QPalette.Active, QPalette.Text, brush)
        palette1.setBrush(QPalette.Active, QPalette.ButtonText, brush)
        palette1.setBrush(QPalette.Active, QPalette.Base, brush1)
        palette1.setBrush(QPalette.Active, QPalette.Window, brush1)
        palette1.setBrush(QPalette.Active, QPalette.Highlight, brush2)
        palette1.setBrush(QPalette.Active, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette1.setBrush(QPalette.Active, QPalette.PlaceholderText, brush3)
#endif
        palette1.setBrush(QPalette.Inactive, QPalette.WindowText, brush)
        palette1.setBrush(QPalette.Inactive, QPalette.Button, brush1)
        palette1.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette1.setBrush(QPalette.Inactive, QPalette.ButtonText, brush)
        palette1.setBrush(QPalette.Inactive, QPalette.Base, brush1)
        palette1.setBrush(QPalette.Inactive, QPalette.Window, brush1)
        palette1.setBrush(QPalette.Inactive, QPalette.Highlight, brush2)
        palette1.setBrush(QPalette.Inactive, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette1.setBrush(QPalette.Inactive, QPalette.PlaceholderText, brush3)
#endif
        palette1.setBrush(QPalette.Disabled, QPalette.WindowText, brush)
        palette1.setBrush(QPalette.Disabled, QPalette.Button, brush1)
        palette1.setBrush(QPalette.Disabled, QPalette.Text, brush)
        palette1.setBrush(QPalette.Disabled, QPalette.ButtonText, brush)
        palette1.setBrush(QPalette.Disabled, QPalette.Base, brush1)
        palette1.setBrush(QPalette.Disabled, QPalette.Window, brush1)
        palette1.setBrush(QPalette.Disabled, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette1.setBrush(QPalette.Disabled, QPalette.PlaceholderText, brush3)
#endif
        self.message_to_lineEdit.setPalette(palette1)
        self.message_to_lineEdit.setFont(font)
        self.message_to_lineEdit.setStyleSheet(u"QLineEdit {\n"
"	color:#999999; \n"
"	border-radius: 10px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #000000;\n"
"}")
        self.description_textEdit = QTextEdit(Email_Send_window)
        self.description_textEdit.setObjectName(u"description_textEdit")
        self.description_textEdit.setEnabled(True)
        self.description_textEdit.setGeometry(QRect(10, 130, 791, 281))
        self.description_textEdit.setMinimumSize(QSize(741, 231))
        self.description_textEdit.setMaximumSize(QSize(791, 281))
        palette2 = QPalette()
        palette2.setBrush(QPalette.Active, QPalette.WindowText, brush)
        palette2.setBrush(QPalette.Active, QPalette.Button, brush1)
        palette2.setBrush(QPalette.Active, QPalette.Text, brush)
        palette2.setBrush(QPalette.Active, QPalette.ButtonText, brush)
        palette2.setBrush(QPalette.Active, QPalette.Base, brush1)
        palette2.setBrush(QPalette.Active, QPalette.Window, brush1)
        palette2.setBrush(QPalette.Active, QPalette.Highlight, brush2)
        palette2.setBrush(QPalette.Active, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette2.setBrush(QPalette.Active, QPalette.PlaceholderText, brush3)
#endif
        palette2.setBrush(QPalette.Inactive, QPalette.WindowText, brush)
        palette2.setBrush(QPalette.Inactive, QPalette.Button, brush1)
        palette2.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette2.setBrush(QPalette.Inactive, QPalette.ButtonText, brush)
        palette2.setBrush(QPalette.Inactive, QPalette.Base, brush1)
        palette2.setBrush(QPalette.Inactive, QPalette.Window, brush1)
        palette2.setBrush(QPalette.Inactive, QPalette.Highlight, brush2)
        palette2.setBrush(QPalette.Inactive, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette2.setBrush(QPalette.Inactive, QPalette.PlaceholderText, brush3)
#endif
        palette2.setBrush(QPalette.Disabled, QPalette.WindowText, brush)
        palette2.setBrush(QPalette.Disabled, QPalette.Button, brush1)
        palette2.setBrush(QPalette.Disabled, QPalette.Text, brush)
        palette2.setBrush(QPalette.Disabled, QPalette.ButtonText, brush)
        palette2.setBrush(QPalette.Disabled, QPalette.Base, brush1)
        palette2.setBrush(QPalette.Disabled, QPalette.Window, brush1)
        palette2.setBrush(QPalette.Disabled, QPalette.HighlightedText, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette2.setBrush(QPalette.Disabled, QPalette.PlaceholderText, brush3)
#endif
        self.description_textEdit.setPalette(palette2)
        self.description_textEdit.setFont(font1)
        self.description_textEdit.setStyleSheet(u"QTextEdit {\n"
"	color:#999999; \n"
"	border-radius: 15px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QTextEdit:focus {\n"
"    border: 1px solid #000000;\n"
"}\n"
"\n"
"QScrollBar:vertical {\n"
"    width: 10px;\n"
"    border: 1px solid #ffffff;\n"
"    background: #ffffff;\n"
"}\n"
"\n"
"QScrollBar:vertical:hover {\n"
"    background: #e0e0e0;\n"
"    border: 1px solid #c0c0c0;\n"
"    width: 10px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #c0c0c0;\n"
"    min-height: 60px;\n"
"	margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    height: 0;\n"
"}")
        self.start_set_link_window_toolButton = QToolButton(Email_Send_window)
        self.start_set_link_window_toolButton.setObjectName(u"start_set_link_window_toolButton")
        self.start_set_link_window_toolButton.setGeometry(QRect(770, 90, 31, 31))
        self.start_set_link_window_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.font_type_comboBox = QComboBox(Email_Send_window)
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.addItem("")
        self.font_type_comboBox.setObjectName(u"font_type_comboBox")
        self.font_type_comboBox.setGeometry(QRect(10, 90, 141, 31))
        palette3 = QPalette()
        palette3.setBrush(QPalette.Active, QPalette.WindowText, brush)
        palette3.setBrush(QPalette.Active, QPalette.Button, brush1)
        palette3.setBrush(QPalette.Active, QPalette.Text, brush)
        palette3.setBrush(QPalette.Active, QPalette.ButtonText, brush)
        palette3.setBrush(QPalette.Active, QPalette.Base, brush1)
        palette3.setBrush(QPalette.Active, QPalette.Window, brush1)
        brush4 = QBrush(QColor(166, 200, 215, 255))
        brush4.setStyle(Qt.SolidPattern)
        palette3.setBrush(QPalette.Active, QPalette.Highlight, brush4)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette3.setBrush(QPalette.Active, QPalette.PlaceholderText, brush3)
#endif
        palette3.setBrush(QPalette.Inactive, QPalette.WindowText, brush)
        palette3.setBrush(QPalette.Inactive, QPalette.Button, brush1)
        palette3.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette3.setBrush(QPalette.Inactive, QPalette.ButtonText, brush)
        palette3.setBrush(QPalette.Inactive, QPalette.Base, brush1)
        palette3.setBrush(QPalette.Inactive, QPalette.Window, brush1)
        palette3.setBrush(QPalette.Inactive, QPalette.Highlight, brush4)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette3.setBrush(QPalette.Inactive, QPalette.PlaceholderText, brush3)
#endif
        palette3.setBrush(QPalette.Disabled, QPalette.WindowText, brush)
        palette3.setBrush(QPalette.Disabled, QPalette.Button, brush1)
        palette3.setBrush(QPalette.Disabled, QPalette.Text, brush)
        palette3.setBrush(QPalette.Disabled, QPalette.ButtonText, brush)
        palette3.setBrush(QPalette.Disabled, QPalette.Base, brush1)
        palette3.setBrush(QPalette.Disabled, QPalette.Window, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette3.setBrush(QPalette.Disabled, QPalette.PlaceholderText, brush3)
#endif
        self.font_type_comboBox.setPalette(palette3)
        font3 = QFont()
        font3.setFamilies([u"Arial"])
        font3.setPointSize(10)
        font3.setBold(True)
        self.font_type_comboBox.setFont(font3)
        self.font_type_comboBox.setStyleSheet(u"QComboBox {\n"
"	color:#999999; \n"
"	border-radius: 5px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QComboBox::hover {\n"
"    background-color: #eff6ff;\n"
"    color:#999999;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView::item:selected {\n"
"    background-color: #eff6ff;\n"
"    color: #999999;\n"
"    border: 1px solid #d3d3d3;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView:focus {\n"
"    border: 1px solid #d3d3d3;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    color:#999999;\n"
"    background-color: #ffffff;\n"
"	font-size: 14px;\n"
"	border: 1px solid #d3d3d3;\n"
"	outline: None;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView::item::hover {\n"
"    background-color: #CDE7FF;\n"
" 	color:#999999;\n"
"    border: 1px solid #D3D3D3;\n"
"}\n"
"\n"
"QScrollBar:vertical {\n"
"    width: 10px;\n"
"    border: 1px solid #ffffff;\n"
"    background: #ffffff;\n"
"}\n"
"\n"
"QScrollBar:vertical:hover {\n"
"    background: #e0e0e0;\n"
"    border: 1p"
                        "x solid #c0c0c0;\n"
"    width: 10px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #c0c0c0;\n"
"    min-height: 1px;\n"
"	margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    height: 0;\n"
"}")
        self.font_type_comboBox.setInsertPolicy(QComboBox.InsertAtBottom)
        self.bold_toolButton = QToolButton(Email_Send_window)
        self.bold_toolButton.setObjectName(u"bold_toolButton")
        self.bold_toolButton.setGeometry(QRect(290, 90, 31, 31))
        self.bold_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::checked {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.bold_toolButton.setCheckable(True)
        self.font_size_comboBox = QComboBox(Email_Send_window)
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.setObjectName(u"font_size_comboBox")
        self.font_size_comboBox.setGeometry(QRect(160, 90, 111, 31))
        self.font_size_comboBox.setFont(font3)
        self.font_size_comboBox.setStyleSheet(u"QComboBox {\n"
"	color:#999999; \n"
"	border-radius: 5px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QComboBox::hover {\n"
"    background-color: #eff6ff;\n"
"    color:#999999;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    color:#999999;\n"
"    background-color: #ffffff;\n"
"	font-size: 14px;\n"
"	border: 1px solid #d3d3d3;\n"
"	outline: None;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView::item:selected {\n"
"    background-color: #eff6ff;\n"
"    color: #999999;\n"
"    border: 1px solid #d3d3d3;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView::item::hover {\n"
"    background-color: #cde7ff;\n"
" 	color:#999999;\n"
"    border: 1px solid #d3d3d3;\n"
"}")
        self.font_size_comboBox.setInsertPolicy(QComboBox.InsertAtBottom)
        self.italic_toolButton = QToolButton(Email_Send_window)
        self.italic_toolButton.setObjectName(u"italic_toolButton")
        self.italic_toolButton.setGeometry(QRect(330, 90, 31, 31))
        self.italic_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::checked {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.italic_toolButton.setCheckable(True)
        self.underline_toolButton = QToolButton(Email_Send_window)
        self.underline_toolButton.setObjectName(u"underline_toolButton")
        self.underline_toolButton.setGeometry(QRect(370, 90, 31, 31))
        self.underline_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::checked {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.underline_toolButton.setCheckable(True)
        self.bulleted_list_toolButton = QToolButton(Email_Send_window)
        self.bulleted_list_toolButton.setObjectName(u"bulleted_list_toolButton")
        self.bulleted_list_toolButton.setGeometry(QRect(710, 90, 31, 31))
        self.bulleted_list_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.bulleted_list_toolButton.setCheckable(False)
        self.numbered_list_toolButton = QToolButton(Email_Send_window)
        self.numbered_list_toolButton.setObjectName(u"numbered_list_toolButton")
        self.numbered_list_toolButton.setGeometry(QRect(670, 90, 31, 31))
        self.numbered_list_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.numbered_list_toolButton.setCheckable(False)
        self.edit_attachments_pushButton = QPushButton(Email_Send_window)
        self.edit_attachments_pushButton.setObjectName(u"edit_attachments_pushButton")
        self.edit_attachments_pushButton.setGeometry(QRect(340, 420, 201, 31))
        self.edit_attachments_pushButton.setFont(font2)
        self.edit_attachments_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 14px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"    background-color:#eff6ff;\n"
"    color:#999999;\n"
"}\n"
"\n"
"QPushButton::pressed {\n"
"    background-color: #9ac2ff;\n"
"    color: #3a3a56;\n"
"    border: 1px solid #32324a;\n"
"}")
        self.background_color_toolButton = QToolButton(Email_Send_window)
        self.background_color_toolButton.setObjectName(u"background_color_toolButton")
        self.background_color_toolButton.setGeometry(QRect(470, 90, 31, 31))
        self.background_color_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.background_color_toolButton.setCheckable(False)
        self.text_color_toolButton = QToolButton(Email_Send_window)
        self.text_color_toolButton.setObjectName(u"text_color_toolButton")
        self.text_color_toolButton.setGeometry(QRect(430, 90, 31, 31))
        self.text_color_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.text_color_toolButton.setCheckable(False)
        self.align_left_toolButton = QToolButton(Email_Send_window)
        self.align_left_toolButton.setObjectName(u"align_left_toolButton")
        self.align_left_toolButton.setGeometry(QRect(530, 90, 31, 31))
        self.align_left_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.align_left_toolButton.setCheckable(False)
        self.align_right_toolButton = QToolButton(Email_Send_window)
        self.align_right_toolButton.setObjectName(u"align_right_toolButton")
        self.align_right_toolButton.setGeometry(QRect(610, 90, 31, 31))
        self.align_right_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.align_right_toolButton.setCheckable(False)
        self.align_center_toolButton = QToolButton(Email_Send_window)
        self.align_center_toolButton.setObjectName(u"align_center_toolButton")
        self.align_center_toolButton.setGeometry(QRect(570, 90, 31, 31))
        self.align_center_toolButton.setStyleSheet(u"QToolButton {\n"
"  	border-radius: 10px;\n"
"  	background-color: #ffffff;\n"
"  	border: 1px solid #d3d3d3;\n"
"  	padding: 5px;\n"
"}\n"
"\n"
"QToolButton::hover {\n"
"	background-color: #eff6ff;\n"
"}\n"
"\n"
"QToolButton::pressed {\n"
"	background-color: #9ac2ff;\n"
"   	border: 1px solid #32324a;\n"
"}")
        self.align_center_toolButton.setCheckable(False)
        self.save_draft_pushButton = QPushButton(Email_Send_window)
        self.save_draft_pushButton.setObjectName(u"save_draft_pushButton")
        self.save_draft_pushButton.setGeometry(QRect(600, 420, 201, 31))
        self.save_draft_pushButton.setFont(font2)
        self.save_draft_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 14px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"    background-color:#eff6ff;\n"
"    color:#999999;\n"
"}\n"
"\n"
"QPushButton::pressed {\n"
"    background-color: #9ac2ff;\n"
"    color: #3a3a56;\n"
"    border: 1px solid #32324a;\n"
"}")
        self.message_subject_lineEdit.raise_()
        self.message_to_lbl.raise_()
        self.attachments_pushButton.raise_()
        self.message_subject_lbl.raise_()
        self.send_message_pushButton.raise_()
        self.message_to_lineEdit.raise_()
        self.start_set_link_window_toolButton.raise_()
        self.font_type_comboBox.raise_()
        self.bold_toolButton.raise_()
        self.font_size_comboBox.raise_()
        self.italic_toolButton.raise_()
        self.underline_toolButton.raise_()
        self.bulleted_list_toolButton.raise_()
        self.numbered_list_toolButton.raise_()
        self.edit_attachments_pushButton.raise_()
        self.background_color_toolButton.raise_()
        self.text_color_toolButton.raise_()
        self.align_left_toolButton.raise_()
        self.align_right_toolButton.raise_()
        self.align_center_toolButton.raise_()
        self.save_draft_pushButton.raise_()
        self.description_textEdit.raise_()
        QWidget.setTabOrder(self.message_to_lineEdit, self.message_subject_lineEdit)
        QWidget.setTabOrder(self.message_subject_lineEdit, self.font_type_comboBox)
        QWidget.setTabOrder(self.font_type_comboBox, self.font_size_comboBox)
        QWidget.setTabOrder(self.font_size_comboBox, self.bold_toolButton)
        QWidget.setTabOrder(self.bold_toolButton, self.italic_toolButton)
        QWidget.setTabOrder(self.italic_toolButton, self.underline_toolButton)
        QWidget.setTabOrder(self.underline_toolButton, self.text_color_toolButton)
        QWidget.setTabOrder(self.text_color_toolButton, self.background_color_toolButton)
        QWidget.setTabOrder(self.background_color_toolButton, self.align_left_toolButton)
        QWidget.setTabOrder(self.align_left_toolButton, self.align_center_toolButton)
        QWidget.setTabOrder(self.align_center_toolButton, self.align_right_toolButton)
        QWidget.setTabOrder(self.align_right_toolButton, self.numbered_list_toolButton)
        QWidget.setTabOrder(self.numbered_list_toolButton, self.bulleted_list_toolButton)
        QWidget.setTabOrder(self.bulleted_list_toolButton, self.start_set_link_window_toolButton)
        QWidget.setTabOrder(self.start_set_link_window_toolButton, self.description_textEdit)
        QWidget.setTabOrder(self.description_textEdit, self.send_message_pushButton)
        QWidget.setTabOrder(self.send_message_pushButton, self.attachments_pushButton)
        QWidget.setTabOrder(self.attachments_pushButton, self.edit_attachments_pushButton)
        QWidget.setTabOrder(self.edit_attachments_pushButton, self.save_draft_pushButton)

        self.retranslateUi(Email_Send_window)

        QMetaObject.connectSlotsByName(Email_Send_window)
    # setupUi

    def retranslateUi(self, Email_Send_window):
        Email_Send_window.setWindowTitle("")
#if QT_CONFIG(tooltip)
        self.message_to_lbl.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0423\u043a\u0430\u0436\u0438\u0442\u0435 \u043f\u043e\u0447\u0442\u0443 \u043f\u043e\u043b\u0443\u0447\u0430\u0442\u0435\u043b\u044f</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.message_to_lbl.setText(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p><span style=\" font-size:14pt;\">\u041a\u043e\u043c\u0443:</span></p></body></html>", None))
#if QT_CONFIG(tooltip)
        self.attachments_pushButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p><span style=\" font-size:9pt; font-weight:400;\">\u041f\u0440\u0438\u043a\u0440\u0435\u043f\u0438\u0442\u044c \u0444\u0430\u0439\u043b\u044b</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.attachments_pushButton.setText(QCoreApplication.translate("Email_Send_window", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0432\u043b\u043e\u0436\u0435\u043d\u0438\u044f", None))
#if QT_CONFIG(tooltip)
        self.message_subject_lbl.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0442\u0435\u043c\u0443 \u043f\u0438\u0441\u044c\u043c\u0430</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.message_subject_lbl.setText(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p><span style=\" font-size:14pt;\">\u0422\u0435\u043c\u0430:</span></p></body></html>", None))
#if QT_CONFIG(tooltip)
        self.send_message_pushButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p><span style=\" font-size:9pt; font-weight:400;\">\u041e\u0442\u043f\u0440\u0430\u0432\u0438\u0442\u044c</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.send_message_pushButton.setText(QCoreApplication.translate("Email_Send_window", u"\u041e\u0422\u041f\u0420\u0410\u0412\u0418\u0422\u042c", None))
#if QT_CONFIG(tooltip)
        self.start_set_link_window_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0412\u0441\u0442\u0430\u0432\u0438\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0443</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.start_set_link_window_toolButton.setText("")
        self.font_type_comboBox.setItemText(0, QCoreApplication.translate("Email_Send_window", u"\u0411\u0435\u0437 \u0437\u0430\u0441\u0435\u0447\u0435\u043a", u"\u0428\u0440\u0438\u0444\u0442 \u0431\u0435\u0437 \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u044b\u0445 \u043b\u0438\u043d\u0438\u0439 \u043d\u0430 \u043a\u043e\u043d\u0446\u0430\u0445 \u0441\u0438\u043c\u0432\u043e\u043b\u043e\u0432."))
        self.font_type_comboBox.setItemText(1, QCoreApplication.translate("Email_Send_window", u"\u0421 \u0437\u0430\u0441\u0435\u0447\u043a\u0430\u043c\u0438", None))
        self.font_type_comboBox.setItemText(2, QCoreApplication.translate("Email_Send_window", u"\u041c\u043e\u043d\u043e\u0448\u0438\u0440\u0438\u043d\u043d\u044b\u0439", None))
        self.font_type_comboBox.setItemText(3, QCoreApplication.translate("Email_Send_window", u"\u0428\u0438\u0440\u043e\u043a\u0438\u0439", None))
        self.font_type_comboBox.setItemText(4, QCoreApplication.translate("Email_Send_window", u"\u0423\u0437\u043a\u0438\u0439", None))
        self.font_type_comboBox.setItemText(5, QCoreApplication.translate("Email_Send_window", u"Comic Sans MS", None))
        self.font_type_comboBox.setItemText(6, QCoreApplication.translate("Email_Send_window", u"Garamond", None))
        self.font_type_comboBox.setItemText(7, QCoreApplication.translate("Email_Send_window", u"Georgia", None))
        self.font_type_comboBox.setItemText(8, QCoreApplication.translate("Email_Send_window", u"Tahoma", None))
        self.font_type_comboBox.setItemText(9, QCoreApplication.translate("Email_Send_window", u"Trebuchet MS", None))
        self.font_type_comboBox.setItemText(10, QCoreApplication.translate("Email_Send_window", u"Verdana", None))

#if QT_CONFIG(tooltip)
        self.font_type_comboBox.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p><span style=\" font-size:9pt; font-weight:400;\">\u0428\u0440\u0438\u0444\u0442</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.bold_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u041f\u043e\u043b\u0443\u0436\u0438\u0440\u043d\u044b\u0439</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.bold_toolButton.setText("")
        self.font_size_comboBox.setItemText(0, QCoreApplication.translate("Email_Send_window", u"\u041d\u0435\u0431\u043e\u043b\u044c\u0448\u043e\u0439", None))
        self.font_size_comboBox.setItemText(1, QCoreApplication.translate("Email_Send_window", u"\u041e\u0431\u044b\u0447\u043d\u044b\u0439", None))
        self.font_size_comboBox.setItemText(2, QCoreApplication.translate("Email_Send_window", u"\u041a\u0440\u0443\u043f\u043d\u044b\u0439", None))
        self.font_size_comboBox.setItemText(3, QCoreApplication.translate("Email_Send_window", u"\u041e\u0433\u0440\u043e\u043c\u043d\u044b\u0439", None))

#if QT_CONFIG(tooltip)
        self.font_size_comboBox.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p><span style=\" font-size:9pt; font-weight:400;\">\u0420\u0430\u0437\u043c\u0435\u0440</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.italic_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u041a\u0443\u0440\u0441\u0438\u0432</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.italic_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.underline_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u041f\u043e\u0434\u0447\u0435\u0440\u043a\u043d\u0443\u0442\u044b\u0439</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.underline_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.bulleted_list_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u041c\u0430\u0440\u043a\u0438\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.bulleted_list_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.numbered_list_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u041d\u0443\u043c\u0435\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.numbered_list_toolButton.setText("")
        self.edit_attachments_pushButton.setText(QCoreApplication.translate("Email_Send_window", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0432\u043b\u043e\u0436\u0435\u043d\u0438\u044f", None))
#if QT_CONFIG(tooltip)
        self.background_color_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0426\u0432\u0435\u0442 \u0444\u043e\u043d\u0430</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.background_color_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.text_color_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0426\u0432\u0435\u0442 \u0442\u0435\u043a\u0441\u0442\u0430</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.text_color_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.align_left_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u043e \u043b\u0435\u0432\u043e\u043c\u0443 \u043a\u0440\u0430\u044e</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.align_left_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.align_right_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u043e \u043f\u0440\u0430\u0432\u043e\u043c\u0443 \u043a\u0440\u0430\u044e</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.align_right_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.align_center_toolButton.setToolTip(QCoreApplication.translate("Email_Send_window", u"<html><head/><body><p>\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u043e \u0446\u0435\u043d\u0442\u0440\u0443</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.align_center_toolButton.setText("")
        self.save_draft_pushButton.setText(QCoreApplication.translate("Email_Send_window", u"\u0421\u041e\u0425\u0420\u0410\u041d\u0418\u0422\u042c \u0427\u0415\u0420\u041d\u041e\u0412\u0418\u041a", None))
    # retranslateUi