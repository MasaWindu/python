from PyQt5.QtWidgets import QTextEdit, QWidget, QHBoxLayout
from PyQt5.QtGui import QTextCursor, QTextBlockFormat
import numpy as np
from PyQt5.QtCore import Qt

class LogDisplayWidget(QWidget):
    def __init__(self) :        
        super().__init__()

        canvas = QHBoxLayout(self)
        self.log_area = QTextEdit()
        self.log_area.setStyleSheet("background-color: #ffffff; font-size:10pt;")
        self.log_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.log_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.log_area.setLineWrapMode(QTextEdit.NoWrap)
        canvas.addWidget(self.log_area,stretch=1)

        self.log_length=100
        self.time_data = np.zeros(2)
        self.time_log = np.zeros(self.log_length)
        self.left_log = np.zeros(self.log_length)
        self.right_log = np.zeros(self.log_length)

        self.setStyleSheet("""
            QTextEdit {
                border: 2px solid gray;
                border-radius: 20px;
            }
        """)

    def getting_Log(self, _time, left, right):
        try:
            self.time_data = _time.split(" ")
            self.time_log = np.append(self.time_log[1:], self.time_data[1])
            self.left_log = np.append(self.left_log[1:], left)
            self.right_log = np.append(self.right_log[1:], right)
            self.log_area.clear()
            for n in range(0,self.log_length,1):
                self.log_area.append(str(self.time_log[n])+",\t"+str("{:.3f}".format(self.left_log[n]))+"    "+",\t"+str(int(self.right_log[n])))
        except:
            None