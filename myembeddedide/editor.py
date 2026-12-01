from PySide6.QtWidgets import (
    QPlainTextEdit,
    QWidget,
    QTextEdit
)

from PySide6.QtGui import (
    QSyntaxHighlighter,
    QTextCharFormat,
    QColor,
    QFont,
    QPainter,
    QTextFormat
)

from PySide6.QtCore import (
    Qt,
    QRect,
    QSize,
    QRegularExpression
)


# ==================================
# 1. LINE NUMBER AREA
# ==================================

class LineNumberArea(QWidget):

    def __init__(self, editor):
        super().__init__(editor)

        self.editor = editor

    def sizeHint(self):
        return QSize(
            self.editor.lineNumberAreaWidth(), 0
        )

    def paintEvent(self, event):
        self.editor.lineNumberAreaPaintEvent(event)


# ==================================
# 2. C++ SYNTAX HIGHLIGHTER
# ==================================

class CppHighlighter(QSyntaxHighlighter):

    def __init__(self, document):

        super().__init__(document)

        self.rules = []

        # C/C++ Keywords
        keywords = [
            "int", "float", "char", "void",
            "if", "else", "while", "for",
            "return", "switch", "case",
            "break", "continue", "static",
            "const", "unsigned", "struct",
            "typedef", "volatile", "long",
            "short", "double", "enum"
        ]

        keyword_format = QTextCharFormat()
        keyword_format.setForeground(
            QColor("#569CD6")
        )
        keyword_format.setFontWeight(
            QFont.Weight.Bold
        )

        for word in keywords:

            pattern = QRegularExpression(
                r"\b" + word + r"\b"
            )

            self.rules.append(
                (pattern, keyword_format)
            )

        # Strings
        string_format = QTextCharFormat()
        string_format.setForeground(
            QColor("#CE9178")
        )

        self.rules.append((
            QRegularExpression(r'"[^"]*"'),
            string_format
        ))

        # Numbers
        number_format = QTextCharFormat()
        number_format.setForeground(
            QColor("#B5CEA8")
        )

        self.rules.append((
            QRegularExpression(r"\b\d+\b"),
            number_format
        ))

        # Comments
        comment_format = QTextCharFormat()
        comment_format.setForeground(
            QColor("#6A9955")
        )

        self.rules.append((
            QRegularExpression(r"//[^\n]*"),
            comment_format
        ))

        # Preprocessor
        preprocessor_format = QTextCharFormat()
        preprocessor_format.setForeground(
            QColor("#C586C0")
        )

        self.rules.append((
            QRegularExpression(r"^\s*#.*"),
            preprocessor_format
        ))

    def highlightBlock(self, text):

        for pattern, text_format in self.rules:

            matches = pattern.globalMatch(text)

            while matches.hasNext():

                match = matches.next()

                self.setFormat(
                    match.capturedStart(),
                    match.capturedLength(),
                    text_format
                )


# ==================================
# 3. MAIN CODE EDITOR
# ==================================
class CppHighlighter(QSyntaxHighlighter):

    def __init__(self, document):
        super().__init__(document)

        self.rules = []

        # Keywords
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor("#0000CC"))
        keyword_format.setFontWeight(QFont.Weight.Bold)

        keywords = [
            "int", "void", "return", "if", "else",
            "while", "for", "do", "switch", "case",
            "break", "continue", "const", "static",
            "struct", "typedef", "enum", "sizeof"
        ]

        for word in keywords:
            self.rules.append((
                QRegularExpression(r"\b" + word + r"\b"),
                keyword_format
            ))

        # Data types
        type_format = QTextCharFormat()
        type_format.setForeground(QColor("#267F99"))

        types = [
            "float", "double", "char", "long",
            "short", "unsigned", "signed", "uint8_t",
            "uint16_t", "uint32_t"
        ]

        for word in types:
            self.rules.append((
                QRegularExpression(r"\b" + word + r"\b"),
                type_format
            ))

        # Strings
        string_format = QTextCharFormat()
        string_format.setForeground(QColor("#A31515"))

        self.rules.append((
            QRegularExpression(r'"[^"\\]*(\\.[^"\\]*)*"'),
            string_format
        ))

        # Comments
        comment_format = QTextCharFormat()
        comment_format.setForeground(QColor("#008000"))

        self.rules.append((
            QRegularExpression(r"//[^\n]*"),
            comment_format
        ))

        # Numbers
        number_format = QTextCharFormat()
        number_format.setForeground(QColor("#098658"))

        self.rules.append((
            QRegularExpression(r"\b\d+(\.\d+)?\b"),
            number_format
        ))

        # Preprocessor
        preprocessor_format = QTextCharFormat()
        preprocessor_format.setForeground(QColor("#AF00DB"))

        self.rules.append((
            QRegularExpression(r"^\s*#.*"),
            preprocessor_format
        ))

    def highlightBlock(self, text):

        for pattern, text_format in self.rules:

            iterator = pattern.globalMatch(text)

            while iterator.hasNext():

                match = iterator.next()

                self.setFormat(
                    match.capturedStart(),
                    match.capturedLength(),
                    text_format
                )
