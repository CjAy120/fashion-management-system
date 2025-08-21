from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
from databaseconn import add_staff

class AddStaff(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi('addStaff.ui',self)

        self.addStaff.clicked.connect(self.add_staff)
        self.clearButton.clicked.connect(self.clear_staff)

    def add_staff(self):
        id = self.idField.text().strip()
        fn = self.firstName.text().strip()
        ln = self.lastName.text().strip()
        contact = self.contact.text().strip()
        address = self.address.text().strip()

        if not id or not fn or not ln or not contact or not address:
            QMessageBox.warning(self, "Input error", "Please fill all fields")
            return

        if add_staff(id, fn, ln, contact, address):
            QMessageBox.information(self, "Success", "Successfully added staff")
            self.accept()
        else:
            QMessageBox.warning(self, "Error", "Failed to add staff")

    def clear_staff(self):
            self.idField.clear()
            self.firstName.clear()
            self.lastName.clear()
            self.contact.clear()
            self.address.clear()
