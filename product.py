from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QMainWindow
from PyQt6.uic import loadUi
from addProduct import addProduct
from productView import StoredProducts
from deleteProduct import DeleteProduct

class Product(QMainWindow):
    productDataChanged = pyqtSignal()

    def __init__(self):
        super().__init__()
        loadUi("Product.ui", self)

        self.addButton.clicked.connect(self.open_add_product)
        self.viewbutton.clicked.connect(self.open_view_product)
        self.deleteButton.clicked.connect(self.open_delete_product)

    def open_add_product(self):
        add_window = addProduct(self)
        if add_window.exec():
            self.productDataChanged.emit()

    def open_view_product(self):
        self.view_customer = StoredProducts()
        self.view_customer.show()

    def open_delete_product(self):
        delete_window = DeleteProduct(self)
        if delete_window.exec():
            self.productDataChanged.emit()