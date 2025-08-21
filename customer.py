from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QMainWindow
from PyQt6.uic import loadUi
from addCustomer import addCustomer
from customerView import RegisteredCustomers
from deleteCustomer import DeleteCustomer

class CustomerWindow(QMainWindow):
    customerDataChanged = pyqtSignal()

    def __init__(self):
        super().__init__()
        loadUi("Customer.ui", self)

        self.addButton.clicked.connect(self.open_add_customer)
        self.viewbutton.clicked.connect(self.open_view_customer)
        self.deleteButton.clicked.connect(self.open_delete_customer)

    def open_add_customer(self):
        add_window = addCustomer(self)
        if add_window.exec():
            self.customerDataChanged.emit()

    def open_view_customer(self):
        self.view_customer = RegisteredCustomers()
        self.view_customer.show()

    def open_delete_customer(self):
        delete_window = DeleteCustomer(self)
        if delete_window.exec():
            self.customerDataChanged.emit()