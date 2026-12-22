class Styles():
    def setupTheme(self):
        if self.current_theme == 'white':

            self.Style_sheet.setStyleSheet('''          
                QToolTip { color: #ffffff; background-color: rgba(33, 37, 43, 180); border: 1px solid rgb(44, 49, 58); background-image: none; background-position: left center; background-repeat: no-repeat; border: none; border-left: 2px solid rgb(255, 121, 198); text-align: left; padding-left: 8px; margin: 0px; }
                QScrollBar:vertical                                                                    { border-radius: 4px; background: transparent;   width: 8px;    border: none;  margin: 21px 0 21px 0;       }
                QScrollBar::handle:vertical                                                            { border-radius: 4px; background: rgba(0, 0, 0, 1);                           min-height: 25px;             }
                QScrollBar::add-line:vertical                                                          {                     background: none;                                                                     }
                QScrollBar::sub-line:vertical                                                          {                     background: none;                                                                     }
                QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical                         {                     background: none;                                                                     }
                QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical                           {                     background: none;                                                                     }''')
            self.Bottom_content.setStyleSheet('''          
                QFrame#Bottom_content QPushButton                                                      { border-radius: 5px;                                           color: black;                               }                                  
                QFrame#Bottom_content QToolButton                                                      { border-radius: 5px;                                           color: black;                               }                                  
                QFrame#Bottom_content QPushButton:hover                                                {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }
                QFrame#Bottom_content QToolButton:hover                                                {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }
                QFrame#Bottom_content QPushButton:pressed                                              {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7);      }
                QFrame#Bottom_content QToolButton:pressed                                              {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7);      }''') 
            self.creditsLabel.setStyleSheet('''QLabel#creditsLabel                                     {                                                               color: rgb(0, 0, 0);                        }''')
            self.version.setStyleSheet('''     QLabel#version                                          {                                                               color: rgb(0, 0, 0);                        }''')
            self.Left_Buttons_Text_frame.setStyleSheet('''          
                QFrame#Left_Buttons_Text_frame               QLabel                                    { border-radius: 5px;                                           color: black;                               }
                QFrame#Left_Buttons_Text_frame               QLabel:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }''')
            self.Inbox_Left_Buttons_Text_frame.setStyleSheet('''          
                QFrame#Inbox_Left_Buttons_Text_frame         QLabel                                    { border-radius: 5px;                                           color: black;                               }
                QFrame#Inbox_Left_Buttons_Text_frame         QLabel:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }''')

            self.Bottom_Content_frame.setStyleSheet('''          
                QFrame#Bottom_Content_frame       QListWidget                                          { border-radius: 5px; background-color: rgba(0, 0, 0, 0); border: 1px solid rgba(0, 0, 0, 1);               }
                QFrame#Bottom_Content_frame       QListWidget::item                                    { border-radius: 5px;                                                                                       }
                QFrame#Bottom_Content_frame       QListWidget::item:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5   );   }
                QFrame#Bottom_Content_frame       QListWidget::item:selected                           {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7   );   }''')
            self.Inbox_Bottom_Content_frame.setStyleSheet('''          
                QFrame#Inbox_Bottom_Content_frame QListWidget                                          { border-radius: 5px; background-color: rgba(0, 0, 0, 0); border: 1px solid rgba(0, 0, 0, 1);               }
                QFrame#Inbox_Bottom_Content_frame QListWidget::item                                    { border-radius: 5px;                                                                                       }
                QFrame#Inbox_Bottom_Content_frame QListWidget::item:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5   );   }
                QFrame#Inbox_Bottom_Content_frame QListWidget::item:selected                           {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7   );   }''')
            self.Universal_Manager_Current_Tasks_frame.setStyleSheet('''          
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget                               { border-radius: 5px; background-color: rgba(0, 0, 0, 0); border: 1px solid rgba(0, 0, 0, 1);               }
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget::item                         { border-radius: 5px;                                                                                       }
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget::item:hover                   {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0,0,30, 0.5     );   }
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget::item:selected                {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7   );   }''')

            self.current_theme = 'black'
            self.setupEmailMainWindowIcons()
            
        else:
            self.Style_sheet.setStyleSheet('''          
                QToolTip { color: #ffffff; background-color: rgba(33, 37, 43, 180); border: 1px solid rgb(44, 49, 58); background-image: none; background-position: left center; background-repeat: no-repeat; border: none; border-left: 2px solid rgb(255, 121, 198); text-align: left; padding-left: 8px; margin: 0px; }
                QScrollBar:vertical                                                                    { border-radius: 4px; background: transparent;   width: 8px;    border: none;  margin: 21px 0 21px 0;       }
                QScrollBar::handle:vertical                                                            { border-radius: 4px; background: rgba(255, 255, 255, 1);                           min-height: 25px;       }
                QScrollBar::add-line:vertical                                                          {                     background: none;                                                                     }
                QScrollBar::sub-line:vertical                                                          {                     background: none;                                                                     }
                QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical                         {                     background: none;                                                                     }
                QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical                           {                     background: none;                                                                     }''')
            self.Bottom_content.setStyleSheet('''          
                QFrame#Bottom_content QPushButton                                                      { border-radius: 5px;                                           color: white;                               }                                  
                QFrame#Bottom_content QToolButton                                                      { border-radius: 5px;                                           color: white;                               }                                  
                QFrame#Bottom_content QPushButton:hover                                                {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }
                QFrame#Bottom_content QToolButton:hover                                                {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }
                QFrame#Bottom_content QPushButton:pressed                                              {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7);      }
                QFrame#Bottom_content QToolButton:pressed                                              {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7);      }''') 
            self.creditsLabel.setStyleSheet('''QLabel#creditsLabel                                     {                                                               color: rgb(255, 255, 255);                  }''')
            self.version.setStyleSheet('''     QLabel#version                                          {                                                               color: rgb(255, 255, 255);                  }''')
            self.Left_Buttons_Text_frame.setStyleSheet('''          
                QFrame#Left_Buttons_Text_frame               QLabel                                    { border-radius: 5px;                                           color: white;                               }
                QFrame#Left_Buttons_Text_frame               QLabel:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }''')
            self.Inbox_Left_Buttons_Text_frame.setStyleSheet('''          
                QFrame#Inbox_Left_Buttons_Text_frame         QLabel                                    { border-radius: 5px;                                           color: white;                               }
                QFrame#Inbox_Left_Buttons_Text_frame         QLabel:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5);      }''')
            
            self.Bottom_Content_frame.setStyleSheet('''          
                QFrame#Bottom_Content_frame       QListWidget                                          { border-radius: 5px; background-color: rgba(255, 255, 255, 0); border: 1px solid rgba(255, 255, 255, 1);   }
                QFrame#Bottom_Content_frame       QListWidget::item                                    { border-radius: 5px;                                                                                       }
                QFrame#Bottom_Content_frame       QListWidget::item:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5   );   }
                QFrame#Bottom_Content_frame       QListWidget::item:selected                           {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7   );   }''')
            self.Inbox_Bottom_Content_frame.setStyleSheet('''          
                QFrame#Inbox_Bottom_Content_frame QListWidget                                          { border-radius: 5px; background-color: rgba(255, 255, 255, 0); border: 1px solid rgba(255, 255, 255, 1);   }
                QFrame#Inbox_Bottom_Content_frame QListWidget::item                                    { border-radius: 5px;                                                                                       }
                QFrame#Inbox_Bottom_Content_frame QListWidget::item:hover                              {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0, 0, 30, 0.5   );   }
                QFrame#Inbox_Bottom_Content_frame QListWidget::item:selected                           {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7   );   }''')
            self.Universal_Manager_Current_Tasks_frame.setStyleSheet('''          
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget                               { border-radius: 5px; background-color: rgba(255, 255, 255, 0); border: 1px solid rgba(255, 255, 255, 1);   }
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget::item                         { border-radius: 5px;                                                                                       }
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget::item:hover                   {                     background-color: rgba(0, 0, 30, 0.5   ); border: 1px solid rgba(0,0,30, 0.5     );   }
                QFrame#Universal_Manager_Current_Tasks_frame QListWidget::item:selected                {                     background-color: rgba(0, 0, 30, 0.7   ); border: 1px solid rgba(0, 0, 30, 0.7   );   }''')

            self.current_theme = 'white'
            self.setupEmailMainWindowIcons()

    def setupBlackStyles(self):
        pass
    def setupBlueStyles(self):
        main_style = '''rgb(90,105,150)'''; top_style = '''rgb(100,120,170)'''; left_menu_style = '''rgb(100,120,170)'''; hover_style = '''rgb(110,130,190)'''; bright_color = '''rgb(132,155,222)'''; # 100%, 125%, 150%, 175%, 200%
        push_button_styles = f'''QPushButton{{border: none;}}QPushButton:hover{{background-color:{hover_style}}}QPushButton:pressed{{background-color:{bright_color}}}'''
        self.Left_menu.setStyleSheet                        (f'''QFrame                                      {{ background-color: {left_menu_style} }} QFrame#Left_menu  {push_button_styles}''')
        self.Window_Manipulation_Buttons_frame.setStyleSheet(f'''QFrame#Window_Manipulation_Buttons_frame                                                                {push_button_styles}''')
        self.Bottom_Credits_frame.setStyleSheet             (f'''QFrame#Bottom_Credits_frame                 {{ background-color: {bright_color}                                           }}''')
        self.Top_content.setStyleSheet                      (f'''QFrame#Top_content                          {{ background-color: {top_style}                                              }}''')
        self.Logo_frame.setStyleSheet                       (f'''QFrame#Logo_frame                           {{ background-color: {top_style}                                              }}''')
        self.Main_frame.setStyleSheet                       (f'''QFrame#Main_frame                           {{ background-color: {main_style};        border:     2px solid {bright_color}}}''')
        self.Menu_frame.setStyleSheet                       (f'''QFrame#Menu_frame                           {{                                        border-top: 2px solid {bright_color}}}''')
        self.Inbox_frame.setStyleSheet                      (f'''QFrame#Inbox_frame                          {{                                        border-top: 2px solid {bright_color}}}''')
        self.Email_Main_frame.setStyleSheet                 (f'''QFrame#Email_Main_frame                     {{                                        border-top: 2px solid {bright_color}}}''')
        self.Universal_Manager_frame.setStyleSheet          (f'''QFrame#Universal_Manager_frame              {{                                        border-top: 2px solid {bright_color}}}''')

    def setupDefaultStyles(self):
        pass
    def setupGreenStyles(self):
        main_style = '''rgb(64,138,101)'''; top_style = '''rgb(72,156,114)'''; left_menu_style = '''rgb(83,180,132)'''; hover_style = '''rgb(92,200,146)'''; bright_color = '''rgb(103,222,163)'''; # 100%, 125%, 150%, 175%, 200%
        push_button_styles = f'''QPushButton{{border: none;}}QPushButton:hover{{background-color:{hover_style}}}QPushButton:pressed{{background-color:{bright_color}}}'''
        self.Left_menu.setStyleSheet                        (f'''QFrame                                      {{ background-color: {left_menu_style} }} QFrame#Left_menu  {push_button_styles}''')
        self.Window_Manipulation_Buttons_frame.setStyleSheet(f'''QFrame#Window_Manipulation_Buttons_frame                                                                {push_button_styles}''')
        self.Bottom_Credits_frame.setStyleSheet             (f'''QFrame#Bottom_Credits_frame                 {{ background-color: {bright_color}                                           }}''')
        self.Top_content.setStyleSheet                      (f'''QFrame#Top_content                          {{ background-color: {top_style}                                              }}''')
        self.Logo_frame.setStyleSheet                       (f'''QFrame#Logo_frame                           {{ background-color: {top_style}                                              }}''')
        self.Main_frame.setStyleSheet                       (f'''QFrame#Main_frame                           {{ background-color: {main_style};        border:     2px solid {bright_color}}}''')
        self.Menu_frame.setStyleSheet                       (f'''QFrame#Menu_frame                           {{                                        border-top: 2px solid {bright_color}}}''')
        self.Inbox_frame.setStyleSheet                      (f'''QFrame#Inbox_frame                          {{                                        border-top: 2px solid {bright_color}}}''')
        self.Email_Main_frame.setStyleSheet                 (f'''QFrame#Email_Main_frame                     {{                                        border-top: 2px solid {bright_color}}}''')
        self.Universal_Manager_frame.setStyleSheet          (f'''QFrame#Universal_Manager_frame              {{                                        border-top: 2px solid {bright_color}}}''')
    def setupGreyStyles(self):
        main_style = '''rgb(103,121,139)'''; top_style = '''rgb(118,138,159)'''; left_menu_style = '''rgb(134,158,181)'''; hover_style = '''rgb(151,177,203)'''; bright_color = '''rgb(163,192,220)'''; # 100%, 125%, 150%, 175%, 200%
        push_button_styles = f'''QPushButton{{border: none;}}QPushButton:hover{{background-color:{hover_style}}}QPushButton:pressed{{background-color:{bright_color}}}'''
        self.Left_menu.setStyleSheet                        (f'''QFrame                                      {{ background-color: {left_menu_style} }} QFrame#Left_menu  {push_button_styles}''')
        self.Window_Manipulation_Buttons_frame.setStyleSheet(f'''QFrame#Window_Manipulation_Buttons_frame                                                                {push_button_styles}''')
        self.Bottom_Credits_frame.setStyleSheet             (f'''QFrame#Bottom_Credits_frame                 {{ background-color: {bright_color}                                           }}''')
        self.Top_content.setStyleSheet                      (f'''QFrame#Top_content                          {{ background-color: {top_style}                                              }}''')
        self.Logo_frame.setStyleSheet                       (f'''QFrame#Logo_frame                           {{ background-color: {top_style}                                              }}''')
        self.Main_frame.setStyleSheet                       (f'''QFrame#Main_frame                           {{ background-color: {main_style};        border:     2px solid {bright_color}}}''')
        self.Menu_frame.setStyleSheet                       (f'''QFrame#Menu_frame                           {{                                        border-top: 2px solid {bright_color}}}''')
        self.Inbox_frame.setStyleSheet                      (f'''QFrame#Inbox_frame                          {{                                        border-top: 2px solid {bright_color}}}''')
        self.Email_Main_frame.setStyleSheet                 (f'''QFrame#Email_Main_frame                     {{                                        border-top: 2px solid {bright_color}}}''')
        self.Universal_Manager_frame.setStyleSheet          (f'''QFrame#Universal_Manager_frame              {{                                        border-top: 2px solid {bright_color}}}''')
    def setupOrangeStyles(self):
        #main_style = '''rgb(190,85,69)'''; top_style = '''rgb(203,91,74)'''; left_menu_style = '''rgb(203,91,74)'''; hover_style = '''rgb(218,98,79)'''; bright_color = '''rgb(232,104,84)'''; # 100%, 125%, 150%, 175%, 200%
        main_style = '''rgb(190,85,69)'''; top_style = '''rgb(203,91,74)'''; left_menu_style = '''rgb(203,91,74)'''; hover_style = '''rgb(218,98,79)'''; bright_color = '''rgb(232,104,84)''';
        push_button_styles = f'''QPushButton{{border: none;}}QPushButton:hover{{background-color:{hover_style}}}QPushButton:pressed{{background-color:{bright_color}}}'''
        self.Left_menu.setStyleSheet                        (f'''QFrame                                      {{ background-color: {left_menu_style} }} QFrame#Left_menu  {push_button_styles}''')
        self.Window_Manipulation_Buttons_frame.setStyleSheet(f'''QFrame#Window_Manipulation_Buttons_frame                                                                {push_button_styles}''')
        self.Bottom_Credits_frame.setStyleSheet             (f'''QFrame#Bottom_Credits_frame                 {{ background-color: {bright_color}                                           }}''')
        self.Top_content.setStyleSheet                      (f'''QFrame#Top_content                          {{ background-color: {top_style}                                              }}''')
        self.Logo_frame.setStyleSheet                       (f'''QFrame#Logo_frame                           {{ background-color: {top_style}                                              }}''')
        self.Main_frame.setStyleSheet                       (f'''QFrame#Main_frame                           {{ background-color: {main_style};        border:     2px solid {bright_color}}}''')
        self.Menu_frame.setStyleSheet                       (f'''QFrame#Menu_frame                           {{                                        border-top: 2px solid {bright_color}}}''')
        self.Inbox_frame.setStyleSheet                      (f'''QFrame#Inbox_frame                          {{                                        border-top: 2px solid {bright_color}}}''')
        self.Email_Main_frame.setStyleSheet                 (f'''QFrame#Email_Main_frame                     {{                                        border-top: 2px solid {bright_color}}}''')
        self.Universal_Manager_frame.setStyleSheet          (f'''QFrame#Universal_Manager_frame              {{                                        border-top: 2px solid {bright_color}}}''')
    def setupPurpleStyles(self):
        pass
    def setupPinkStyles(self):
        main_style = '''rgb(255,125,150)'''; top_style = '''rgb(255,135,160)'''; left_menu_style = '''rgb(255,145,170)'''; hover_style = '''rgb(255,155,180)'''; bright_color = '''rgb(255,165,190)'''; # 100%, 125%, 150%, 175%, 200%
        push_button_styles = f'''QPushButton{{border: none;}}QPushButton:hover{{background-color:{hover_style}}}QPushButton:pressed{{background-color:{bright_color}}}'''
        self.Left_menu.setStyleSheet                        (f'''QFrame                                      {{ background-color: {left_menu_style} }} QFrame#Left_menu  {push_button_styles}''')
        self.Window_Manipulation_Buttons_frame.setStyleSheet(f'''QFrame#Window_Manipulation_Buttons_frame                                                                {push_button_styles}''')
        self.Bottom_Credits_frame.setStyleSheet             (f'''QFrame#Bottom_Credits_frame                 {{ background-color: {bright_color}                                           }}''')
        self.Top_content.setStyleSheet                      (f'''QFrame#Top_content                          {{ background-color: {top_style}                                              }}''')
        self.Logo_frame.setStyleSheet                       (f'''QFrame#Logo_frame                           {{ background-color: {top_style}                                              }}''')
        self.Main_frame.setStyleSheet                       (f'''QFrame#Main_frame                           {{ background-color: {main_style};        border:     2px solid {bright_color}}}''')
        self.Menu_frame.setStyleSheet                       (f'''QFrame#Menu_frame                           {{                                        border-top: 2px solid {bright_color}}}''')
        self.Inbox_frame.setStyleSheet                      (f'''QFrame#Inbox_frame                          {{                                        border-top: 2px solid {bright_color}}}''')
        self.Email_Main_frame.setStyleSheet                 (f'''QFrame#Email_Main_frame                     {{                                        border-top: 2px solid {bright_color}}}''')
        self.Universal_Manager_frame.setStyleSheet          (f'''QFrame#Universal_Manager_frame              {{                                        border-top: 2px solid {bright_color}}}''')

    def setupRedStyles(self):
        pass
    def setupWhiteStyles(self):
        pass
    def setupYellowStyles(self):
        #main_style = '''rgb(211,182,67)'''; top_style = '''rgb(227,196,72)'''; left_menu_style = '''rgb(227,196,72)'''; hover_style = '''rgb(244,211,77)'''; bright_color = '''rgb(255,221,81)'''; # 100%, 125%, 150%, 175%, 200%
        #main_style = '''rgb(190,122,32)'''; top_style = '''rgb(202,129,34)'''; left_menu_style = '''rgb(202,129,34)'''; hover_style = '''rgb(217,139,36)'''; bright_color = '''rgb(232,149,39)'''; # 100%, 125%, 150%, 175%, 200%
        main_style = '''rgb(166,190,94)'''; top_style = '''rgb(181,207,103)'''; left_menu_style = '''rgb(181,207,103)'''; hover_style = '''rgb(193,220,109)'''; bright_color = '''rgb(203,232,115)'''; # 100%, 125%, 150%, 175%, 200%
        push_button_styles = f'''QPushButton{{border: none;}}QPushButton:hover{{background-color:{hover_style}}}QPushButton:pressed{{background-color:{bright_color}}}'''
        self.Left_menu.setStyleSheet                        (f'''QFrame                                      {{ background-color: {left_menu_style} }} QFrame#Left_menu  {push_button_styles}''')
        self.Window_Manipulation_Buttons_frame.setStyleSheet(f'''QFrame#Window_Manipulation_Buttons_frame                                                                {push_button_styles}''')
        self.Bottom_Credits_frame.setStyleSheet             (f'''QFrame#Bottom_Credits_frame                 {{ background-color: {bright_color}                                           }}''')
        self.Top_content.setStyleSheet                      (f'''QFrame#Top_content                          {{ background-color: {top_style}                                              }}''')
        self.Logo_frame.setStyleSheet                       (f'''QFrame#Logo_frame                           {{ background-color: {top_style}                                              }}''')
        self.Main_frame.setStyleSheet                       (f'''QFrame#Main_frame                           {{ background-color: {main_style};        border:     2px solid {bright_color}}}''')
        self.Menu_frame.setStyleSheet                       (f'''QFrame#Menu_frame                           {{                                        border-top: 2px solid {bright_color}}}''')
        self.Inbox_frame.setStyleSheet                      (f'''QFrame#Inbox_frame                          {{                                        border-top: 2px solid {bright_color}}}''')
        self.Email_Main_frame.setStyleSheet                 (f'''QFrame#Email_Main_frame                     {{                                        border-top: 2px solid {bright_color}}}''')
        self.Universal_Manager_frame.setStyleSheet          (f'''QFrame#Universal_Manager_frame              {{                                        border-top: 2px solid {bright_color}}}''')