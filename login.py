from PyQt6.QtWidgets import QWidget, QMessageBox
from PyQt6.uic import loadUi
from databaseconn import verify_user
from manager import managerDashboard
from staff import staffDashboard

class Form(QWidget):
    def __init__(self):
        super().__init__()
        loadUi("Fashion Login.ui", self)

        self.LoginButton.clicked.connect(self.handle_login)

    def handle_login(self):
        user_id = self.Idfield.text().strip()
        password = self.PasswordField.text().strip()
        role = "Manager" if self.ManagerRadio.isChecked() else "Staff"

        if not user_id or not password:
            QMessageBox.warning(self, "Input Error", "Please fill in all fields.")
            return

        try:
            user = verify_user(user_id, password, role)
            if user and role == "Manager":
                self.manager_window = managerDashboard(self)
                self.manager_window.show()
                self.hide()

            elif user and role == "Staff":
                self.staff_window = staffDashboard(self)
                self.staff_window.show()
                self.hide()

            else:
                QMessageBox.warning(self, "Login Failed", "❌ Invalid credentials")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Database error: {e}")

