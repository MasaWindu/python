
import numpy as np

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore

import serial
import threading

 

data = None

app = pg.mkQApp("Plotting Example")
#mw = QtWidgets.QMainWindow()
#mw.resize(800,800)

win = pg.GraphicsLayoutWidget(show=True, title="Basic plotting examples")
win.resize(1000,600)
win.setWindowTitle('pyqtgraph example: Plotting')

# Enable antialiasing for prettier plots
pg.setConfigOptions(antialias=True)

p1 = win.addPlot(title="Updating plot")
curve = p1.plot(pen='y')

def serial_manager():
    global data
    ser = serial.Serial('COM3', 9600)
    while True:
        val_arduino = ser.readline()
        data=val_arduino.strip().decode('utf-8')
        print(data)
    ser.close()

    
def update():
        global curve, data, p1
        curve.setData(data)
    
timer = QtCore.QTimer()
timer.timeout.connect(update)
timer.start(50)

if __name__ == '__main__':
    thread2 = threading.Thread(target=update)
    thread1 = threading.Thread(target=serial_manager)
    thread1.start()
    thread2.start()

