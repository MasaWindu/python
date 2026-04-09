import sys
import serial
import time
import threading
import csv
import os
from datetime import datetime
from PyQt5 import QtWidgets, QtCore
import pyqtgraph as pg

# Set the default style for the graph (background: white, foreground: black)
pg.setConfigOption('background', 'w')
pg.setConfigOption('foreground', 'k')

# Set the COM port and baud rate
port = 'COM3'
baudrate = 57600

# Open serial communication
ser = serial.Serial(port, baudrate, timeout=1)

# Set up the log file
log_folder = "log"
if not os.path.exists(log_folder):
    os.makedirs(log_folder)
current_time_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
log_file_path = os.path.join(log_folder, f"{current_time_str}.csv")

# Open the CSV file and write the header
with open(log_file_path, mode='w', newline='') as log_file:
    log_writer = csv.writer(log_file)
    log_writer.writerow(["Timestamp", "Resistance"])

# Set up PyQtGraph
app = QtWidgets.QApplication([])
main_widget = QtWidgets.QWidget()
main_layout = QtWidgets.QGridLayout()
main_widget.setLayout(main_layout)

win = pg.GraphicsLayoutWidget()
main_layout.addWidget(win, 0, 0, 1, 2)  # Add the graph to the main layout

# Set up the graph for resistance values
plot1 = win.addPlot(title="抵抗値")
curve1 = plot1.plot(pen=pg.mkPen(color='b', width=2))
plot1.showGrid(x=True, y=True)

resistance_data = []
max_data_length = 100

def read_serial_data():
    global resistance_data
    while True:
        line = ser.readline().decode('latin1').strip()
        if line:
            values = list(map(float, line.split(',')))
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            resistance_data.append(values[0])

            # Log data to the CSV file
            with open(log_file_path, mode='a', newline='') as log_file:
                log_writer = csv.writer(log_file)
                log_writer.writerow([timestamp, values[0]])

            if len(resistance_data) > max_data_length:
                resistance_data = resistance_data[-max_data_length:]
        time.sleep(0.01)

def update_plot():
    if resistance_data:
        curve1.setData(resistance_data)

thread = threading.Thread(target=read_serial_data)
thread.daemon = True
thread.start()

timer = QtCore.QTimer()
timer.timeout.connect(update_plot)
timer.start(50)

main_widget.setWindowTitle('MagElePaint')
main_widget.resize(1200, 600)
main_widget.show()
sys.exit(app.exec_())
