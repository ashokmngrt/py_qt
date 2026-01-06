# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QFrame

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/icon/icons/database-48.ico"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        MainWindow.setWindowIcon(icon)

        MainWindow.setStyleSheet("""
        #MainWindow {
            background-color: qlineargradient(spread:pad, x1:0.456692, y1:0.122, x2:0, y2:0.964, stop:0 rgba(38, 155, 178, 255), stop:1 rgba(255, 255, 255, 255));
        }
        #MainWindow QPushButton {
            border-radius: 5px;
            border: 1px solid rgb(127, 127, 127);
            background-color: rgb(255, 255, 255);
            text-align: center;
            padding: 4px 8px;
        }
        #MainWindow QPushButton:hover {
            background-color: rgb(0, 170, 255);
            color: rgb(255, 255, 255);
        }
        #MainWindow QPushButton:pressed {
            padding-left: 15px;
        }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setContentsMargins(10, 10, 10, 10)
        self.verticalLayout.setSpacing(10)

        # Banner section
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setStyleSheet("""
        #widget {
            background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(56, 238, 241, 255), stop:1 rgba(255, 255, 255, 255));
            border: 1px;
            border-radius: 10px;
        }
        """)
        self.widget.setObjectName("widget")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.widget)
        self.icon = QtWidgets.QLabel(self.widget)
        self.icon.setMaximumSize(QtCore.QSize(60, 60))
        self.icon.setPixmap(QtGui.QPixmap(":/icon/icons/database-149760_1920.png"))
        self.icon.setScaledContents(True)
        self.icon.setObjectName("icon")
        self.horizontalLayout_2.addWidget(self.icon)

        self.label_2 = QtWidgets.QLabel(self.widget)
        font = QtGui.QFont()
        font.setFamily("Bauhaus 93")
        font.setPointSize(14)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.horizontalLayout_2.addWidget(self.label_2)
        self.horizontalLayout_2.addStretch()
        self.verticalLayout.addWidget(self.widget)

        # Button row + SQL query input
        self.widget_3 = QtWidgets.QWidget(self.centralwidget)
        self.widget_3.setMaximumHeight(90)
        self.widget_3.setObjectName("widget_3")
        self.queryLayout = QtWidgets.QVBoxLayout(self.widget_3)
        self.queryLayout.setContentsMargins(0, 0, 0, 0)

        self.queryEdit = QtWidgets.QLineEdit(self.widget_3)
        self.queryEdit.setPlaceholderText("Write SQL query here, e.g., SELECT * FROM customer_info")
        self.queryEdit.setObjectName("queryEdit")
        self.queryLayout.addWidget(self.queryEdit)

        self.horizontalLayout = QtWidgets.QHBoxLayout()

        self.lineEdit = QtWidgets.QLineEdit(self.widget_3)
        self.lineEdit.setMaximumWidth(250)
        self.lineEdit.setReadOnly(True)
        self.lineEdit.setObjectName("lineEdit")
        self.horizontalLayout.addWidget(self.lineEdit)

        self.select_save_data = QtWidgets.QPushButton(self.widget_3)
        self.select_save_data.setIcon(QtGui.QIcon(":/icon/icons/folder-4-48.ico"))
        self.select_save_data.setObjectName("select_save_data")
        self.horizontalLayout.addWidget(self.select_save_data)

        self.save_data = QtWidgets.QPushButton(self.widget_3)
        self.save_data.setIcon(QtGui.QIcon(":/icon/icons/edit-11-48.ico"))
        self.save_data.setObjectName("save_data")
        self.horizontalLayout.addWidget(self.save_data)

        self.line = QtWidgets.QFrame(self.widget_3)
        self.line.setFrameShape(QtWidgets.QFrame.VLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setObjectName("line")
        self.horizontalLayout.addWidget(self.line)

        self.get_data = QtWidgets.QPushButton(self.widget_3)
        self.get_data.setIcon(QtGui.QIcon(":/icon/icons/search-3-48.ico"))
        self.get_data.setObjectName("get_data")
        self.horizontalLayout.addWidget(self.get_data)
        self.horizontalLayout.addStretch()

        self.queryLayout.addLayout(self.horizontalLayout)
        self.verticalLayout.addWidget(self.widget_3)

        # Table section
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(0)
        self.tableWidget.setRowCount(0)
        self.tableWidget.horizontalHeader().setStretchLastSection(True)
        self.tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.verticalLayout.addWidget(self.tableWidget)

        MainWindow.setCentralWidget(self.centralwidget)

        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Show Data"))
        self.label_2.setText(_translate("MainWindow", "Get And Show Data From MySQL"))
        self.lineEdit.setPlaceholderText(_translate("MainWindow", "Save path"))
        self.select_save_data.setText(_translate("MainWindow", "Select Save Data"))
        self.save_data.setText(_translate("MainWindow", "Save Data"))
        self.get_data.setText(_translate("MainWindow", "Run Query"))

# Include this to register icons
import show_data_rc
