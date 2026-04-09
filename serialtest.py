import serial

ser = serial.Serial('COM3', 9600) 
while True:
    val_arduino = ser.readline()
    val_arduino_disp=val_arduino.strip().decode('UTF-8')
    print(val_arduino_disp)
    

ser.close()