import sys
import serial
import time
import threading
import numpy as np
import csv
import os
from datetime import datetime
from PyQt5 import QtWidgets, QtCore
import pyqtgraph as pg
import pandas as pd

# グラフ全体のデフォルトスタイルを設定
pg.setConfigOption('background', 'w')
pg.setConfigOption('foreground', 'k')

# COMポートとボーレートを設定
port = 'COM3'
baudrate = 57600

# シリアル通信を開く
ser = serial.Serial(port, baudrate, timeout=1)

# ログファイルの設定
log_folder = "log"
if not os.path.exists(log_folder):
    os.makedirs(log_folder)
current_time_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
log_file_path = os.path.join(log_folder, f"{current_time_str}.csv")

# CSVファイルを開き、ヘッダーを書き込む
with open(log_file_path, mode='w', newline='') as log_file:
    log_writer = csv.writer(log_file)
    log_writer.writerow(["Elapsed Time (s)", "Index", "Middle", "Ring", "Pinky", 
                         "Index_Derivative", "Middle_Derivative", "Ring_Derivative", "Pinky_Derivative", 
                         "Index_Prediction", "Middle_Prediction", "Ring_Prediction", "Pinky_Prediction"])

# プログラム開始時刻を記録
start_time = time.time()

# キャリブレーションのデータを保存するためのリスト（各指ごと）
calibration_data = {
    "Index": [],
    "Middle": [],
    "Ring": [],
    "Pinky": []
}

# キャリブレーション時間（秒）
calibration_duration = 10  # 10秒間のキャリブレーション

# キャリブレーション中かどうかのフラグ
is_calibrating = False

# PyQtGraphのセットアップ
app = QtWidgets.QApplication([])
main_widget = QtWidgets.QWidget()
main_layout = QtWidgets.QGridLayout()
main_widget.setLayout(main_layout)

win = pg.GraphicsLayoutWidget()
main_layout.addWidget(win, 0, 0, 1, 2)

# 各指の判別結果を表示するラベルを追加
label_index = QtWidgets.QLabel("人差し指: 判別待ち")
label_middle = QtWidgets.QLabel("中指: 判別待ち")
label_ring = QtWidgets.QLabel("薬指: 判別待ち")
label_pinky = QtWidgets.QLabel("小指: 判別待ち")
main_layout.addWidget(label_index, 1, 0)
main_layout.addWidget(label_middle, 1, 1)
main_layout.addWidget(label_ring, 2, 0)
main_layout.addWidget(label_pinky, 2, 1)

# キャリブレーションの状態を表示するラベル
label_calibration = QtWidgets.QLabel("キャリブレーション待機中です...")
main_layout.addWidget(label_calibration, 3, 0, 1, 2)

# キャリブレーションを開始するためのボタン
calibration_button = QtWidgets.QPushButton("キャリブレーション開始")
main_layout.addWidget(calibration_button, 4, 0, 1, 2)

# 指ごとのプロットを作成（抵抗値と微分値）
plots_resistance = []
curves_resistance = []
plots_derivative = []
curves_derivative = []
titles = ["人差し指", "中指", "薬指", "小指"]

for i, title in enumerate(titles):
    # 抵抗値のグラフ
    plot_resistance = win.addPlot(title=f"{title} 抵抗値")
    curve_resistance = plot_resistance.plot(pen=pg.mkPen(color=(i*50, 0, 200), width=2))  # 色を変えて各プロット
    plot_resistance.showGrid(x=True, y=True)
    plots_resistance.append(plot_resistance)
    curves_resistance.append(curve_resistance)

    # 微分値のグラフ
    plot_derivative = win.addPlot(title=f"{title} 微分値")
    curve_derivative = plot_derivative.plot(pen=pg.mkPen(color=(i*50, 200, 0), width=2))  # 別の色で微分値
    plot_derivative.showGrid(x=True, y=True)
    plots_derivative.append(plot_derivative)
    curves_derivative.append(curve_derivative)

    if i % 2 == 1:  # 2列目に配置するために次の行に進む
        win.nextRow()

# データ保存用リスト
finger_data = [[], [], [], []]  # 人差し指、中指、薬指、小指のデータ保存用リスト
finger_derivative = [[], [], [], []]  # 各指の微分値を保存するリスト
max_data_length = 100

# キャリブレーション終了後のしきい値
thresholds = {}

