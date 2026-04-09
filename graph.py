import numpy as np
from PyQt5.QtCore import QThread
from PyQt5.QtWidgets import (
    QMainWindow,
    QVBoxLayout,
    QWidget,
    QHBoxLayout,
    QVBoxLayout
)
import pyqtgraph as pg
from pyqtgraph.Qt import QtCore

import serial
import threading


data = None

class AccUpdater(QThread):
    def __init__(self, _acc):
        super(AccUpdater, self).__init__()
        self.acc = _acc

    def run(self):
        # ここでバックグラウンドで実行したい処理を行います
        while True:
            self.acc.sensor_update()


class AccSensorPlotter(QWidget):
    BUFFER_SIZE = 128
    PORT = "COM3"
    LOG_FILE = "log.csv"
    DATA_PER_SEC = 120
    DATA_NUM = 6

    def __init__(self):
        super().__init__()

        self.ser = self.serial_manager(can_exit=True)
        layout = QVBoxLayout(self)

        self.graph_layout = pg.GraphicsLayoutWidget()
        self.graph_layout.setBackground("#FFFFFF00")
        layout.addWidget(self.graph_layout)

        self.p1 = self.graph_layout.addPlot(title="acc1 x")
        self.x_axis = self.p1.getAxis("bottom")
        self.x_axis.setLabel(text="time (8ms/マス)", color=(0, 0, 0))
        self.y_axis = self.p1.getAxis("left")
        self.y_axis.setLabel(text="angular velocity (deg/s)", color=(0, 0, 0))
        self.p1c = self.p1.plot(pen="y")

        self.plotting_timer = QtCore.QTimer()
        self.plotting_timer.timeout.connect(self.plotting_update)
        self.plotting_timer.start()

        self.c1 = np.zeros(self.BUFFER_SIZE)
        self.data_old = np.zeros((self.BUFFER_SIZE, self.DATA_NUM))
        self.alpha = 0.05

        # マルチスレッド処理用
        self.worker_thread = AccUpdater(_acc=self)
        # self.worker_thread = acc_calculator.AccListUpdater(_acc=self)
        self.worker_thread.start()




    def serial_manager(self, can_exit=False):
        try:
            ser = serial.Serial('COM3', 9600)
            return ser
        except:
            return 0
    
    def sensor_update(self):
        try:
            val_arduino = self.ser.readline()
            value=val_arduino.strip().decode('utf-8')
            self.c1 = value
            print(value)


            return
        
        except:
            return 0
    
    def plotting_update(self):
        try:
            self.pc1c.setData(y=self.c1)
        except:
            return 0

class AccSensorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 1600, 1000)
        self.setWindowTitle("センサプロッティングと機械学習管理")
        self.plotting_widget = AccSensorPlotter()
        self.plotting_widget.setGeometry(200,0,self.width()-200,self.height())
        
        main_layout = QHBoxLayout()
        main_layout.addWidget(self.plotting_widget, 4) 
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

        self.showMaximized()

