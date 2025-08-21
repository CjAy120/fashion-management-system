from PyQt6.QtWidgets import QDialog, QMainWindow
from PyQt6.uic import loadUi
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery


class StoredProducts(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('viewProducts.ui', self)
        self.load_customer()

    def load_customer(self):
        db = QSqlDatabase.addDatabase('QSQLITE')
        db.setDatabaseName('fashiondb.db')

        if not db.open():
            print('Failed to connect to database')
            return

        model = QSqlTableModel(self, db)
        model.setTable('product')
        model.select()

        self.StoredProductsTable.setModel(model)