# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'NameDialogWindowNdxNOW.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

class Ui_Name_Dialog_window(object):
    def setupUi(self, Name_Dialog_window):
        if not Name_Dialog_window.objectName():
            Name_Dialog_window.setObjectName(u"Name_Dialog_window")
        Name_Dialog_window.resize(249, 90)
        Name_Dialog_window.setMinimumSize(QSize(249, 90))
        Name_Dialog_window.setMaximumSize(QSize(249, 90))
        self.cancel_pushButton = QPushButton(Name_Dialog_window)
        self.cancel_pushButton.setObjectName(u"cancel_pushButton")
        self.cancel_pushButton.setGeometry(QRect(130, 50, 111, 31))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setBold(True)
        font.setUnderline(False)
        font.setStrikeOut(False)
        self.cancel_pushButton.setFont(font)
        self.cancel_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 16px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 14px;\n"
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
        self.accept_pushButton = QPushButton(Name_Dialog_window)
        self.accept_pushButton.setObjectName(u"accept_pushButton")
        self.accept_pushButton.setGeometry(QRect(10, 50, 111, 31))
        self.accept_pushButton.setFont(font)
        self.accept_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 14px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 14px;\n"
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
        self.task_name_lineEdit = QLineEdit(Name_Dialog_window)
        self.task_name_lineEdit.setObjectName(u"task_name_lineEdit")
        self.task_name_lineEdit.setGeometry(QRect(10, 10, 231, 31))
        self.task_name_lineEdit.setMinimumSize(QSize(113, 22))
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
        self.task_name_lineEdit.setPalette(palette)
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(12)
        self.task_name_lineEdit.setFont(font1)
        self.task_name_lineEdit.setStyleSheet(u"QLineEdit {\n"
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

        self.retranslateUi(Name_Dialog_window)

        QMetaObject.connectSlotsByName(Name_Dialog_window)
    # setupUi

    def retranslateUi(self, Name_Dialog_window):
        Name_Dialog_window.setWindowTitle("")
        self.cancel_pushButton.setText(QCoreApplication.translate("Name_Dialog_window", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
        self.accept_pushButton.setText(QCoreApplication.translate("Name_Dialog_window", u"\u041e\u041a", None))
    # retranslateUi