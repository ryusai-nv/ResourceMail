# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'designerbvLQhC.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QListWidget, QListWidgetItem,
    QSizePolicy, QWidget)

class Ui_Email_Message_Threads_window(object):
    def setupUi(self, Email_Message_Threads_window):
        if not Email_Message_Threads_window.objectName():
            Email_Message_Threads_window.setObjectName(u"Email_Message_Threads_window")
        Email_Message_Threads_window.resize(1181, 691)
        self.email_widgets_listWidget = QListWidget(Email_Message_Threads_window)
        self.email_widgets_listWidget.setObjectName(u"email_widgets_listWidget")
        self.email_widgets_listWidget.setGeometry(QRect(10, 10, 1161, 671))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(10)
        font.setBold(True)
        self.email_widgets_listWidget.setFont(font)
        self.email_widgets_listWidget.setMouseTracking(False)
        self.email_widgets_listWidget.setStyleSheet(u"QListWidget {\n"
"	color:#999999; \n"
"	border-radius: 15px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #d3d3d3;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    background-color: #ffffff;\n"
"	border: 1px solid #d3d3d3;\n"
"	border-radius: 15px;\n"
"    padding: 10px;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color:#eff6ff;\n"
"    color:#999999;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #e1edff;\n"
"	border: 1px solid #f3f3f3;\n"
"    color: #ffffff;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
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
"    heigh"
                        "t: 0;\n"
"}")
        self.email_widgets_listWidget.setSelectionMode(QAbstractItemView.MultiSelection)

        self.retranslateUi(Email_Message_Threads_window)

        QMetaObject.connectSlotsByName(Email_Message_Threads_window)
    # setupUi

    def retranslateUi(self, Email_Message_Threads_window):
        Email_Message_Threads_window.setWindowTitle("")
    # retranslateUi