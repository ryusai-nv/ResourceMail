# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'InsertLinkWindowPzYPLa.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QLineEdit,
    QPushButton, QRadioButton, QSizePolicy, QWidget)

class Ui_Insert_Link_window(object):
    def setupUi(self, Insert_Link_window):
        if not Insert_Link_window.objectName():
            Insert_Link_window.setObjectName(u"Insert_Link_window")
        Insert_Link_window.resize(860, 420)
        sizePolicy = QSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Insert_Link_window.sizePolicy().hasHeightForWidth())
        Insert_Link_window.setSizePolicy(sizePolicy)
        Insert_Link_window.setMinimumSize(QSize(767, 326))
        Insert_Link_window.setMaximumSize(QSize(7670, 3260))
        palette = QPalette()
        Insert_Link_window.setPalette(palette)
        Insert_Link_window.setStyleSheet(u"")
        self.frame = QFrame(Insert_Link_window)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(50, 40, 761, 321))
        palette1 = QPalette()
        brush = QBrush(QColor(243, 243, 243, 255))
        brush.setStyle(Qt.SolidPattern)
        palette1.setBrush(QPalette.Active, QPalette.Button, brush)
        palette1.setBrush(QPalette.Active, QPalette.Base, brush)
        palette1.setBrush(QPalette.Active, QPalette.Window, brush)
        palette1.setBrush(QPalette.Inactive, QPalette.Button, brush)
        palette1.setBrush(QPalette.Inactive, QPalette.Base, brush)
        palette1.setBrush(QPalette.Inactive, QPalette.Window, brush)
        palette1.setBrush(QPalette.Disabled, QPalette.Button, brush)
        palette1.setBrush(QPalette.Disabled, QPalette.Base, brush)
        palette1.setBrush(QPalette.Disabled, QPalette.Window, brush)
        self.frame.setPalette(palette1)
        self.frame.setStyleSheet(u"QFrame {\n"
"	border: 1px solid rgba(211, 211, 211, 1);\n"
"	border-radius: 15px;\n"
"	background-color: #f3f3f3;\n"
"}")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.cancel_pushButton = QPushButton(self.frame)
        self.cancel_pushButton.setObjectName(u"cancel_pushButton")
        self.cancel_pushButton.setGeometry(QRect(640, 270, 101, 31))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setBold(True)
        self.cancel_pushButton.setFont(font)
        self.cancel_pushButton.setStyleSheet(u"QPushButton  {\n"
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
        self.what_url_is_in_link_lbl = QLabel(self.frame)
        self.what_url_is_in_link_lbl.setObjectName(u"what_url_is_in_link_lbl")
        self.what_url_is_in_link_lbl.setGeometry(QRect(270, 120, 481, 31))
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(12)
        font1.setBold(True)
        self.what_url_is_in_link_lbl.setFont(font1)
        self.what_url_is_in_link_lbl.setStyleSheet(u"color: #999999; border: none;")
        self.display_text_lbl = QLabel(self.frame)
        self.display_text_lbl.setObjectName(u"display_text_lbl")
        self.display_text_lbl.setGeometry(QRect(20, 70, 171, 31))
        font2 = QFont()
        font2.setFamilies([u"Arial"])
        font2.setPointSize(11)
        font2.setBold(True)
        self.display_text_lbl.setFont(font2)
        self.display_text_lbl.setStyleSheet(u"color: #999999;\n"
"border: none;")
        self.action_confirmation_pushButton = QPushButton(self.frame)
        self.action_confirmation_pushButton.setObjectName(u"action_confirmation_pushButton")
        self.action_confirmation_pushButton.setGeometry(QRect(20, 270, 101, 31))
        self.action_confirmation_pushButton.setFont(font)
        self.action_confirmation_pushButton.setStyleSheet(u"QPushButton  {\n"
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
        self.check_link_pushButton = QPushButton(self.frame)
        self.check_link_pushButton.setObjectName(u"check_link_pushButton")
        self.check_link_pushButton.setGeometry(QRect(270, 200, 151, 31))
        self.check_link_pushButton.setFont(font)
        self.check_link_pushButton.setStyleSheet(u"QPushButton  {\n"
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
        self.display_text_lineEdit = QLineEdit(self.frame)
        self.display_text_lineEdit.setObjectName(u"display_text_lineEdit")
        self.display_text_lineEdit.setGeometry(QRect(190, 70, 561, 31))
        font3 = QFont()
        font3.setFamilies([u"Arial"])
        font3.setPointSize(12)
        self.display_text_lineEdit.setFont(font3)
        self.display_text_lineEdit.setStyleSheet(u"QLineEdit {\n"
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
        self.url_lineEdit = QLineEdit(self.frame)
        self.url_lineEdit.setObjectName(u"url_lineEdit")
        self.url_lineEdit.setGeometry(QRect(270, 160, 481, 31))
        font4 = QFont()
        font4.setFamilies([u"Arial"])
        font4.setPointSize(10)
        self.url_lineEdit.setFont(font4)
        self.url_lineEdit.setStyleSheet(u"QLineEdit {\n"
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
        self.link_to_web_adress_radioButton = QRadioButton(self.frame)
        self.link_to_web_adress_radioButton.setObjectName(u"link_to_web_adress_radioButton")
        self.link_to_web_adress_radioButton.setGeometry(QRect(30, 160, 221, 31))
        self.link_to_web_adress_radioButton.setFont(font2)
        self.link_to_web_adress_radioButton.setStyleSheet(u"QRadioButton {\n"
"  color: #999999;\n"
"}\n"
"\n"
"QRadioButton::indicator {\n"
"    width: 15px;\n"
"    height: 15px;\n"
"    border: 1px solid #d3d3d3;\n"
"    border-radius: 8px; \n"
"    background-color: #ffffff;\n"
"}\n"
"\n"
"QRadioButton::indicator::hover {\n"
"	background-color:#eff6ff;\n"
"}\n"
"\n"
"QRadioButton::indicator:checked {\n"
"    background-color: #9ac2ff;\n"
"    border: 1px solid #32324a;\n"
"}\n"
"\n"
"QRadioButton:checked {\n"
"    color: #3a3a56;\n"
"}\n"
"")
        self.main_lbl = QLabel(self.frame)
        self.main_lbl.setObjectName(u"main_lbl")
        self.main_lbl.setGeometry(QRect(20, 10, 211, 51))
        font5 = QFont()
        font5.setFamilies([u"Arial"])
        font5.setPointSize(18)
        self.main_lbl.setFont(font5)
        self.main_lbl.setStyleSheet(u"color: #999999; border: none;")
        self.drag_all_widgets_lbl = QLabel(self.frame)
        self.drag_all_widgets_lbl.setObjectName(u"drag_all_widgets_lbl")
        self.drag_all_widgets_lbl.setGeometry(QRect(0, 0, 761, 61))
        sizePolicy.setHeightForWidth(self.drag_all_widgets_lbl.sizePolicy().hasHeightForWidth())
        self.drag_all_widgets_lbl.setSizePolicy(sizePolicy)
        self.drag_all_widgets_lbl.setStyleSheet(u"background-color: transparent;\n"
"border: none;\n"
"opacity: 0;")
        self.google_url_link_lbl = QLabel(self.frame)
        self.google_url_link_lbl.setObjectName(u"google_url_link_lbl")
        self.google_url_link_lbl.setGeometry(QRect(430, 200, 271, 31))
        self.google_url_link_lbl.setFont(font)
        self.google_url_link_lbl.setStyleSheet(u"color: #999999; border: none;")
        self.google_url_link_lbl.setOpenExternalLinks(True)
        self.link_to_mail_adress_radioButton = QRadioButton(self.frame)
        self.link_to_mail_adress_radioButton.setObjectName(u"link_to_mail_adress_radioButton")
        self.link_to_mail_adress_radioButton.setGeometry(QRect(30, 200, 221, 31))
        self.link_to_mail_adress_radioButton.setFont(font2)
        self.link_to_mail_adress_radioButton.setStyleSheet(u"QRadioButton {\n"
"  color: #999999;\n"
"}\n"
"\n"
"QRadioButton::indicator {\n"
"    width: 15px;\n"
"    height: 15px;\n"
"    border: 1px solid #d3d3d3;\n"
"    border-radius: 8px; \n"
"    background-color: #ffffff;\n"
"}\n"
"\n"
"QRadioButton::indicator::hover {\n"
"	background-color:#eff6ff;\n"
"}\n"
"\n"
"QRadioButton::indicator:checked {\n"
"    background-color: #9ac2ff;\n"
"    color: #3a3a56;\n"
"    border: 1px solid #32324a;\n"
"}\n"
"\n"
"QRadioButton:checked {\n"
"    color: #3a3a56;\n"
"}")
        self.link_to_lbl = QLabel(self.frame)
        self.link_to_lbl.setObjectName(u"link_to_lbl")
        self.link_to_lbl.setGeometry(QRect(20, 120, 231, 31))
        self.link_to_lbl.setFont(font2)
        self.link_to_lbl.setStyleSheet(u"color: #999999;\n"
"border: none;")
        self.cancel_pushButton.raise_()
        self.what_url_is_in_link_lbl.raise_()
        self.display_text_lbl.raise_()
        self.action_confirmation_pushButton.raise_()
        self.check_link_pushButton.raise_()
        self.display_text_lineEdit.raise_()
        self.url_lineEdit.raise_()
        self.link_to_web_adress_radioButton.raise_()
        self.google_url_link_lbl.raise_()
        self.link_to_mail_adress_radioButton.raise_()
        self.link_to_lbl.raise_()
        self.main_lbl.raise_()
        self.drag_all_widgets_lbl.raise_()
        QWidget.setTabOrder(self.display_text_lineEdit, self.url_lineEdit)
        QWidget.setTabOrder(self.url_lineEdit, self.link_to_web_adress_radioButton)
        QWidget.setTabOrder(self.link_to_web_adress_radioButton, self.link_to_mail_adress_radioButton)
        QWidget.setTabOrder(self.link_to_mail_adress_radioButton, self.check_link_pushButton)
        QWidget.setTabOrder(self.check_link_pushButton, self.action_confirmation_pushButton)
        QWidget.setTabOrder(self.action_confirmation_pushButton, self.cancel_pushButton)

        self.retranslateUi(Insert_Link_window)
        self.cancel_pushButton.clicked.connect(Insert_Link_window.close)
        self.link_to_mail_adress_radioButton.clicked.connect(self.check_link_pushButton.hide)
        self.link_to_web_adress_radioButton.clicked.connect(self.check_link_pushButton.show)
        self.link_to_mail_adress_radioButton.clicked.connect(self.google_url_link_lbl.hide)
        self.link_to_web_adress_radioButton.clicked.connect(self.google_url_link_lbl.show)

        QMetaObject.connectSlotsByName(Insert_Link_window)
    # setupUi

    def retranslateUi(self, Insert_Link_window):
        Insert_Link_window.setWindowTitle("")
        self.cancel_pushButton.setText(QCoreApplication.translate("Insert_Link_window", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
        self.what_url_is_in_link_lbl.setText(QCoreApplication.translate("Insert_Link_window", u"\u041a\u0430\u043a\u043e\u0439 URL \u0434\u043e\u043b\u0436\u043d\u0430 \u0441\u043e\u0434\u0435\u0440\u0436\u0430\u0442\u044c \u044d\u0442\u0430 \u0441\u0441\u044b\u043b\u043a\u0430?", None))
        self.display_text_lbl.setText(QCoreApplication.translate("Insert_Link_window", u"\u041e\u0442\u043e\u0431\u0440\u0430\u0436\u0430\u0435\u043c\u044b\u0439 \u0442\u0435\u043a\u0441\u0442:", None))
        self.action_confirmation_pushButton.setText(QCoreApplication.translate("Insert_Link_window", u"\u041e\u041a", None))
        self.check_link_pushButton.setText(QCoreApplication.translate("Insert_Link_window", u"\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0443", None))
#if QT_CONFIG(tooltip)
        self.link_to_web_adress_radioButton.setToolTip(QCoreApplication.translate("Insert_Link_window", u"<html><head/><body><p><span style=\" font-size:10pt;\">\u0421\u043e\u0441\u043b\u0430\u0442\u044c\u0441\u044f \u043d\u0430 \u0441\u0430\u0439\u0442 \u0438\u043b\u0438 \u0444\u0430\u0439\u043b \u0432 \u0418\u043d\u0442\u0435\u0440\u043d\u0435\u0442\u0435</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(whatsthis)
        self.link_to_web_adress_radioButton.setWhatsThis(QCoreApplication.translate("Insert_Link_window", u"<html><head/><body><p><br/></p></body></html>", None))
#endif // QT_CONFIG(whatsthis)
        self.link_to_web_adress_radioButton.setText(QCoreApplication.translate("Insert_Link_window", u"\u0412\u0435\u0431-\u0430\u0434\u0440\u0435\u0441", None))
        self.main_lbl.setText(QCoreApplication.translate("Insert_Link_window", u"\u0418\u0437\u043c\u0435\u043d\u0438\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0443", None))
        self.drag_all_widgets_lbl.setText("")
        self.google_url_link_lbl.setText(QCoreApplication.translate("Insert_Link_window", u"<html><head/><body><p>(\u0412\u0430\u043c \u043c\u043e\u0436\u0435\u0442 \u043f\u0440\u0438\u0433\u043e\u0434\u0438\u0442\u044c\u0441\u044f <a href=\"https://www.google.com/\"><span style=\" text-decoration: underline; color:#000000;\">\u043f\u043e\u0438\u0441\u043a\u043e\u0432\u0430\u044f \u0441\u0438\u0441\u0442\u0435\u043c\u0430</span></a>)</p></body></html>", None))
#if QT_CONFIG(tooltip)
        self.link_to_mail_adress_radioButton.setToolTip(QCoreApplication.translate("Insert_Link_window", u"<html><head/><body><p><span style=\" font-size:10pt;\">\u0421\u0441\u044b\u043b\u043a\u0430 \u043d\u0430 \u0430\u0434\u0440\u0435\u0441 \u044d\u043b\u0435\u043a\u0442\u0440\u043e\u043d\u043d\u043e\u0439 \u043f\u043e\u0447\u0442\u044b</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.link_to_mail_adress_radioButton.setText(QCoreApplication.translate("Insert_Link_window", u"\u0410\u0434\u0440\u0435\u0441 \u044d\u043b\u0435\u043a\u0442\u0440\u043e\u043d\u043d\u043e\u0439 \u043f\u043e\u0447\u0442\u044b", None))
        self.link_to_lbl.setText(QCoreApplication.translate("Insert_Link_window", u"\u0421\u0441\u044b\u043b\u043a\u0430 \u043d\u0430:", None))
    # retranslateUi