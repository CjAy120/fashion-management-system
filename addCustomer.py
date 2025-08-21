from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
from databaseconn import add_customer

class addCustomer(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi('addCustomer.ui', self)

        self.addCustomer.clicked.connect(self.insert_customer)
        self.clearButton.clicked.connect(self.clear_fields)

    def insert_customer(self):
        id = self.idField.text().strip()
        fn = self.firstName.text().strip()
        ln = self.lastName.text().strip()
        contact = self.contact.text().strip()
        address = self.address.text().strip()
        chest = self.chest.text().strip()
        topLength = self.topLength.text().strip()
        aroundArm = self.aroundArms.text().strip()
        sleeve = self.sleeveLength.text().strip()
        wrist = self.wrist.text().strip()
        waist = self.waist.text().strip()
        trousers = self.trousersLength.text().strip()
        thighs = self.thighs.text().strip()
        seat = self.seat.text().strip()

        if not id or not fn or not ln or not contact or not address or not chest or not topLength or not aroundArm or not sleeve or not wrist or not waist or not trousers or not thighs or not seat:
            QMessageBox.warning(self, "Input error", "Please fill all fields")
            return

        if add_customer(id, fn, ln,contact, address, chest, topLength, aroundArm, sleeve, wrist,waist, trousers, thighs, seat):
            QMessageBox.information(self, "Success", "Customer Added")
            self.accept()
        else:
            QMessageBox.critical(self, "Error", "Failed to add customer")

    def clear_fields(self):
        self.idField.clear()
        self.firstName.clear()
        self.lastName.clear()
        self.contact.clear()
        self.address.clear()
        self.chest.clear()
        self.topLength.clear()
        self.aroundArms.clear()
        self.sleeveLength.clear()
        self.wrist.clear()
        self.waist.clear()
        self.trousersLength.clear()
        self.thighs.clear()
        self.seat.clear()