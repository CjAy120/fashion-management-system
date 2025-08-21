from PyQt6.QtCore import Qt,QDate
from PyQt6.QtWidgets import QDialog, QMessageBox, QCompleter
from PyQt6.uic import loadUi
from databaseconn import add_order,get_all_customers,get_customer_by_name, get_all_products, get_product_by_name

class AddOrder(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi('addOrder.ui', self)
        self.orderDate.setDate(QDate.currentDate())

        customers = get_all_customers()
        self.customer_map = {name: cid for cid, name in customers}

        customer_completer = QCompleter([name for _, name in customers], self)
        customer_completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.customerName.setCompleter(customer_completer)
        customer_completer.activated.connect(self.fill_customer_details)

        products = get_all_products()
        self.product_map = {}

        self.selectProduct.clear()
        for pid, pname in products:
            self.selectProduct.addItem(pname, pid)
            self.product_map[pname] = pid

        self.addOrder.clicked.connect(self.insert_order)
        self.cancel.clicked.connect(self.reject)

        self.status.clear()
        self.status.addItems(["NOT PAID", "PAID"])

    def fill_customer_details(self, name):
        customer = get_customer_by_name(name)
        if customer:
            _, _, _, contact = customer
            self.phoneNumber.setText(contact)

    def insert_order(self):
        name = self.customerName.text().strip()
        phone = self.phoneNumber.text().strip()
        product = self.selectProduct.currentText().strip()
        quantity = self.quantity.text().strip()
        orderDate = self.orderDate.text().strip()
        status = self.status.currentText().strip()
        product_id = self.selectProduct.currentData()

        if not name or not phone or not product or not quantity or not orderDate or not status:
            QMessageBox.warning(self, 'Input error', 'Please fill all fields')
            return

        customer_id = self.customer_map.get(name)
        if not customer_id:
            QMessageBox.warning(self, 'Error', 'Customer not found in database')
            return

        if not product_id:
            QMessageBox.warning(self, 'Error', 'Product not found in database')
            return

        if add_order(product_id, customer_id, quantity, orderDate, status):
            QMessageBox.information(self, 'Success', 'Order added')
            self.accept()
        else:
            QMessageBox.warning(self, 'Error', 'Failed to add order')
