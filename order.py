from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import  QWidget
from PyQt6.uic import loadUi
from addOrder import AddOrder
from deleteOrder import DeleteOrder
from orderView import processedOrders

class Order(QWidget):
    orderDataChanged = pyqtSignal()

    def __init__(self):
        super().__init__()
        loadUi('Order.ui', self)

        self.addButton.clicked.connect(self.open_add_order)
        self.viewbutton.clicked.connect(self.open_view_order)
        self.deleteButton.clicked.connect(self.open_delete_order)

    def open_add_order(self):
        add_window = AddOrder(self)
        if add_window.exec():
            self.orderDataChanged.emit()

    def open_view_order(self):
        try:
            self.view_orders = processedOrders()
            self.view_orders.show()
        except Exception as e:
            print("Error opening view orders:", e)

    def open_delete_order(self):
        delete_window = DeleteOrder(self)
        if delete_window.exec():
            self.orderDataChanged.emit()
