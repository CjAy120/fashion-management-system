from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import sqlite3

class DeleteCustomer(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi("deleteCustomer.ui", self)

        self.deleteButton.clicked.connect(self.delete_customer)
        self.cancelButton.clicked.connect(self.reject)

    def delete_customer(self):
        customer_id = self.customerIDField.text().strip()

        if not customer_id:
            QMessageBox.warning(self, "Input Error", "Please enter a customer ID.")
            return

        try:
            conn = sqlite3.connect("fashiondb.db")
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM customer WHERE customer_id = ?", (customer_id,))
            record = cursor.fetchone()

            if not record:
                QMessageBox.warning(self, "Not Found", "Customer not found.")
                return

            cursor.execute("DELETE FROM customer WHERE customer_id = ?", (customer_id,))
            conn.commit()

            QMessageBox.information(self, "Success", f"Customer ID {customer_id} deleted.")
            self.accept()

        except Exception as e:
            QMessageBox.warning(self, "Error",f"Failed to delete customer {customer_id}: {e}")

        finally:
            conn.close()