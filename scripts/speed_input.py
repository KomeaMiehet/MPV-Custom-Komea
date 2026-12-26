import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt, QRegularExpression
from PySide6.QtGui import QRegularExpressionValidator

class SpeedDialog(QWidget):
    def __init__(self, mpv_x=None, mpv_y=None, mpv_w=None, mpv_h=None):
        super().__init__()
        self.mpv_x = mpv_x
        self.mpv_y = mpv_y
        self.mpv_w = mpv_w
        self.mpv_h = mpv_h
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Kecepatan MPV')
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)

        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        self.label = QLabel('Masukkan Nilai Kecepatan:\n(Contoh: 1.7 atau -0.3)')
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)

        self.input_field = QLineEdit(self)
        self.input_field.setFocus()

        # Validator Regex untuk membatasi input angka desimal dan tanda minus
        regex = QRegularExpression(r'^-?[0-9]*\.?[0-9]*$')
        validator = QRegularExpressionValidator(regex, self)
        self.input_field.setValidator(validator)

        self.input_field.returnPressed.connect(self.submit_speed)
        layout.addWidget(self.input_field)

        self.btn = QPushButton('Oke deh bro', self)
        self.btn.clicked.connect(self.submit_speed)
        layout.addWidget(self.btn)

        self.setLayout(layout)

        self.adjustSize()
        self.setFixedWidth(self.width())

        # Menghitung titik tengah video secara presisi berdasarkan argumen MPV
        if self.mpv_x is not None and self.mpv_y is not None and self.mpv_w is not None and self.mpv_h is not None:
            center_x = int(self.mpv_x + (self.mpv_w / 2) - (self.width() / 2))
            center_y = int(self.mpv_y + (self.mpv_h / 2) - (self.height() / 2))
            self.move(center_x, center_y)

    def submit_speed(self):
        val = self.input_field.text().strip()
        if val and val != '-' and val != '.':
            print(val)
            sys.stdout.flush()
        self.close()

if __name__ == '__main__':
    app = QApplication(sys.argv)

    mpv_x, mpv_y, mpv_w, mpv_h = None, None, None, None
    # Membaca argumen koordinat dan ukuran dari skrip Lua MPV
    if len(sys.argv) >= 5:
        try:
            mpv_x = int(sys.argv[1])
            mpv_y = int(sys.argv[2])
            mpv_w = int(sys.argv[3])
            mpv_h = int(sys.argv[4])
        except ValueError:
            pass

    ex = SpeedDialog(mpv_x, mpv_y, mpv_w, mpv_h)
    ex.show()
    sys.exit(app.exec())
