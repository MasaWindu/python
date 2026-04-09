import serial
import pyautogui

ser = serial.Serial('COM3', 9600) 

while True:
    val_arduino = ser.readline()
    val_arduino_disp=val_arduino.decode('utf-8').strip()

    if(val_arduino_disp>=150):
        pyautogui.keyDown('space')
    elif(val_arduino_disp<=50):
        pyautogui.keyUp('space')
    
    print(val_arduino_disp)

ser.close()