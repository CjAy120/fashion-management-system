from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QMainWindow
from PyQt6.uic import loadUi
from addStaff import AddStaff
from deleteStaff import DeleteStaff
from viewStaff import EmployedStaff

class Staff(QMainWindow):
    staffDataChanged = pyqtSignal()

    def __init__(self):
        super().__init__()
        loadUi("Staff.ui", self)

        self.addButton.clicked.connect(self.open_add_staff)
        self.viewbutton.clicked.connect(self.open_view_staff)
        self.deleteButton.clicked.connect(self.open_delete_staff)

    def open_add_staff(self):
         add_window = AddStaff(self)
         if add_window.exec():
             self.staffDataChanged.emit()

    def open_view_staff(self):
        self.view_staff = EmployedStaff()
        self.view_staff.show()

    def open_delete_staff(self):
        delete_window = DeleteStaff(self)
        if delete_window.exec():
            self.staffDataChanged.emit()