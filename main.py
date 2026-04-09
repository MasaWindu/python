import sys
import pyqtgraph as pg
from pyqtgraph.Qt import QtCore
import numpy as np
from graph import AccSensorApp
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter, QPen
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mainWin = AccSensorApp()
    mainWin.show()
    sys.exit(app.exec_())