from PyQt5.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout
from satatic_data import SataticData
import numpy as np
import pyqtgraph as pg
from pyqtgraph.Qt import QtCore
import csvLOG
from PyQt5.QtCore import QThread
import datetime
import time
import serial

class SensorUpdater(QThread):
    def __init__(self, _EW):
        super(SensorUpdater, self).__init__()
        self.EW = _EW

    def run(self):
        while True:
            self.EW.sensor_update()

class GraphPlotter(QWidget):
    BUFFER_SIZE = SataticData.BUFFER_SIZE
    PORT = SataticData.PORT
    RATE = SataticData.RATE
    LOG_FILE = SataticData.LOG_FILE
    strTime=0
    data = np.array([0, 0])

    def __init__(self):
        super().__init__()
        self.arduinoData = self.connect_serial(can_exit=True)
        self.setStyleSheet("""
            background-color: white;
            padding: 10px;
            border: 2px solid black;
            border-radius: 15px;
        """)

        layoutBoxV = QVBoxLayout(self)
        layoutBoxH = QHBoxLayout()
        layoutBoxV.addLayout(layoutBoxH)
        self.canvas_widget = QWidget()
        self.canvas_widget.setStyleSheet("""
            border: 0px;
            padding: 0px;
        """)
        layoutBoxH.addWidget(self.canvas_widget)
        canvas = QVBoxLayout()
        self.canvas_widget.setLayout(canvas)

        self.graph_canvas = pg.GraphicsLayoutWidget()
        self.graph_canvas.setBackground("#ffffff")
        canvas.addWidget(self.graph_canvas)

        axis_w = 60
        self.axis1Size = pg.AxisItem(orientation='left')
        self.axis1Size.setWidth(axis_w)
        self.axis2Size = pg.AxisItem(orientation='left')
        self.axis2Size.setWidth(axis_w)

        self.plot1 = self.graph_canvas.addPlot(axisItems={'left': self.axis1Size})
        self.plot1.setXRange(-4,0)
        self.plot1.setYRange(0,10)
        self.plot1.showGrid(x=True, y=True, alpha=1)
        self.graph_canvas.ci.layout.setRowStretchFactor(0, 10000)
        raw_y_axis = self.plot1.getAxis('left')
        raw_y_axis.setTickSpacing(major=1, minor=0.5)

        self.graph_canvas.nextRow()

        self.plot2 = self.graph_canvas.addPlot(axisItems={'left': self.axis2Size})
        self.plot2.setXRange(-4,0)
        self.plot2.setYRange(-30000,30000)
        self.plot2.showGrid(x=True, y=True, alpha=1)
        self.graph_canvas.ci.layout.setRowStretchFactor(1, 10000)
        norm_y_axis = self.plot2.getAxis('left')
        norm_y_axis.setTickSpacing(major=10000, minor=1000)

        self.graph_canvas.nextRow()

        red_pen = pg.mkPen((254,55,95), width=5)
        green_pen = pg.mkPen((46,209,88), width=5)
        blue_pen = pg.mkPen((93,92,230), width=5)

        self.pl1 = self.plot1.plot(pen=red_pen, name="Data1")
        self.pl2 = self.plot2.plot(pen=green_pen, name="Data2")
        
        self.data=[0,0]
        self.numPoints = 1000
        self.x = np.zeros(self.BUFFER_SIZE)
        self.xplot = np.zeros(self.BUFFER_SIZE)
        self.Data1 = np.zeros(self.BUFFER_SIZE)
        self.Data2 = np.zeros(self.BUFFER_SIZE)
        
        self.plotting_timer = QtCore.QTimer()
        self.plotting_timer.timeout.connect(self.plotting_update)
        self.plotting_timer.start()

        self.csv = csvLOG.CSVLogger(self.LOG_FILE)

        self.sensor_update_thread = SensorUpdater(_EW=self)
        self.sensor_update_thread.start()

    def sensor_update(self):
        try:
            try:
                arduinoString = self.arduinoData.readline()
                str_value = arduinoString.decode("utf-8")
                str_values =  str_value.split(',')
                # self.data = [int(x) for x in str_values]
                self.data = []
                for x in str_values:
                    try:
                        _x = float(x)
                    except:
                        _x = 0
                    self.data.append(_x)
                try:
                    self.currenttime=time.time()
                    self.strTime=datetime.datetime.fromtimestamp(self.currenttime)
                    self.x = np.append(self.x[1:], self.currenttime)
                    self.xplot = self.x - self.x[self.BUFFER_SIZE-1]
                    self.Data1 = np.append(self.Data1[1:], self.data[0]/1000000.0)
                    self.Data2 = np.append(self.Data2[1:], self.data[1])
                    
                    self.save_2_csv()
                    return
                except ValueError as e:
                    None

            except AttributeError as e:
                self.data = np.array([0, 0])
                time.sleep(1)
                self.arduinoData = self.connect_serial()

        except KeyboardInterrupt:
            print("Ctrl+C")
            exit(0)

        return

    def connect_serial(self, can_exit=False):
        try:
            arduinoData = serial.Serial(self.PORT, self.RATE)
            print(f"port connected in {self.PORT}")
            return arduinoData
        except:
            if can_exit:
                print("Error: PORT NOT FOUND, but working.")
                print(f"We are waiting for connecting to {self.PORT}")
            return 0
        
    def plotting_update(self):
        try:
            self.pl1.setData(self.xplot,self.Data1)
            self.pl2.setData(self.xplot,self.Data2)

        except Exception as e:
            None

    def save_2_csv(self):
        try:
            self.csv.addline([self.strTime,self.data[0],self.data[1]])
        except:
            print("Error: can't write csv.")
            return 0
        