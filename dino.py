import serial
import pyautogui
import numpy as np

ser = serial.Serial('COM3', 9600) 
i=1
bib=np.zeros(2)
while True:
    val_arduino = ser.readline()
    val_arduino_disp=int(val_arduino.decode('utf-8').strip())
    # bib[0]=bib[1]
    # bib[1]=val_arduino_disp
    # sab=bib[1]-bib[0]            

    if(val_arduino_disp>=110):
        pyautogui.keyDown('space') 
    elif(val_arduino_disp<=80):
        pyautogui.keyUp('space')
    

ser.close()