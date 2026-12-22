# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TaskCreateWindowMznbDx.ui'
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

class Ui_Task_Create_window(object):
    def setupUi(self, Task_Create_window):
        if not Task_Create_window.objectName():
            Task_Create_window.setObjectName(u"Task_Create_window")
        Task_Create_window.resize(809, 460)
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Task_Create_window.sizePolicy().hasHeightForWidth())
        Task_Create_window.setSizePolicy(sizePolicy)
        Task_Create_window.setMinimumSize(QSize(809, 460))
        Task_Create_window.setMaximumSize(QSize(809, 460))
        Task_Create_window.setWindowOpacity(1.000000000000000)
        Task_Create_window.setStyleSheet(u"")
        self.task_name_lbl = QLabel(Task_Create_window)
        self.task_name_lbl.setObjectName(u"task_name_lbl")
        self.task_name_lbl.setGeometry(QRect(10, 10, 221, 31))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setBold(True)
        self.task_name_lbl.setFont(font)
        self.task_name_lbl.setStyleSheet(u"color: #999999;")
        self.add_attachments_pushButton = QPushButton(Task_Create_window)
        self.add_attachments_pushButton.setObjectName(u"add_attachments_pushButton")
        self.add_attachments_pushButton.setGeometry(QRect(490, 380, 191, 31))
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setBold(True)
        font1.setUnderline(False)
        font1.setStrikeOut(False)
        self.add_attachments_pushButton.setFont(font1)
        self.add_attachments_pushButton.setStyleSheet(u"QPushButton  {\n"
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
        self.create_task_pushButton = QPushButton(Task_Create_window)
        self.create_task_pushButton.setObjectName(u"create_task_pushButton")
        self.create_task_pushButton.setGeometry(QRect(10, 380, 161, 71))
        self.create_task_pushButton.setFont(font1)
        self.create_task_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 18px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 20px;\n"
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
        self.task_name_lineEdit = QLineEdit(Task_Create_window)
        self.task_name_lineEdit.setObjectName(u"task_name_lineEdit")
        self.task_name_lineEdit.setGeometry(QRect(240, 10, 561, 31))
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
        font2 = QFont()
        font2.setFamilies([u"Arial"])
        font2.setPointSize(12)
        self.task_name_lineEdit.setFont(font2)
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
        self.description_textEdit = QTextEdit(Task_Create_window)
        self.description_textEdit.setObjectName(u"description_textEdit")
        self.description_textEdit.setEnabled(True)
        self.description_textEdit.setGeometry(QRect(10, 90, 791, 281))
        self.description_textEdit.setMinimumSize(QSize(741, 231))
        self.description_textEdit.setMaximumSize(QSize(791, 281))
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
        self.description_textEdit.setPalette(palette1)
        self.description_textEdit.setFont(font)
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
        self.start_set_link_window_toolButton = QToolButton(Task_Create_window)
        self.start_set_link_window_toolButton.setObjectName(u"start_set_link_window_toolButton")
        self.start_set_link_window_toolButton.setGeometry(QRect(770, 50, 31, 31))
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
        self.font_type_comboBox = QComboBox(Task_Create_window)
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
        self.font_type_comboBox.setGeometry(QRect(10, 50, 141, 31))
        palette2 = QPalette()
        palette2.setBrush(QPalette.Active, QPalette.WindowText, brush)
        palette2.setBrush(QPalette.Active, QPalette.Button, brush1)
        palette2.setBrush(QPalette.Active, QPalette.Text, brush)
        palette2.setBrush(QPalette.Active, QPalette.ButtonText, brush)
        palette2.setBrush(QPalette.Active, QPalette.Base, brush1)
        palette2.setBrush(QPalette.Active, QPalette.Window, brush1)
        brush4 = QBrush(QColor(166, 200, 215, 255))
        brush4.setStyle(Qt.SolidPattern)
        palette2.setBrush(QPalette.Active, QPalette.Highlight, brush4)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette2.setBrush(QPalette.Active, QPalette.PlaceholderText, brush3)
#endif
        palette2.setBrush(QPalette.Inactive, QPalette.WindowText, brush)
        palette2.setBrush(QPalette.Inactive, QPalette.Button, brush1)
        palette2.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette2.setBrush(QPalette.Inactive, QPalette.ButtonText, brush)
        palette2.setBrush(QPalette.Inactive, QPalette.Base, brush1)
        palette2.setBrush(QPalette.Inactive, QPalette.Window, brush1)
        palette2.setBrush(QPalette.Inactive, QPalette.Highlight, brush4)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette2.setBrush(QPalette.Inactive, QPalette.PlaceholderText, brush3)
#endif
        palette2.setBrush(QPalette.Disabled, QPalette.WindowText, brush)
        palette2.setBrush(QPalette.Disabled, QPalette.Button, brush1)
        palette2.setBrush(QPalette.Disabled, QPalette.Text, brush)
        palette2.setBrush(QPalette.Disabled, QPalette.ButtonText, brush)
        palette2.setBrush(QPalette.Disabled, QPalette.Base, brush1)
        palette2.setBrush(QPalette.Disabled, QPalette.Window, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette2.setBrush(QPalette.Disabled, QPalette.PlaceholderText, brush3)
#endif
        self.font_type_comboBox.setPalette(palette2)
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
        self.bold_toolButton = QToolButton(Task_Create_window)
        self.bold_toolButton.setObjectName(u"bold_toolButton")
        self.bold_toolButton.setGeometry(QRect(290, 50, 31, 31))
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
        self.font_size_comboBox = QComboBox(Task_Create_window)
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.addItem("")
        self.font_size_comboBox.setObjectName(u"font_size_comboBox")
        self.font_size_comboBox.setGeometry(QRect(160, 50, 111, 31))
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
        self.italic_toolButton = QToolButton(Task_Create_window)
        self.italic_toolButton.setObjectName(u"italic_toolButton")
        self.italic_toolButton.setGeometry(QRect(330, 50, 31, 31))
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
        self.underline_toolButton = QToolButton(Task_Create_window)
        self.underline_toolButton.setObjectName(u"underline_toolButton")
        self.underline_toolButton.setGeometry(QRect(370, 50, 31, 31))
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
        self.bulleted_list_toolButton = QToolButton(Task_Create_window)
        self.bulleted_list_toolButton.setObjectName(u"bulleted_list_toolButton")
        self.bulleted_list_toolButton.setGeometry(QRect(710, 50, 31, 31))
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
        self.numbered_list_toolButton = QToolButton(Task_Create_window)
        self.numbered_list_toolButton.setObjectName(u"numbered_list_toolButton")
        self.numbered_list_toolButton.setGeometry(QRect(670, 50, 31, 31))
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
        self.edit_attachments_pushButton = QPushButton(Task_Create_window)
        self.edit_attachments_pushButton.setObjectName(u"edit_attachments_pushButton")
        self.edit_attachments_pushButton.setGeometry(QRect(180, 380, 181, 31))
        self.edit_attachments_pushButton.setFont(font1)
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
        self.background_color_toolButton = QToolButton(Task_Create_window)
        self.background_color_toolButton.setObjectName(u"background_color_toolButton")
        self.background_color_toolButton.setGeometry(QRect(470, 50, 31, 31))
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
        self.text_color_toolButton = QToolButton(Task_Create_window)
        self.text_color_toolButton.setObjectName(u"text_color_toolButton")
        self.text_color_toolButton.setGeometry(QRect(430, 50, 31, 31))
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
        self.align_left_toolButton = QToolButton(Task_Create_window)
        self.align_left_toolButton.setObjectName(u"align_left_toolButton")
        self.align_left_toolButton.setGeometry(QRect(530, 50, 31, 31))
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
        self.align_right_toolButton = QToolButton(Task_Create_window)
        self.align_right_toolButton.setObjectName(u"align_right_toolButton")
        self.align_right_toolButton.setGeometry(QRect(610, 50, 31, 31))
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
        self.align_center_toolButton = QToolButton(Task_Create_window)
        self.align_center_toolButton.setObjectName(u"align_center_toolButton")
        self.align_center_toolButton.setGeometry(QRect(570, 50, 31, 31))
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
        self.cancel_task_pushButton = QPushButton(Task_Create_window)
        self.cancel_task_pushButton.setObjectName(u"cancel_task_pushButton")
        self.cancel_task_pushButton.setGeometry(QRect(690, 380, 111, 71))
        self.cancel_task_pushButton.setFont(font1)
        self.cancel_task_pushButton.setStyleSheet(u"QPushButton  {\n"
"	background-color: #ffffff;\n"
"	color: #999999;\n"
"	text-align: center;\n"
"	font-size: 16px;\n"
"    border: 1px solid #d3d3d3;\n"
"	border-radius: 20px;\n"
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
        self.show_calendar_pushButton = QPushButton(Task_Create_window)
        self.show_calendar_pushButton.setObjectName(u"show_calendar_pushButton")
        self.show_calendar_pushButton.setGeometry(QRect(180, 420, 501, 31))
        self.show_calendar_pushButton.setFont(font1)
        self.show_calendar_pushButton.setStyleSheet(u"QPushButton  {\n"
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
        self.task_name_lbl.raise_()
        self.add_attachments_pushButton.raise_()
        self.create_task_pushButton.raise_()
        self.task_name_lineEdit.raise_()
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
        self.cancel_task_pushButton.raise_()
        self.description_textEdit.raise_()
        self.show_calendar_pushButton.raise_()
        QWidget.setTabOrder(self.task_name_lineEdit, self.font_type_comboBox)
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
        QWidget.setTabOrder(self.description_textEdit, self.create_task_pushButton)
        QWidget.setTabOrder(self.create_task_pushButton, self.edit_attachments_pushButton)
        QWidget.setTabOrder(self.edit_attachments_pushButton, self.show_calendar_pushButton)
        QWidget.setTabOrder(self.show_calendar_pushButton, self.add_attachments_pushButton)
        QWidget.setTabOrder(self.add_attachments_pushButton, self.cancel_task_pushButton)

        self.retranslateUi(Task_Create_window)
        self.cancel_task_pushButton.clicked.connect(Task_Create_window.close)

        QMetaObject.connectSlotsByName(Task_Create_window)
    # setupUi

    def retranslateUi(self, Task_Create_window):
        Task_Create_window.setWindowTitle("")
#if QT_CONFIG(tooltip)
        self.task_name_lbl.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.task_name_lbl.setText(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p><span style=\" font-size:14pt;\">\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435 \u0437\u0430\u0434\u0430\u0447\u0438:</span></p></body></html>", None))
#if QT_CONFIG(tooltip)
        self.add_attachments_pushButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p><span style=\" font-size:9pt; font-weight:400;\">\u041f\u0440\u0438\u043a\u0440\u0435\u043f\u0438\u0442\u044c \u0444\u0430\u0439\u043b\u044b</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.add_attachments_pushButton.setText(QCoreApplication.translate("Task_Create_window", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0432\u043b\u043e\u0436\u0435\u043d\u0438\u044f", None))
#if QT_CONFIG(tooltip)
        self.create_task_pushButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.create_task_pushButton.setText(QCoreApplication.translate("Task_Create_window", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0437\u0430\u0434\u0430\u0447\u0443", None))
#if QT_CONFIG(tooltip)
        self.start_set_link_window_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u0412\u0441\u0442\u0430\u0432\u0438\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0443</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.start_set_link_window_toolButton.setText("")
        self.font_type_comboBox.setItemText(0, QCoreApplication.translate("Task_Create_window", u"\u0411\u0435\u0437 \u0437\u0430\u0441\u0435\u0447\u0435\u043a", u"\u0428\u0440\u0438\u0444\u0442 \u0431\u0435\u0437 \u0434\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u044b\u0445 \u043b\u0438\u043d\u0438\u0439 \u043d\u0430 \u043a\u043e\u043d\u0446\u0430\u0445 \u0441\u0438\u043c\u0432\u043e\u043b\u043e\u0432."))
        self.font_type_comboBox.setItemText(1, QCoreApplication.translate("Task_Create_window", u"\u0421 \u0437\u0430\u0441\u0435\u0447\u043a\u0430\u043c\u0438", None))
        self.font_type_comboBox.setItemText(2, QCoreApplication.translate("Task_Create_window", u"\u041c\u043e\u043d\u043e\u0448\u0438\u0440\u0438\u043d\u043d\u044b\u0439", None))
        self.font_type_comboBox.setItemText(3, QCoreApplication.translate("Task_Create_window", u"\u0428\u0438\u0440\u043e\u043a\u0438\u0439", None))
        self.font_type_comboBox.setItemText(4, QCoreApplication.translate("Task_Create_window", u"\u0423\u0437\u043a\u0438\u0439", None))
        self.font_type_comboBox.setItemText(5, QCoreApplication.translate("Task_Create_window", u"Comic Sans MS", None))
        self.font_type_comboBox.setItemText(6, QCoreApplication.translate("Task_Create_window", u"Garamond", None))
        self.font_type_comboBox.setItemText(7, QCoreApplication.translate("Task_Create_window", u"Georgia", None))
        self.font_type_comboBox.setItemText(8, QCoreApplication.translate("Task_Create_window", u"Tahoma", None))
        self.font_type_comboBox.setItemText(9, QCoreApplication.translate("Task_Create_window", u"Trebuchet MS", None))
        self.font_type_comboBox.setItemText(10, QCoreApplication.translate("Task_Create_window", u"Verdana", None))

#if QT_CONFIG(tooltip)
        self.font_type_comboBox.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p><span style=\" font-size:9pt; font-weight:400;\">\u0428\u0440\u0438\u0444\u0442</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.bold_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u041f\u043e\u043b\u0443\u0436\u0438\u0440\u043d\u044b\u0439</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.bold_toolButton.setText("")
        self.font_size_comboBox.setItemText(0, QCoreApplication.translate("Task_Create_window", u"\u041d\u0435\u0431\u043e\u043b\u044c\u0448\u043e\u0439", None))
        self.font_size_comboBox.setItemText(1, QCoreApplication.translate("Task_Create_window", u"\u041e\u0431\u044b\u0447\u043d\u044b\u0439", None))
        self.font_size_comboBox.setItemText(2, QCoreApplication.translate("Task_Create_window", u"\u041a\u0440\u0443\u043f\u043d\u044b\u0439", None))
        self.font_size_comboBox.setItemText(3, QCoreApplication.translate("Task_Create_window", u"\u041e\u0433\u0440\u043e\u043c\u043d\u044b\u0439", None))

#if QT_CONFIG(tooltip)
        self.font_size_comboBox.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p><span style=\" font-size:9pt; font-weight:400;\">\u0420\u0430\u0437\u043c\u0435\u0440</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.italic_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u041a\u0443\u0440\u0441\u0438\u0432</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.italic_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.underline_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u041f\u043e\u0434\u0447\u0435\u0440\u043a\u043d\u0443\u0442\u044b\u0439</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.underline_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.bulleted_list_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u041c\u0430\u0440\u043a\u0438\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.bulleted_list_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.numbered_list_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u041d\u0443\u043c\u0435\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.numbered_list_toolButton.setText("")
        self.edit_attachments_pushButton.setText(QCoreApplication.translate("Task_Create_window", u"\u041f\u043e\u0441\u043c\u043e\u0442\u0440\u0435\u0442\u044c \u0432\u043b\u043e\u0436\u0435\u043d\u0438\u044f", None))
#if QT_CONFIG(tooltip)
        self.background_color_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u0426\u0432\u0435\u0442 \u0444\u043e\u043d\u0430</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.background_color_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.text_color_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u0426\u0432\u0435\u0442 \u0442\u0435\u043a\u0441\u0442\u0430</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.text_color_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.align_left_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u043e \u043b\u0435\u0432\u043e\u043c\u0443 \u043a\u0440\u0430\u044e</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.align_left_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.align_right_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u043e \u043f\u0440\u0430\u0432\u043e\u043c\u0443 \u043a\u0440\u0430\u044e</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.align_right_toolButton.setText("")
#if QT_CONFIG(tooltip)
        self.align_center_toolButton.setToolTip(QCoreApplication.translate("Task_Create_window", u"<html><head/><body><p>\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u043e \u0446\u0435\u043d\u0442\u0440\u0443</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.align_center_toolButton.setText("")
        self.cancel_task_pushButton.setText(QCoreApplication.translate("Task_Create_window", u"\u041e\u0422\u041c\u0415\u041d\u0418\u0422\u042c", None))
        self.show_calendar_pushButton.setText(QCoreApplication.translate("Task_Create_window", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u0441\u0440\u043e\u043a\u0438 \u0432\u044b\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u044f \u0437\u0430\u0434\u0430\u0447\u0438", None))
    # retranslateUi