# キャリブレーションを開始する関数
def start_calibration():
    global is_calibrating, calibration_start_time
    calibration_start_time = time.time()
    is_calibrating = True
    label_calibration.setText("キャリブレーション中...10秒間データを取得しています。")
    # キャリブレーションボタンを無効化
    calibration_button.setEnabled(False)

# ボタンが押されたらキャリブレーションを開始
calibration_button.clicked.connect(start_calibration)

# シリアルデータを読み込む関数
def read_serial_data():
    global is_calibrating, thresholds
    while True:
        line = ser.readline().decode('latin1').strip()
        if line:
            values = list(map(float, line.split(',')))
            elapsed_time = time.time() - start_time  # 開始からの経過秒数を計算

            # データ保存
            for i in range(4):
                if finger_data[i]:
                    derivative = values[i] - finger_data[i][-1]  # 微分値を計算
                else:
                    derivative = 0  # 最初のデータは微分値を0に設定

                finger_data[i].append(values[i])
                finger_derivative[i].append(derivative)

            if is_calibrating:
                # キャリブレーションデータを保存
                calibration_data["Index"].append(values[0])
                calibration_data["Middle"].append(values[1])
                calibration_data["Ring"].append(values[2])
                calibration_data["Pinky"].append(values[3])

                # キャリブレーション終了チェック
                if time.time() - calibration_start_time > calibration_duration:
                    # 各指のしきい値を計算（最大値と最小値の中間をしきい値とする）
                    thresholds = {
                        "Index": (max(calibration_data["Index"]) + min(calibration_data["Index"])) / 2,
                        "Middle": (max(calibration_data["Middle"]) + min(calibration_data["Middle"])) / 2,
                        "Ring": (max(calibration_data["Ring"]) + min(calibration_data["Ring"])) / 2,
                        "Pinky": (max(calibration_data["Pinky"]) + min(calibration_data["Pinky"])) / 2
                    }

                    # キャリブレーション終了フラグをセット
                    is_calibrating = False
                    label_calibration.setText("キャリブレーションが完了しました！")
                    print("キャリブレーション完了：", thresholds)

            elif thresholds:  # キャリブレーションが完了してしきい値が設定されている場合のみ判別を行う
                # 各指の判別（キャリブレーションで得たしきい値を使用）
                index_prediction = 'mage' if values[0] > thresholds["Index"] else 'nobashi'
                middle_prediction = 'mage' if values[1] > thresholds["Middle"] else 'nobashi'
                ring_prediction = 'mage' if values[2] > thresholds["Ring"] else 'nobashi'
                pinky_prediction = 'mage' if values[3] > thresholds["Pinky"] else 'nobashi'

                # 判別結果の表示（ラベルを更新）
                label_index.setText(f"人差し指: {index_prediction}")
                label_middle.setText(f"中指: {middle_prediction}")
                label_ring.setText(f"薬指: {ring_prediction}")
                label_pinky.setText(f"小指: {pinky_prediction}")

                # CSVに書き込む
                with open(log_file_path, mode='a', newline='') as log_file:
                    log_writer = csv.writer(log_file)
                    log_writer.writerow([elapsed_time] + values[:4] + 
                                        [finger_derivative[0][-1], finger_derivative[1][-1], finger_derivative[2][-1], finger_derivative[3][-1],
                                         index_prediction, middle_prediction, ring_prediction, pinky_prediction])

            # データの長さ制限
            for i in range(4):
                if len(finger_data[i]) > max_data_length:
                    finger_data[i] = finger_data[i][-max_data_length:]
                if len(finger_derivative[i]) > max_data_length:
                    finger_derivative[i] = finger_derivative[i][-max_data_length:]

        time.sleep(0.01)

# プロットを更新する関数
def update_plot():
    for i in range(4):
        if finger_data[i]:
            curves_resistance[i].setData(finger_data[i])  # 抵抗値をプロット
        if finger_derivative[i]:
            curves_derivative[i].setData(finger_derivative[i])  # 微分値をプロット

# スレッドでシリアルデータ読み込みを開始
thread = threading.Thread(target=read_serial_data)
thread.daemon = True
thread.start()

# タイマーで定期的にプロットを更新
timer = QtCore.QTimer()
timer.timeout.connect(update_plot)
timer.start(50)

main_widget.setWindowTitle('各指の抵抗値と微分値データ')
main_widget.resize(1200, 800)
main_widget.show()
sys.exit(app.exec_())