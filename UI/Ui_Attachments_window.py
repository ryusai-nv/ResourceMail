# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AttachmentsWindowtUiefq.ui'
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
from PySide6.QtWidgets import (QApplication, QListWidget, QListWidgetItem, QSizePolicy,
    QWidget)

class Ui_Attachments_window(object):
    def setupUi(self, Attachments_window):
        if not Attachments_window.objectName():
            Attachments_window.setObjectName(u"Attachments_window")
        Attachments_window.resize(791, 371)
        Attachments_window.setMinimumSize(QSize(791, 371))
        Attachments_window.setMaximumSize(QSize(791, 371))
        self.attachments_widgets_listWidget = QListWidget(Attachments_window)
        self.attachments_widgets_listWidget.setObjectName(u"attachments_widgets_listWidget")
        self.attachments_widgets_listWidget.setGeometry(QRect(10, 10, 771, 350))
        self.attachments_widgets_listWidget.setMinimumSize(QSize(771, 350))
        self.attachments_widgets_listWidget.setMaximumSize(QSize(771, 350))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        font.setBold(False)
        self.attachments_widgets_listWidget.setFont(font)
        self.attachments_widgets_listWidget.setStyleSheet(u"QListWidget {\n"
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

        self.retranslateUi(Attachments_window)

        QMetaObject.connectSlotsByName(Attachments_window)
    # setupUi

    def retranslateUi(self, Attachments_window):
        Attachments_window.setWindowTitle("")
    # retranslateUi