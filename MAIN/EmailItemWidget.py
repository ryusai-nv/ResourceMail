from PySide6.QtWidgets import QWidget

from UI.Ui_Email_Item_widget import Ui_Email_Item_widget
from MODULES.Settings import Email_Item_Widget_settings

class Email_Item_widget(QWidget, Ui_Email_Item_widget, Email_Item_Widget_settings):
    def __init__(self, item, data, category, current_theme):
        super().__init__()
        self.setupUi(self)
        self.setupEmailItemWidgetSettings(item, data, category, current_theme)
        self.setupEmailItemWidgetIcons()
        self.setupEmailItemWidgetTheme()
    
    def custom_enterEvent(self, event):
        self.button_animation.setStartValue(self.Manipulation_Buttons_frame.width())
        self.button_animation.setEndValue(145)
        self.button_animation.start()
        super().enterEvent(event)
        
    def custom_leaveEvent(self, event):
        self.button_animation.setStartValue(self.Manipulation_Buttons_frame.width())
        self.button_animation.setEndValue(0)
        self.button_animation.start()
        super().leaveEvent(event)