from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
from databaseconn import add_product

class addProduct(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi('addProduct.ui', self)

        self.addProduct.clicked.connect(self.insert_customer)
        self.clearButton.clicked.connect(self.clear_fields)

    def insert_customer(self):
        id = self.idField.text().strip()
        name = self.name.text().strip()
        description = self.descripField.text().strip()
        brand = self.brandField.text().strip()

        if not id or not name or not description or not brand:
            QMessageBox.warning(self, "Input error", "Please fill all fields")
            return

        if add_product(id, name, description, brand):
            QMessageBox.information(self, "Success", "Product Added")
            self.accept()
        else:
            QMessageBox.critical(self, "Error", "Failed to add product")

    def clear_fields(self):
        self.idField.clear()
        self.name.clear()
        self.descripField.clear()
        self.brandField.clear()
