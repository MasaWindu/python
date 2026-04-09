from PyQt5.QtGui import QColor
import datetime

class SataticData:
    BUFFER_SIZE = 128
    PORT = "COM3"
    RATE = 57600
    date = datetime.datetime.now()
    LOG_FILE = "log-" + str(date.year) + "-" + str(date.month) + "-" + str(date.day) + "-" + str(date.hour) + "-" + str(date.minute) + "-" + str(date.second) + ".csv"

class CustomColor:
    UI_Background = """qlineargradient(
                        spread:pad, x1:0, y1:0, x2:1, y2:1,
                        stop:0 #DBF4FF, stop:1 #DBFFF2
                        )"""
    Label_Underline ="""qlineargradient(
                        spread:pad, x1:0, y1:0, x2:1, y2:1,
                        stop:0 #23E8CC, stop:1 #23C4E8
                        )"""
    Clear = "rgba(0,0,0,0)"
    Button_BG = """qlineargradient(
                        spread:pad, x1:0, y1:0, x2:1, y2:1,
                        stop:0 #e3efee, stop:1 #dbe1e0
                        )"""
    Button_shadow = QColor(28, 141, 150, 80)