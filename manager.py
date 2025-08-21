from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtCore import QPropertyAnimation, QRectF, QTimer
from PyQt6.uic import loadUi
from customer import CustomerWindow
from product import Product
from order import Order
import sqlite3

from staffsect import Staff


class managerDashboard(QMainWindow):
    def __init__(self, login_window):
        super().__init__()
        loadUi("managerDashboard.ui", self)
        self.login_window = login_window

        self.customerButton.clicked.connect(self.open_customer_window)
        self.productButton.clicked.connect(self.open_product_window)
        self.orderButton.clicked.connect(self.open_order_window)
        self.staffButton.clicked.connect(self.open_staff_window)
        self.exitButton.clicked.connect(self.logout)
        self.show_banner()
        self.update_customer_count()
        self.update_product_count()
        self.update_order_count()
        self.update_staff_count()

    def show_banner(self):
        self.successBanner.setVisible(True)
        start_rect = QRectF(self.successBanner.x(), -self.successBanner.height(),
                            self.successBanner.width(), self.successBanner.height())
        end_rect = QRectF(self.successBanner.x(), 0,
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
        try:
            self.customer_window = CustomerWindow()
            self.customer_window.show()
            self.customer_window.customerDataChanged.connect(self.update_customer_count)
        except Exception as e:
            print('Error while opening', e)

    def open_product_window(self):
        try:
            self.product_window = Product()
            self.product_window.show()
            self.product_window.productDataChanged.connect(self.update_product_count)
        except Exception as e:
            print('Error while opening', e)

    def open_order_window(self):
        try:
            self.order_window = Order()
            self.order_window.show()
            self.order_window.orderDataChanged.connect(self.update_order_count)
        except Exception as e:
            print('Error while opening', e)

    def open_staff_window(self):
        try:
            self.staff_window = Staff()
            self.staff_window.show()
            self.staff_window.staffDataChanged.connect(self.update_staff_count)
        except Exception as e:
            print('Error while opening',e)

    def update_customer_count(self):
        try:
            conn = sqlite3.connect('fashiondb.db')
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM customer')
            count = cursor.fetchone()[0]
            self.customerButton.setText(f"{count}\nCustomers")
        except Exception as e:
            print("Error fetching customer count", e)
            self.customerButton.setText("0\nCustomers")
        finally:
            conn.close()

    def update_product_count(self):
        try:
            conn = sqlite3.connect('fashiondb.db')
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM product')
            count = cursor.fetchone()[0]
            self.productButton.setText(f"{count}\nProducts")
        except Exception as e:
            print("Error fetching product count", e)
            self.productButton.setText("0\nProducts")
        finally:
            conn.close()

    def update_order_count(self):
        try:
            conn = sqlite3.connect('fashiondb.db')
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM orders')
            count = cursor.fetchone()[0]
            self.orderButton.setText(f"{count}\nOrders")
        except Exception as e:
            print("Error fetching order count", e)
            self.orderButton.setText("0\nOrders")
        finally:
            conn.close()

    def update_staff_count(self):
        try:
            conn = sqlite3.connect('fashiondb.db')
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM staff')
            count = cursor.fetchone()[0]
            self.staffButton.setText(f"{count}\nStaff")
        except Exception as e:
            print("Error fetching staff count", e)
            self.staffButton.setText("0\nStaff")
        finally:
            conn.close()