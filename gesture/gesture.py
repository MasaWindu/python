import serial
import csv
import threading
import keyboard
import datetime
import time

# COMポートとボーレートの設定
COM_PORT = 'COM3'
BAUD_RATE = 9600

# キーボード入力のグローバル変数
keyboard_input = 0

# 現在の日付と時刻を取得してファイル名を作成
now = datetime.datetime.now()
filename = f"gesture_{now.strftime('%y%m%d_%H%M')}.csv"

# シリアルポートをバッファリングなしでオープン
ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=0.01, write_timeout=0)

# キーボード入力を監視する関数
def monitor_keyboard():
    global keyboard_input
    while True:
        # キー入力を監視
        if keyboard.is_pressed('1'):
            keyboard_input = 1
        elif keyboard.is_pressed('2'):
            keyboard_input = 2
        elif keyboard.is_pressed('3'):
            keyboard_input = 3
        else:
            keyboard_input = 0
        time.sleep(0.01)  # 短い待機時間で読み取り頻度を上げる

# Arduinoからデータを読み取り、CSVに記録する関数
def read_from_arduino():
    global keyboard_input

    # CSVファイルをオープン
    with open(filename, mode='w', newline='', buffering=1) as file:
        writer = csv.writer(file)
        # ヘッダーを書き込み
        writer.writerow(['Keyboard Input', 'Resistance', 'Derivative'])

        while True:
            # シリアルポートからデータを即時読み取り
            if ser.in_waiting > 0:
                data = ser.readline().decode('utf-8', errors='ignore').strip()
                if data:
                    # データを分割
                    try:
                        resistance, derivative = data.split(',')
                        # キーボード入力と合わせてCSVに書き込み
                        row = [keyboard_input, resistance, derivative]
                        writer.writerow(row)
                    except ValueError:
                        # データが正しく分割できない場合は無視
                        pass

# キーボード監視スレッドを開始
keyboard_thread = threading.Thread(target=monitor_keyboard, daemon=True)
keyboard_thread.start()

# Arduinoからのデータ読み取りと記録を開始
read_from_arduino()
