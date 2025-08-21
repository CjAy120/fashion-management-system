from PyQt6.QtWidgets import QApplication
from login import Form
import sys

app = QApplication([])

app.setStyleSheet("""
    QWidget {
        color: black;
    }
""")

window = Form()
window.show()
sys.exit(app.exec())
