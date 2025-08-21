from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtCore import QPropertyAnimation, QRect, QTimer
from PyQt6.uic import loadUi
from customer import CustomerWindow
from product import Product


class staffDashboard(QMainWindow):
    def __init__(self, login_window):
        super().__init__()
        loadUi("StaffDashboard.ui", self)
        self.login_window = login_window

        self.customerButton.clicked.connect(self.open_customer_window)
        self.productButton.clicked.connect(self.open_product_window)
        self.exitButton.clicked.connect(self.logout)
        self.show_banner()

    def show_banner(self):
        self.successBanner.setVisible(True)
        start_rect = QRect(self.successBanner.x(), -self.successBanner.height(),
                           self.successBanner.width(), self.successBanner.height())
        end_rect = QRect(self.successBanner.x(), 0,
                         self.successBanner.width(), self.successBanner.height())

        self.animation = QPropertyAnimation(self.successBanner, b"geometry")
        self.animation.setDuration(500)
        self.animation.setStartValue(start_rect)
        self.animation.setEndValue(end_rect)
        self.animation.start()

        QTimer.singleShot(3000, self.hide_banner)

    def hide_banner(self):
        self.successBanner.setVisible(False)

    def logout(self):
        self.login_window.show()
        self.close()

    def open_customer_window(self):
        self.customer_window = CustomerWindow()
        self.customer_window.show()

    def open_product_window(self):
        self.product_window = Product()
        self.product_window.show()