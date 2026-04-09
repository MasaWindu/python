import serial
import csv
import time

ser = serial.Serial('COM5', 9600)  # ← ポートは環境に合わせて
time.sleep(2)

with open('a0_log.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Timestamp', 'A0_Value'])

    try:
        while True:
            line = ser.readline().decode('utf-8').strip()
            if line.isdigit():
                value = int(line)
                timestamp = time.time()
                writer.writerow([timestamp, value])
                print(timestamp, value)
    except KeyboardInterrupt:
        print("終了します")
        ser.close()
