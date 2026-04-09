import sys
import serial
import time
import threading
import numpy as np
from PyQt5 import QtWidgets, QtCore
import pyqtgraph as pg

# COMポートとボーレートを設定
port = 'COM3'
baudrate = 9600

# シリアル通信を開く
ser = serial.Serial(port, baudrate, timeout=1)

# PyQtGraphのセットアップ
app = QtWidgets.QApplication([])
app.setStyleSheet("QWidget { background-color: white; }")  # 全体の背景を白に設定
win = pg.GraphicsLayoutWidget(show=True, title="リアルタイムデータプロット")
win.resize(1000, 600)
win.setWindowTitle('リアルタイムデータプロット')

# グラフレイアウトの設定
plot1 = win.addPlot(title="リアルタイムデータ")
plot1.getViewBox().setBackgroundColor('w')  # 背景を白に設定
curve1 = plot1.plot(pen=pg.mkPen(color='b', width=2))  # 青色の線
plot1.showGrid(x=True, y=True)

# # 新しいプロットウィジェットを作成して追加
# win.nextRow()
# plot2 = win.addPlot(title="フーリエ変換スペクトル")
# plot2.getViewBox().setBackgroundColor('w')  # 背景を白に設定
# curve2 = plot2.plot(pen=pg.mkPen(color='r', width=2))  # 赤色の線
# plot2.showGrid(x=True, y=True)
# plot2.setLabel('bottom', 'Frequency (Hz)')  # x軸のラベルを設定

# データ保存用リスト
data = []
time_data = []
spectrum_data = []
start_time = time.time()
lock = threading.Lock()

# データ取得用スレッド
def read_serial():
    global data, time_data
    while True:
        if ser.in_waiting > 0:
            line = ser.readline()  # バイト列として読み込む
            try:
                value = float(line.strip())
                current_time = time.time() - start_time
                with lock:
                    data.append(value)
                    time_data.append(current_time)
                    # 古いデータを削除（表示するデータの長さを制限）
                    if len(data) > 100:
                        data = data[-100:]
                        time_data = time_data[-100:]
            except ValueError:
                pass

# フーリエ変換用スレッド
def compute_fft():
    global data, spectrum_data
    while True:
        time.sleep(0.5)  # 500msごとに更新
        with lock:
            if len(data) > 1:
                spectrum = np.fft.fft(data)
                spectrum_data = np.abs(spectrum[:len(spectrum) // 2])
                sample_interval = (time_data[1] - time_data[0] if len(time_data) > 1 else 1)
                freqs = np.fft.fftfreq(len(data), d=sample_interval)
                freqs = freqs[:len(freqs) // 2]
                curve2.setData(freqs, spectrum_data)

# スレッドの開始
thread1 = threading.Thread(target=read_serial, daemon=True)
thread1.start()

thread2 = threading.Thread(target=compute_fft, daemon=True)
thread2.start()

# タイマーの設定
timer = QtCore.QTimer()
timer.setInterval(10)  # 50msごとに更新

def update():
    with lock:
        curve1.setData(time_data, data)

timer.timeout.connect(update)
timer.start()

# PyQtGraphのアプリケーションを開始
if __name__ == '__main__':
    QtWidgets.QApplication.instance().exec_()

# シリアル通信を閉じる
ser.close()
