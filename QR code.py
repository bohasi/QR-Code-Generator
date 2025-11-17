import sys
import os
import qrcode
from PyQt5.QtWidgets import QMainWindow, QApplication, QLabel, QLineEdit, QPushButton
from PyQt5.QtGui import QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setFixedSize(400, 170)
        self.setWindowIcon(QIcon("img.png"))
        self.setWindowTitle("QR Generator")
        self.setStyleSheet("background-color: black;")
        self.lab1 = QLabel("please, enter the URL:", self)
        self.lab1.setGeometry(20, 20, 360, 50)
        self.lab1.setStyleSheet("color: white; font-size:18px")
        self.URL_tp = QLineEdit(self)
        self.URL_tp.setGeometry(20, 70, 340, 30)
        self.URL_tp.setStyleSheet("background-color:white;")
        self.but = QPushButton("generate", self)
        self.but.setGeometry(10, 110, 380, 50)
        self.but.setStyleSheet("color: white; font-size:25px")
        self.but.clicked.connect(self.generate_QR_code)

    def generate_QR_code(self):
        url = self.URL_tp.text().strip()

        if not url:
            self.but.setText("Empty URL!")
            return
        downloads = os.path.expanduser("~/Downloads")
        file_path = os.path.join(downloads, "qrcode.png")
        qr = qrcode.make(url)
        qr.save(file_path)
        self.but.setText("Saved in Downloads")
        self.but.setDisabled(True)
        os.system(f"xdg-open '{file_path}'")
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
if __name__ == "__main__":
    main()
