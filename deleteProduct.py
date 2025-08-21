from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import sqlite3

class DeleteProduct(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi("deleteProduct.ui", self)

        self.deleteButton.clicked.connect(self.delete_product)
        self.cancelButton.clicked.connect(self.reject)

    def delete_product(self):
        product_id = self.productIDField.text().strip()

        if not product_id:
            QMessageBox.warning(self, "Input Error", "Please enter a product ID.")
            return

        try:
            conn = sqlite3.connect("fashiondb.db")
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM product WHERE product_id = ?", (product_id,))
            record = cursor.fetchone()

            if not record:
                QMessageBox.warning(self, "Not Found", "Product not found.")
                return

            cursor.execute("DELETE FROM product WHERE product_id = ?", (product_id,))
            conn.commit()

            QMessageBox.information(self, "Success", f"Product ID {product_id} deleted.")
            self.accept()

        except Exception as e:
            QMessageBox.warning(self, "Error",f"Failed to delete product {product_id}: {e}")

        finally:
            conn.close()