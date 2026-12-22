# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TasksWindowlPWjYN.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QListWidget, QListWidgetItem,
    QPushButton, QSizePolicy, QWidget)

class Ui_Tasks_window(object):
    def setupUi(self, Tasks_window):
        if not Tasks_window.objectName():
            Tasks_window.setObjectName(u"Tasks_window")
        Tasks_window.resize(988, 494)
        Tasks_window.setMinimumSize(QSize(988, 494))
        Tasks_window.setMaximumSize(QSize(988, 494))
        self.task_listWidget = QListWidget(Tasks_window)
        QListWidgetItem(self.task_listWidget)
        self.task_listWidget.setObjectName(u"task_listWidget")
        self.task_listWidget.setGeometry(QRect(10, 60, 971, 427))
        self.task_listWidget.setMinimumSize(QSize(971, 427))
        self.task_listWidget.setMaximumSize(QSize(971, 427))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(14)
        font.setBold(False)
        font.setStrikeOut(False)
        font.setStyleStrategy(QFont.PreferDefault)
        self.task_listWidget.setFont(font)
        self.task_listWidget.setStyleSheet(u"QListWidget {\n"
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
        self.create_task_pushButton = QPushButton(Tasks_window)
        self.create_task_pushButton.setObjectName(u"create_task_pushButton")
        self.create_task_pushButton.setGeometry(QRect(780, 10, 201, 41))
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setBold(True)
        self.create_task_pushButton.setFont(font1)
        self.create_task_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 16px;\n"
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
        self.project_lbl = QLabel(Tasks_window)
        self.project_lbl.setObjectName(u"project_lbl")
        self.project_lbl.setGeometry(QRect(20, 10, 621, 41))
        font2 = QFont()
        font2.setFamilies([u"Arial"])
        font2.setPointSize(14)
        font2.setBold(True)
        self.project_lbl.setFont(font2)
        self.project_lbl.setStyleSheet(u"color: #999999;")

        self.retranslateUi(Tasks_window)

        QMetaObject.connectSlotsByName(Tasks_window)
    # setupUi

    def retranslateUi(self, Tasks_window):
        Tasks_window.setWindowTitle("")

        __sortingEnabled = self.task_listWidget.isSortingEnabled()
        self.task_listWidget.setSortingEnabled(False)
        ___qlistwidgetitem = self.task_listWidget.item(0)
        ___qlistwidgetitem.setText(QCoreApplication.translate("Tasks_window", u"\u041d\u043e\u0432\u044b\u0439 \u044d\u043b\u0435\u043c\u0435\u043d\u0442", None));
        self.task_listWidget.setSortingEnabled(__sortingEnabled)

        self.create_task_pushButton.setText(QCoreApplication.translate("Tasks_window", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0437\u0430\u0434\u0430\u0447\u0443", None))
#if QT_CONFIG(tooltip)
        self.project_lbl.setToolTip(QCoreApplication.translate("Tasks_window", u"<html><head/><body><p>\u0423\u043a\u0430\u0436\u0438\u0442\u0435 \u043f\u043e\u0447\u0442\u0443 \u043f\u043e\u043b\u0443\u0447\u0430\u0442\u0435\u043b\u044f</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.project_lbl.setText(QCoreApplication.translate("Tasks_window", u"<html><head/><body><p>\u041f\u0440\u043e\u0435\u043a\u0442: \u0443\u043d\u0438\u0432\u0435\u0440\u0441\u0430\u043b\u044c\u043d\u043e\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435</p></body></html>", None))
    # retranslateUi