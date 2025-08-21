from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import sqlite3

class DeleteOrder(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi('deleteOrder.ui', self)

        self.deleteButton.clicked.connect(self.delete_order)
        self.cancelButton.clicked.connect(self.reject)

    def delete_order(self):
        order_id = self.orderIDField.text().strip()

        if not order_id:
            QMessageBox.warning(self, 'Input Error', 'Please enter order ID.')
            return

        try:
            conn = sqlite3.connect('fashiondb.db')
            cursor = conn.cursor()

            cursor.execute('SELECT * from orders WHERE order_Id = ?', (order_id,))
            record = cursor.fetchone()

            if not record:
                QMessageBox.warning(self, 'Order Not Found', 'Order Not Found.')
                return

            cursor.execute('DELETE from orders WHERE order_Id = ?', (order_id,))
            conn.commit()

            QMessageBox.information(self, 'Success', f"Order ID {order_id} deleted.")
            self.accept()

        except Exception as e:
            QMessageBox.warning(self, 'Error', f'Failed to delete product: {order_id}: {e}')

        finally:
            conn.close()