# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TestEmailItemWidgetALPHAX3XwZyXp.ui'
##
## Created by: Qt User Interface Compiler version 6.7.1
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_Email_Item_widget(object):
    def setupUi(self, Email_Item_widget):
        if not Email_Item_widget.objectName():
            Email_Item_widget.setObjectName(u"Email_Item_widget")
        Email_Item_widget.resize(670, 50)
        Email_Item_widget.setMinimumSize(QSize(0, 50))
        Email_Item_widget.setMaximumSize(QSize(16777215, 50))
        Email_Item_widget.setStyleSheet(u"")
        self.verticalLayout_2 = QVBoxLayout(Email_Item_widget)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.Item_Main_frame = QFrame(Email_Item_widget)
        self.Item_Main_frame.setObjectName(u"Item_Main_frame")
        self.Item_Main_frame.setMinimumSize(QSize(670, 50))
        self.Item_Main_frame.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_4 = QHBoxLayout(self.Item_Main_frame)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.Item_Labels_frame = QFrame(self.Item_Main_frame)
        self.Item_Labels_frame.setObjectName(u"Item_Labels_frame")
        self.Item_Labels_frame.setMinimumSize(QSize(515, 50))
        self.Item_Labels_frame.setMaximumSize(QSize(16777215, 50))
        self.Item_Labels_frame.setFrameShape(QFrame.NoFrame)
        self.Item_Labels_frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.Item_Labels_frame)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.Top_Item_frame = QFrame(self.Item_Labels_frame)
        self.Top_Item_frame.setObjectName(u"Top_Item_frame")
        self.Top_Item_frame.setMinimumSize(QSize(0, 25))
        self.Top_Item_frame.setFrameShape(QFrame.NoFrame)
        self.Top_Item_frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.Top_Item_frame)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(5, 0, 5, 0)
        self.Item_From_Subject_frame = QFrame(self.Top_Item_frame)
        self.Item_From_Subject_frame.setObjectName(u"Item_From_Subject_frame")
        self.Item_From_Subject_frame.setMinimumSize(QSize(0, 25))
        self.Item_From_Subject_frame.setMaximumSize(QSize(16777215, 25))
        self.Item_From_Subject_frame.setFrameShape(QFrame.NoFrame)
        self.Item_From_Subject_frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.Item_From_Subject_frame)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(5, 0, 0, 0)
        self.item_from_lbl = QLabel(self.Item_From_Subject_frame)
        self.item_from_lbl.setObjectName(u"item_from_lbl")
        self.item_from_lbl.setMinimumSize(QSize(225, 0))
        palette = QPalette()
        brush = QBrush(QColor(255, 255, 255, 255))
        brush.setStyle(Qt.SolidPattern)
        palette.setBrush(QPalette.Active, QPalette.Text, brush)
        palette.setBrush(QPalette.Inactive, QPalette.Text, brush)
        brush1 = QBrush(QColor(120, 120, 120, 255))
        brush1.setStyle(Qt.SolidPattern)
        palette.setBrush(QPalette.Disabled, QPalette.Text, brush1)
        self.item_from_lbl.setPalette(palette)
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(10)
        font.setBold(True)
        self.item_from_lbl.setFont(font)
        self.item_from_lbl.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.item_from_lbl)

        self.horizontalSpacer_2 = QSpacerItem(50, 15, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_2)

        self.item_subject_lbl = QLabel(self.Item_From_Subject_frame)
        self.item_subject_lbl.setObjectName(u"item_subject_lbl")
        self.item_subject_lbl.setMinimumSize(QSize(225, 0))
        palette1 = QPalette()
        palette1.setBrush(QPalette.Active, QPalette.Text, brush)
        palette1.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette1.setBrush(QPalette.Disabled, QPalette.Text, brush1)
        self.item_subject_lbl.setPalette(palette1)
        self.item_subject_lbl.setFont(font)

        self.horizontalLayout_5.addWidget(self.item_subject_lbl)


        self.horizontalLayout.addWidget(self.Item_From_Subject_frame)

        self.horizontalSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.item_internalDate_lbl = QLabel(self.Top_Item_frame)
        self.item_internalDate_lbl.setObjectName(u"item_internalDate_lbl")
        self.item_internalDate_lbl.setMinimumSize(QSize(100, 0))
        self.item_internalDate_lbl.setMaximumSize(QSize(100, 16777215))
        palette2 = QPalette()
        palette2.setBrush(QPalette.Active, QPalette.Text, brush)
        palette2.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette2.setBrush(QPalette.Disabled, QPalette.Text, brush1)
        self.item_internalDate_lbl.setPalette(palette2)
        self.item_internalDate_lbl.setFont(font)
        self.item_internalDate_lbl.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)
        self.item_internalDate_lbl.setMargin(0)

        self.horizontalLayout.addWidget(self.item_internalDate_lbl)


        self.verticalLayout.addWidget(self.Top_Item_frame)

        self.Bottom_Item_frame = QFrame(self.Item_Labels_frame)
        self.Bottom_Item_frame.setObjectName(u"Bottom_Item_frame")
        self.Bottom_Item_frame.setMinimumSize(QSize(0, 25))
        palette3 = QPalette()
        palette3.setBrush(QPalette.Active, QPalette.Text, brush)
        palette3.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette3.setBrush(QPalette.Disabled, QPalette.Text, brush1)
        self.Bottom_Item_frame.setPalette(palette3)
        self.Bottom_Item_frame.setFrameShape(QFrame.NoFrame)
        self.Bottom_Item_frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.Bottom_Item_frame)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(5, 0, 5, 0)
        self.item_snippet_lbl = QLabel(self.Bottom_Item_frame)
        self.item_snippet_lbl.setObjectName(u"item_snippet_lbl")
        palette4 = QPalette()
        palette4.setBrush(QPalette.Active, QPalette.Text, brush)
        palette4.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette4.setBrush(QPalette.Disabled, QPalette.Text, brush1)
        self.item_snippet_lbl.setPalette(palette4)
        self.item_snippet_lbl.setFont(font)

        self.horizontalLayout_2.addWidget(self.item_snippet_lbl)


        self.verticalLayout.addWidget(self.Bottom_Item_frame)


        self.horizontalLayout_4.addWidget(self.Item_Labels_frame)

        self.Manipulation_Buttons_frame = QFrame(self.Item_Main_frame)
        self.Manipulation_Buttons_frame.setObjectName(u"Manipulation_Buttons_frame")
        self.Manipulation_Buttons_frame.setMinimumSize(QSize(0, 50))
        self.Manipulation_Buttons_frame.setMaximumSize(QSize(0, 50))
        self.Manipulation_Buttons_frame.setFrameShape(QFrame.NoFrame)
        self.Manipulation_Buttons_frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.Manipulation_Buttons_frame)
        self.horizontalLayout_3.setSpacing(5)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(5, 0, 5, 0)
        self.pushButton = QPushButton(self.Manipulation_Buttons_frame)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy)
        self.pushButton.setMinimumSize(QSize(30, 30))
        self.pushButton.setMaximumSize(QSize(30, 30))
        self.pushButton.setIconSize(QSize(24, 24))

        self.horizontalLayout_3.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.Manipulation_Buttons_frame)
        self.pushButton_2.setObjectName(u"pushButton_2")
        sizePolicy.setHeightForWidth(self.pushButton_2.sizePolicy().hasHeightForWidth())
        self.pushButton_2.setSizePolicy(sizePolicy)
        self.pushButton_2.setMinimumSize(QSize(30, 30))
        self.pushButton_2.setMaximumSize(QSize(30, 30))
        self.pushButton_2.setIconSize(QSize(24, 24))

        self.horizontalLayout_3.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.Manipulation_Buttons_frame)
        self.pushButton_3.setObjectName(u"pushButton_3")
        sizePolicy.setHeightForWidth(self.pushButton_3.sizePolicy().hasHeightForWidth())
        self.pushButton_3.setSizePolicy(sizePolicy)
        self.pushButton_3.setMinimumSize(QSize(30, 30))
        self.pushButton_3.setMaximumSize(QSize(30, 30))
        self.pushButton_3.setIconSize(QSize(24, 24))

        self.horizontalLayout_3.addWidget(self.pushButton_3)

        self.pushButton_4 = QPushButton(self.Manipulation_Buttons_frame)
        self.pushButton_4.setObjectName(u"pushButton_4")
        sizePolicy.setHeightForWidth(self.pushButton_4.sizePolicy().hasHeightForWidth())
        self.pushButton_4.setSizePolicy(sizePolicy)
        self.pushButton_4.setMinimumSize(QSize(30, 30))
        self.pushButton_4.setMaximumSize(QSize(30, 30))
        self.pushButton_4.setIconSize(QSize(24, 24))

        self.horizontalLayout_3.addWidget(self.pushButton_4)


        self.horizontalLayout_4.addWidget(self.Manipulation_Buttons_frame)


        self.verticalLayout_2.addWidget(self.Item_Main_frame)


        self.retranslateUi(Email_Item_widget)

        QMetaObject.connectSlotsByName(Email_Item_widget)
    # setupUi

    def retranslateUi(self, Email_Item_widget):
        Email_Item_widget.setWindowTitle("")
        self.item_from_lbl.setText("")
        self.item_subject_lbl.setText("")
        self.item_internalDate_lbl.setText("")
        self.item_snippet_lbl.setText("")
        self.pushButton.setText("")
        self.pushButton_2.setText("")
        self.pushButton_3.setText("")
        self.pushButton_4.setText("")
    # retranslateUi

