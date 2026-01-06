import sys
from datetime import datetime

import mysql.connector
import pandas as pd

from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox, QFileDialog
from PyQt5.QtCore import pyqtSlot

from show_data import Ui_MainWindow


# Database connection class
class ConnectToMySQL:
    def __init__(self):
        self.host = '127.0.0.1'
        self.user = 'root'
        self.password = 'Nepal@2022!'
        self.port = 3306
        self.database = 'amazon'  # <- ✅ Add your database name here
        self.con = None

    def connect(self):
        self.con = mysql.connector.connect( ##This line establishes a connection to a MySQL database using the mysql.connector library.
            host=self.host,
            user=self.user,
            passwd=self.password,
            port=self.port,
            database=self.database
        )

    def get_all_data_from_db(self):                                                                                                                
        try:
            self.connect()
            cursor = self.con.cursor(dictionary=True)
            sql =  "SELECT * FROM customer_info;"
            cursor.execute(sql)
            result = cursor.fetchall()
            return result
        except Exception as e:
            print("❌ Failed to get data from database")
            print(f"Error: {e}")
            return None
        finally:
            if self.con:
                self.con.close()


# Main Window
class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.get_data_btn = self.ui.get_data
        self.select_save_data_btn = self.ui.select_save_data
        self.save_btn = self.ui.save_data
        self.file_path = self.ui.lineEdit
        self.result_table = self.ui.tableWidget

        # Connect signals to slots
        self.get_data_btn.clicked.connect(self.on_get_data_btn_clicked)
        self.select_save_data_btn.clicked.connect(self.on_get_path_btn_clicked)
        self.save_btn.clicked.connect(self.on_save_btn_clicked)

    @pyqtSlot(bool)
    def on_get_data_btn_clicked(self):
        result = ConnectToMySQL().get_all_data_from_db()

        if result:
            self.result_table.setRowCount(len(result))
            for row, item in enumerate(result):
                column_1_item = QTableWidgetItem(str(item['customer_id']))
                column_2_item = QTableWidgetItem(str(item['customer']))
                self.result_table.setItem(row, 0, column_1_item)
                self.result_table.setItem(row, 1, column_2_item)
        else:
            QMessageBox.information(self, 'Warning', 'No data found in database, please try again.')

    @pyqtSlot(bool)
    def on_get_path_btn_clicked(self):
        folder_path = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder_path:
            self.file_path.setText(folder_path)

    @pyqtSlot(bool)
    def on_save_btn_clicked(self):
        file_path = self.file_path.text().strip()
        if not file_path:
            QMessageBox.information(self, 'Warning', 'Please select a path to save the data.')
            return

        now = datetime.now().strftime("%Y-%m-%d")
        file_name = f"Save Data {now}.xlsx"
        data_table = self.result_table

        try:
            writer = pd.ExcelWriter(f"{file_path}/{file_name}")
            headers = [data_table.horizontalHeaderItem(x).text() for x in range(data_table.columnCount())]
            df = pd.DataFrame(columns=headers)

            for row in range(data_table.rowCount()):
                for col in range(data_table.columnCount()):
                    item = data_table.item(row, col)
                    df.at[row, headers[col]] = item.text() if item else ""

            df.to_excel(writer, index=False)
            writer.close()

            QMessageBox.information(self, 'Success', 'Data saved successfully.')
        except Exception as e:
            QMessageBox.information(self, 'Error', f'Failed to save data: {e}')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
