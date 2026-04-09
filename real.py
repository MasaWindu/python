from pyqtgraph.Qt import QtWidgets, QtCore
import matplotlib.cm as cm
import matplotlib as mpl
import pyqtgraph as pg
import numpy as np
import serial

app =  QtWidgets.QApplication([])
#mw = QtWidgets.QMainWindow()
#mw.resize(800,800)

win = pg.GraphicsLayoutWidget(show=True, title="Basic plotting examples")
win.resize(1000,600)
win.setWindowTitle('pyqtgraph example: Plotting')

# Enable antialiasing for prettier plots
pg.setConfigOptions(antialias=True)

p = win.addPlot(title="real-time line plot")
p.setRange(yRange = (0, 2000), padding = 0)
curve = p.plot(pen='y') # 引数penで線の色や描画方法を指定

# foがスイープするサイン波のプロット
fps = 60
n_samples = 100
fo = 1
data = np.zeros(n_samples)

iter = 0



# シリアル通信
ser = serial.Serial("COM3", 9600, timeout=1)


def get_data():
    global data, ser,iter,n_samples
    if ser.in_waiting:
        # Arduinoからデータ受信
        # データ取得時には何かとエラーが出るので簡単に例外処理
        try:
             val_arduino = ser.readline()
             data[iter%n_samples]=val_arduino.strip().decode('utf-8')
             if(data[iter%n_samples]>=110):
                pyautogui.keyDown('space') 
             elif(data[iter%n_samples]<=80):
                pyautogui.keyUp('space')
        except:
            pass

def update():
    global curve, data, iter, fps, fo, n_samples
    
    fo = 0.1 + iter / n_samples
    t = (1.0 / fps) * iter
    idx = iter % n_samples
    
    #print(iter, t, data[idx])
    pos = idx + 1 if idx < n_samples else 0
    curve.setData(np.r_[data[pos:n_samples], data[0:pos]])
    iter += 1

# 50msごとにデータ受信
timer1 = QtCore.QTimer()
timer1.timeout.connect(get_data)
timer1.setInterval(50)
timer1.start()

# 100msごとにヒートマップ更新  
timer2 = QtCore.QTimer()
timer2.timeout.connect(update)
timer2.setInterval(100)
timer2.start()

if __name__ == '__main__':
    import sys
    if (sys.flags.interactive != 1) or not hasattr(QtCore, 'PYQT_VERSION'):
        QtWidgets.QApplication.instance().exec_()