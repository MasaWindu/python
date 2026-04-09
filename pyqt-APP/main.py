import sys
from Software import Software
from PyQt5.QtWidgets import QApplication

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mainWin = Software()
    mainWin.show()
    sys.exit(app.exec_())