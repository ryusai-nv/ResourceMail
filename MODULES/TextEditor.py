from PySide6.QtWidgets import QApplication, QTextEdit, QColorDialog
from PySide6.QtCore import Qt, QByteArray, QBuffer, QIODevice
from PySide6.QtGui import QTextCharFormat, QTextListFormat, QFont, QKeySequence, QKeyEvent, QIcon

from MAIN.InsertLinkWindow import Insert_Link_window
from MAIN.AttachmentsWindow import Attachments_window

import os

class TextEditor:
    def setupFont(self):
        font_names = 'Arial|Times New Roman|Courier|Arial Black|Arial Narrow|Comic Sans MS|Garamond|Georgia|Tahoma|Trebuchet MS|Verdana'.split('|')
        for i, font_name in enumerate(font_names):
            font = QFont(font_name)
            self.font_type_comboBox.setEditable(True)
            self.font_type_comboBox.setItemData(i, font, Qt.FontRole)

    def setupIcons(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        icons_dir = os.path.join(current_dir, "TextEditorICONS")
        self.start_set_link_window_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'attachment_black_20dp.png')))
        self.bold_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'format_bold_black_20dp.png')))
        self.italic_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'format_italic_black_20dp.png')))
        self.underline_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'format_underlined_black_20dp.png')))
        self.text_color_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'text_format_black_20dp.png')))
        self.background_color_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'text_format_black_20dp.png')))
        self.align_left_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'format_align_left_black_20dp.png')))
        self.align_center_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'format_align_center_black_20dp.png')))
        self.align_right_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'format_align_right_black_20dp.png')))
        self.numbered_list_toolButton.setIcon(QIcon(os.path.join(icons_dir, 'format_list_numbered_black_20dp.png')))
        self.bulleted_list_toolButton.setIcon(QIcon( os.path.join(icons_dir, 'format_list_bulleted_black_20dp.png')))

    def apply_char_format(self, attribute, value):
        cursor = self.description_textEdit.textCursor()
        fmt = QTextCharFormat()
        if attribute == 'bold':
            fmt.setFontWeight(QFont.Weight.Bold if value else QFont.Weight.Normal)
        elif attribute == 'italic':
            fmt.setFontItalic(value)
        elif attribute == 'underline':
            fmt.setFontUnderline(value)
        cursor.mergeCharFormat(fmt)

    def make_text_bold(self, checked):
        self.apply_char_format('bold', checked)

    def make_text_italic(self, checked):
        self.apply_char_format('italic', checked)

    def make_text_underline(self, checked):
        self.apply_char_format('underline', checked)

    def select_text_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.description_textEdit.setTextColor(color)

    def select_background_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.description_textEdit.setTextBackgroundColor(color)

    def align_text(self, alignment):
        self.description_textEdit.setAlignment(alignment)

    def align_text_left(self):
        self.align_text(Qt.AlignLeft)

    def align_text_center(self):
        self.align_text(Qt.AlignHCenter)

    def align_text_right(self):
        self.align_text(Qt.AlignRight)

    def change_font_size(self, index):
        font_sizes = [8, 10, 12, 16]
        cursor = self.description_textEdit.textCursor()
        if cursor.hasSelection():
            fmt = cursor.charFormat()
        else:
            fmt = self.description_textEdit.currentCharFormat()
        fmt.setFontPointSize(font_sizes[index])
        if cursor.hasSelection():
            cursor.mergeCharFormat(fmt)
        else:
            self.description_textEdit.setCurrentCharFormat(fmt)

    def change_font_type(self, index):
        font_names = [
            'Arial', 'Times New Roman', 'Courier', 'Arial Black', 'Arial Narrow',
            'Comic Sans MS', 'Garamond', 'Georgia', 'Tahoma', 'Trebuchet MS', 'Verdana'
        ]
        cursor = self.description_textEdit.textCursor()
        if cursor.hasSelection():
            fmt = cursor.charFormat()
        else:
            fmt = self.description_textEdit.currentCharFormat()
        fmt.setFontFamily(font_names[index])
        if cursor.hasSelection():
            cursor.mergeCharFormat(fmt)
        else:
            self.description_textEdit.setCurrentCharFormat(fmt)

    def make_list(self, style):
        cursor = self.description_textEdit.textCursor()
        cursor.beginEditBlock()
        list_format = QTextListFormat()
        list_format.setStyle(style)
        cursor.createList(list_format)
        cursor.endEditBlock()

    def make_numbered_list(self):
        self.make_list(QTextListFormat.ListDecimal)

    def make_bulleted_list(self):
        self.make_list(QTextListFormat.ListDisc)

    def update_text_format_buttons(self):
        cursor = self.description_textEdit.textCursor()
        if cursor.hasSelection():
            fmt = cursor.charFormat()
        else:
            fmt = self.description_textEdit.currentCharFormat()

        # Блокируем сигналы кнопок перед установкой checked
        self.bold_toolButton.blockSignals(True)
        self.italic_toolButton.blockSignals(True)
        self.underline_toolButton.blockSignals(True)

        self.bold_toolButton.setChecked(fmt.font().bold())
        self.italic_toolButton.setChecked(fmt.font().italic())
        self.underline_toolButton.setChecked(fmt.font().underline())

        # Разблокируем сигналы кнопок после установки checked
        self.bold_toolButton.blockSignals(False)
        self.italic_toolButton.blockSignals(False)
        self.underline_toolButton.blockSignals(False)

    def setup_key_press_event(self):
            self.description_textEdit.keyPressEvent = self.description_input_keyPressEvent

    def start_set_link_window(self):
        self.link_form = Insert_Link_window(self)
        self.link_form.setWindowModality(Qt.ApplicationModal)
        self.link_form.show()

    def edit_attachments_window(self, is_msg):
        self.attachment_window = Attachments_window(self, is_msg)
        self.attachment_window.setWindowModality(Qt.ApplicationModal)
        self.attachment_window.show()

    def description_input_keyPressEvent(self, event: QKeyEvent):
        # Проверяем, является ли нажатие комбинацией клавиш CTRL + V
        if event.matches(QKeySequence.Paste):
            # Проверяем, является ли содержимое буфера обмена изображением
            clipboard = QApplication.clipboard()
            if clipboard.mimeData().hasImage():
                # Получаем данные изображения и преобразуем их в формат base64
                image = clipboard.image()
                byte_array = QByteArray()
                buffer = QBuffer(byte_array)
                buffer.open(QIODevice.WriteOnly)
                image.save(buffer, "PNG")
                image_base64 = byte_array.toBase64().data().decode()

                # Формируем HTML-разметку с изображением и вставляем её в QTextEdit
                html = f"<img src=\"data:image/png;base64,{image_base64}\"/>"
                self.description_textEdit.insertHtml(html)
                return  # Прерываем выполнение метода после вставки изображения

        # Если нажатие не является комбинацией клавиш CTRL + V, вызываем стандартную обработку события
        QTextEdit.keyPressEvent(self.description_textEdit, event)