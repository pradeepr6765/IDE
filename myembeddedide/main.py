from editor import CodeEditor
import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPlainTextEdit,
    QDockWidget,
    QLabel
)

from PySide6.QtCore import Qt


class MyEmbeddedIDE(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("My Embedded IDE")
        self.resize(1200, 750)

        # Code Editor
        self.editor = CodeEditor()

        self.editor.setPlaceholderText(
            "Write your embedded C/C++ code here..."
        )

        self.setCentralWidget(self.editor)

        # Project Explorer
        project = QDockWidget("Project Explorer", self)

        project.setWidget(
            QLabel("My Embedded Project")
        )

        self.addDockWidget(
            Qt.DockWidgetArea.LeftDockWidgetArea,
            project
        )

        # Build Output
        output = QDockWidget("Build Output", self)

        output.setWidget(
            QLabel("Build messages will appear here")
        )

        self.addDockWidget(
            Qt.DockWidgetArea.BottomDockWidgetArea,
            output
        )


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MyEmbeddedIDE()

    window.show()

    sys.exit(app.exec())
