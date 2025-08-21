from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import sqlite3

class DeleteStaff(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi('deleteStaff.ui', self)

        self.deleteButton.clicked.connect(self.delete_staff)
        self.cancelButton.clicked.connect(self.reject)

    def delete_staff(self):
        staff_id = self.StaffIDField.text().strip()

        if not staff_id:
            QMessageBox.warning(self, "Input Error", "Please enter a staff ID")
            return

        try:
            conn = sqlite3.connect('fashiondb.db')
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM staff WHERE staff_Id = ?", (staff_id,))
            record = cursor.fetchone()

            if not record:
                QMessageBox.warning(self, "Input Error", "Staff not found")
                return

            cursor.execute("DELETE FROM staff WHERE staff_Id = ?", (staff_id,))
            conn.commit()

            QMessageBox.information(self, "Success", "Successfully deleted staff")
            self.accept()

        except sqlite3.Error as e:
            QMessageBox.warning(self, "Error", f'Failed to delete staff: {staff_id}: {e}')

        finally:
            if conn:
                conn.close()