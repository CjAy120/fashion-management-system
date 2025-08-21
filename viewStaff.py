from PyQt6.QtWidgets import QMainWindow
from PyQt6.uic import loadUi
from PyQt6.QtSql import QSqlDatabase,QSqlTableModel

class EmployedStaff(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('viewStaff.ui', self)
        self.load_staff()

    def load_staff(self):
        db = QSqlDatabase.addDatabase("QSQLITE")
        db.setDatabaseName('fashiondb.db')

        if not db.open():
            print('Failed to open database')
            return

        model  = QSqlTableModel(self, db)
        model.setTable('staff')
        model.select()

        self.EmployedStaffTable.setModel(model)
        self.EmployedStaffTable.setAlternatingRowColors(True)