import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import Qt, QUrl

class TransparentClockWidget(QMainWindow):
    def __init__(self):
        super().__init__()

        # --- Window Configuration ---
        self.setWindowTitle("Death Clock Widget")
        self.resize(360, 420)  # Adjust size as needed

        # remove title bar and make frameless
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | 
            Qt.WindowType.WindowStaysOnBottomHint | 
            Qt.WindowType.Tool  # Hides from taskbar (optional)
        )
        
        # Transparent background
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # --- Web Engine Setup ---
        self.browser = QWebEngineView()
        self.browser.page().setBackgroundColor(Qt.GlobalColor.transparent)
        
        # Load the local HTML file
        local_html_path = os.path.abspath("widget.html")
        self.browser.setUrl(QUrl.fromLocalFile(local_html_path))

        self.setCentralWidget(self.browser)

        # Variables for dragging
        self.old_pos = None

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if self.old_pos:
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.pos() + delta)
            self.old_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = None

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TransparentClockWidget()
    window.show()
    sys.exit(app.exec())