class CodeEditor(QPlainTextEdit):

    def __init__(self):

        super().__init__()

        # Syntax Highlighter
        self.highlighter = CppHighlighter(
            self.document()
        )

        # Line Number Area
        self.lineNumberArea = LineNumberArea(self)

        self.blockCountChanged.connect(
            self.updateLineNumberAreaWidth
        )

        self.updateRequest.connect(
            self.updateLineNumberArea
        )

        self.cursorPositionChanged.connect(
            self.highlightCurrentLine
        )

        self.updateLineNumberAreaWidth(0)

        self.highlightCurrentLine()

    # Calculate Line Number Width
    def lineNumberAreaWidth(self):

        digits = len(
            str(max(1, self.blockCount()))
        )

        return 15 + digits * 10

    # Update Line Number Width
    def updateLineNumberAreaWidth(self, _):

        self.setViewportMargins(
            self.lineNumberAreaWidth(),
            0, 0, 0
        )

    # Update Line Number Area
    def updateLineNumberArea(self, rect, dy):

        if dy:

            self.lineNumberArea.scroll(0, dy)

        else:

            self.lineNumberArea.update(
                0,
                rect.y(),
                self.lineNumberArea.width(),
                rect.height()
            )

        if rect.contains(self.viewport().rect()):

            self.updateLineNumberAreaWidth(0)

    # Resize Event
    def resizeEvent(self, event):

        super().resizeEvent(event)

        cr = self.contentsRect()

        self.lineNumberArea.setGeometry(
            QRect(
                cr.left(),
                cr.top(),
                self.lineNumberAreaWidth(),
                cr.height()
            )
        )

    # Paint Line Numbers
    def lineNumberAreaPaintEvent(self, event):

        painter = QPainter(self.lineNumberArea)

        painter.fillRect(
            event.rect(),
            QColor("#252526")
        )

        block = self.firstVisibleBlock()

        blockNumber = block.blockNumber()

        top = int(
            self.blockBoundingGeometry(block)
            .translated(self.contentOffset()).top()
        )

        bottom = top + int(
            self.blockBoundingRect(block).height()
        )

        while block.isValid() and top <= event.rect().bottom():

            if block.isVisible() and bottom >= event.rect().top():

                painter.setPen(
                    QColor("#858585")
                )

                painter.drawText(
                    0,
                    top,
                    self.lineNumberArea.width() - 5,
                    self.fontMetrics().height(),
                    Qt.AlignmentFlag.AlignRight,
                    str(blockNumber + 1)
                )

            block = block.next()

            top = bottom

            if block.isValid():

                bottom = top + int(
                    self.blockBoundingRect(block).height()
                )

            blockNumber += 1

    # Highlight Current Line
    def highlightCurrentLine(self):

        selections = []

        if not self.isReadOnly():

            selection = QTextEdit.ExtraSelection()

            lineColor = QColor("#EAF2FF")

            selection.format.setBackground(
                lineColor
            )

            selection.format.setProperty(
                QTextFormat.Property.FullWidthSelection,
                True
            )

            selection.cursor = self.textCursor()

            selection.cursor.clearSelection()

            selections.append(selection)

        self.setExtraSelections(selections)