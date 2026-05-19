import sys
from PyQt6.QtWidgets import QApplication
from gui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(open("gui/styles.qss").read())
    window = MainWindow()
    window.resize(1000, 700)
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
