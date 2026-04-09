from PyQt5.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QCheckBox, QTextEdit, QGridLayout, QGraphicsDropShadowEffect
from pyqtgraph.Qt import QtCore
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QPixmap

from satatic_data import CustomColor
from LogDisplay import LogDisplayWidget
from graph_plot import GraphPlotter

class SAILOGO(QWidget):
    def __init__(self):
        super().__init__()
        
        canvas = QVBoxLayout(self)
        canvas.setAlignment(Qt.AlignVCenter | Qt.AlignHCenter)

        self.img_box = QLabel(self)
        self.img = QPixmap(".\\img\\SAI_Logo.png")
        self.img_box.setPixmap(self.img.scaledToHeight(int(self.height()*0.2),Qt.SmoothTransformation))
        canvas.addWidget(self.img_box)
        self.key_checkBox=False

class RightSection(QWidget):
    def __init__(self):
        super().__init__()
        
        canvas = QVBoxLayout(self)
 
        self.setStyleSheet(f"""
            QWidget{{
                font-family: Arial;
                background-color: {CustomColor.Clear};
            }}
            QLabel{{
                font-weight: bold;
                font-size: 12pt;
                color: black;
                border-bottom: 4px solid {CustomColor.Label_Underline};
                padding-bottom: 1px;
                height: 40px;
                background-color: {CustomColor.Clear};
            }}
            QPushButton{{
                font-size: 10pt;
                background-color: {CustomColor.Button_BG};
                padding: 8px;
                border: 1px solid {CustomColor.Clear};
                border-radius: 16px;
                margin-left: 8px;
                margin-right: 8px;
            }}
            QPushButton:hover{{
                background-color: #89fff1;
            }}
            QPushButton:pressed{{
                background-color: #93CFC8;
            }}
            QCheckBox{{
                font-size: 10pt;
                margin-left: 8px;
                margin-right: 8px;
            }}""")

        self.log_display_widget = LogDisplayWidget()
        canvas.addWidget(self.log_display_widget,stretch=4)

        self.logo_widget = SAILOGO()
        canvas.addWidget(self.logo_widget,stretch=1)
      
class Software(QMainWindow):
    def __init__(self, parent=None):
        super(Software, self).__init__(parent)
        self.setGeometry(10, 10, 1600, 1000)
        self.setWindowTitle("ClickEar System")
        self.setWindowIcon(QIcon(".\\img\\SAI_Logo.png"))

        main_layout = QHBoxLayout()
        
        self.plotting_widget = GraphPlotter()
        main_layout.addWidget(self.plotting_widget,stretch=4)

        self.right_section = RightSection()
        main_layout.addWidget(self.right_section,stretch=1)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        central_widget.setStyleSheet(f"background-color: {CustomColor.UI_Background};")
        self.setCentralWidget(central_widget)
        
        central_widget.show()
        self.showMaximized()

        self.system_timer = QtCore.QTimer()
        self.system_timer.timeout.connect(self.systemLoop)
        self.system_timer.start(10)

        self.count=0

    def systemLoop(self):
        self.right_section.logo_widget.img_box.setPixmap(self.right_section.logo_widget.img.scaledToHeight(int(self.height()*0.2),Qt.SmoothTransformation))
        self.right_section.log_display_widget.getting_Log(_time=str(self.plotting_widget.strTime), left=self.plotting_widget.Data1[-1], right=self.plotting_widget.Data2[-1])
        self.plotting_widget.canvas_widget.resize(int((self.width()-self.right_section.width()-30)*0.95),int((self.height()-30)*0.95))

    def closeEvent(self, event):
        print("Window is being closed properly.")
        event.accept()