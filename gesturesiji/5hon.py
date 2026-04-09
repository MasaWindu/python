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
    log_writer.writerow(["ElapsedTime", "Thumb", "Index", "Middle", "Ring", "Pinky", 
                         "Thumb_Derivative", "Index_Derivative", "Middle_Derivative", 
                         "Ring_Derivative", "Pinky_Derivative", "Action"])  # 5つの抵抗値と微分値、指示用のヘッダー

# プログラム開始時刻を記録
start_time = time.time()

# グローバル変数の初期化
action_index = 0  # 指示の番号を0から始める
last_action_time = time.time()  # 指示の最初の時間を現在時刻で初期化
action_interval = 15  # 指示を更新する間隔（秒）
csv_action = "0"  # 初期値を0に設定

# PyQtGraphのセットアップ
app = QtWidgets.QApplication([])
main_widget = QtWidgets.QWidget()
main_layout = QtWidgets.QGridLayout()
main_widget.setLayout(main_layout)

win = pg.GraphicsLayoutWidget()
main_layout.addWidget(win, 0, 0, 1, 2)

# 指ごとのプロットを作成（抵抗値と微分値）
plots_resistance = []
curves_resistance = []
plots_derivative = []
curves_derivative = []
titles = ["親指", "人差し指", "中指", "薬指", "小指"]  # 5本の指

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

# 指示を表示するラベル
action_label = QtWidgets.QLabel("指示: 待機中")
action_label.setAlignment(QtCore.Qt.AlignCenter)
action_label.setStyleSheet("font-size: 20px; font-weight: bold;")
main_layout.addWidget(action_label, 1, 2)  # グラフの右側に指示ラベルを追加

# データ保存用リスト
finger_data = [[], [], [], [], []]  # 親指、人差し指、中指、薬指、小指のデータ保存用リスト
finger_derivative = [[], [], [], [], []]  # 各指の微分値を保存するリスト
max_data_length = 100

# 指示を15秒ごとに更新する関数
def update_action():
    global current_action, csv_action, last_action_time, action_index
    elapsed_time = time.time() - last_action_time

    # 指示の更新
    if elapsed_time >= action_interval:
        current_action = str(action_index)  # UI用の指示
        csv_action = str(action_index)  # CSV用の指示
        last_action_time = time.time()  # 最後の指示の時間を更新

        action_label.setText(f"指示: {current_action}")  # ラベルに指示を表示
        print(f"新しい指示: {current_action}")

        # 指示を次に進める（0, 1, 2, 3, 4, 5の順でループ）
        action_index = (action_index + 1) % 11  # 6になったら再び0に戻る

# シリアルデータを読み込む関数
def read_serial_data():
    global csv_action  # グローバル変数として宣言

    while True:
        line = ser.readline().decode('latin1').strip()
        if line:
            values = list(map(float, line.split(',')))
            elapsed_time = time.time() - start_time  # 開始からの経過秒数を計算

            # データ保存
            for i in range(5):  # 5本の指に対応
                if finger_data[i]:
                    derivative = values[i] - finger_data[i][-1]  # 微分値を計算
                else:
                    derivative = 0  # 最初のデータは微分値を0に設定

                finger_data[i].append(values[i])
                finger_derivative[i].append(derivative)

            # CSVへの記録内容を決定
            current_time = time.time()
            if current_time - last_action_time < 2 or (current_time - last_action_time) > (action_interval - 2):
                record_action = "waiting"
            else:
                record_action = csv_action

            # CSVに書き込む
            with open(log_file_path, mode='a', newline='') as log_file:
                log_writer = csv.writer(log_file)
                log_writer.writerow([elapsed_time] + values[:5] + 
                                    [finger_derivative[0][-1], finger_derivative[1][-1], 
                                     finger_derivative[2][-1], finger_derivative[3][-1], 
                                     finger_derivative[4][-1], record_action])  # 5つの抵抗値、微分値、指示を書き込む

            # データの長さ制限
            for i in range(5):  # 5本の指に対応
                if len(finger_data[i]) > max_data_length:
                    finger_data[i] = finger_data[i][-max_data_length:]
                if len(finger_derivative[i]) > max_data_length:
                    finger_derivative[i] = finger_derivative[i][-max_data_length:]

        time.sleep(0.01)

# プロットを更新する関数
def update_plot():
    for i in range(5):  # 5本の指に対応
        if finger_data[i]:
            curves_resistance[i].setData(finger_data[i])  # 抵抗値をプロット
        if finger_derivative[i]:
            curves_derivative[i].setData(finger_derivative[i])  # 微分値をプロット

# 指示の更新をタイマーで設定
action_timer = QtCore.QTimer()
action_timer.timeout.connect(update_action)
action_timer.start(1000)  # 1秒ごとに指示をチェック

# スレッドでシリアルデータ読み込みを開始
thread = threading.Thread(target=read_serial_data)
thread.daemon = True
thread.start()

# タイマーで定期的にプロットを更新
plot_timer = QtCore.QTimer()
plot_timer.timeout.connect(update_plot)
plot_timer.start(50)

main_widget.setWindowTitle('各指の抵抗値と微分値データ')
main_widget.resize(1200, 800)
main_widget.show()
sys.exit(app.exec_())
