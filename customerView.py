from PyQt6.QtWidgets import QDialog, QMainWindow
from PyQt6.uic import loadUi
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery


class RegisteredCustomers(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('viewCustomers.ui', self)
        self.load_customer()

    def load_customer(self):
        db = QSqlDatabase.addDatabase('QSQLITE')
        db.setDatabaseName('fashiondb.db')

        if not db.open():
            print('Failed to connect to database')
            return

        model = QSqlTableModel(self, db)
        model.setTable('customer')
        model.select()

        self.registeredCustomersTable.setModel(model)
        self.registeredCustomersTable.setAlternatingRowColors(True)