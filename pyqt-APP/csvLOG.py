import csv
import numpy as np


class CSVLogger:
    def __init__(self, filename: str) -> None:
        self.filename = filename
        self.csv_file = open("./log/"+self.filename, mode='a+t', newline='')
        self.writer = csv.writer(self.csv_file, lineterminator='\n')
        self.writer.writerow(['time','resitance','differential'])

    def addline(self, arr):
        try:
            self.writer = csv.writer(self.csv_file, lineterminator='\n')
            self.writer.writerow(arr)
        except:
            print("Error: can't write csv2.")
            return 0


# class CSVLogger:
#     def __init__(self, filename: str) -> None:
#         self.filename = filename

#     def addline(self, arr):
#         return 0