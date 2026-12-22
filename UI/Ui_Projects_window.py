# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ProjectsWindowRkkQSU.ui'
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
from PySide6.QtWidgets import (QApplication, QListWidget, QListWidgetItem, QPushButton,
    QSizePolicy, QWidget)

class Ui_Projects_window(object):
    def setupUi(self, Projects_window):
        if not Projects_window.objectName():
            Projects_window.setObjectName(u"Projects_window")
        Projects_window.resize(991, 501)
        Projects_window.setMinimumSize(QSize(991, 501))
        Projects_window.setMaximumSize(QSize(991, 501))
        self.projects_listWidget = QListWidget(Projects_window)
        self.projects_listWidget.setObjectName(u"projects_listWidget")
        self.projects_listWidget.setGeometry(QRect(10, 10, 971, 427))
        self.projects_listWidget.setMinimumSize(QSize(971, 427))
        self.projects_listWidget.setMaximumSize(QSize(971, 427))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(14)
        font.setBold(False)
        font.setStrikeOut(False)
        font.setStyleStrategy(QFont.PreferDefault)
        self.projects_listWidget.setFont(font)
        self.projects_listWidget.setStyleSheet(u"QListWidget {\n"
"    color: #999999; \n"
"    border-radius: 15px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"    padding: 10px;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"    border-radius: 15px;\n"
"    padding: 10px;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #f0e6ff;\n"
"    color: #999999;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #d8bfff;\n"
"    border: 1px solid #f3f3f3;\n"
"    color: #ffffff;\n"
"    border-radius: 15px;\n"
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
"    margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:ve"
                        "rtical {\n"
"    height: 0;\n"
"}\n"
"\n"
"QScrollBar:horizontal {\n"
"    height: 10px;\n"
"    border: 1px solid #ffffff;\n"
"    background: #ffffff;\n"
"}\n"
"\n"
"QScrollBar:horizontal:hover {\n"
"    background: #e0e0e0;\n"
"    border: 1px solid #c0c0c0;\n"
"    height: 10px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background: #c0c0c0;\n"
"    min-width: 60px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    width: 0;\n"
"}\n"
"")
        self.create_project_pushButton = QPushButton(Projects_window)
        self.create_project_pushButton.setObjectName(u"create_project_pushButton")
        self.create_project_pushButton.setGeometry(QRect(10, 450, 201, 41))
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setBold(True)
        self.create_project_pushButton.setFont(font1)
        self.create_project_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 20px;\n"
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
        self.delete_project_pushButton = QPushButton(Projects_window)
        self.delete_project_pushButton.setObjectName(u"delete_project_pushButton")
        self.delete_project_pushButton.setGeometry(QRect(780, 450, 201, 41))
        self.delete_project_pushButton.setFont(font1)
        self.delete_project_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 20px;\n"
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

        self.retranslateUi(Projects_window)

        QMetaObject.connectSlotsByName(Projects_window)
    # setupUi

    def retranslateUi(self, Projects_window):
        Projects_window.setWindowTitle("")
        self.create_project_pushButton.setText(QCoreApplication.translate("Projects_window", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043f\u0440\u043e\u0435\u043a\u0442", None))
        self.delete_project_pushButton.setText(QCoreApplication.translate("Projects_window", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u043f\u0440\u043e\u0435\u043a\u0442", None))
    # retranslateUi