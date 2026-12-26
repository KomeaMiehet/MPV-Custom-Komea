import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt

class JendelaInputWaktu(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        # Pengaturan dasar jendela pop-up
        self.setWindowTitle("Lompat ke Waktu")
        self.setFixedSize(320, 130)

        # Mengatur agar jendela selalu berada di paling depan (di atas MPV)
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.CustomizeWindowHint | Qt.WindowType.WindowTitleHint | Qt.WindowType.WindowCloseButtonHint)

        # Tata Letak Utama (Vertikal)
        tata_letak = QVBoxLayout()
        self.setLayout(tata_letak)

        # 1. Label Petunjuk
        self.label = QLabel("Masukkan Waktu\n(Format: JJ:MM:DD / MM:DD / Detik)")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setStyleSheet("font-size: 12px; font-weight: bold; color: #333333;")
        tata_letak.addWidget(self.label)

        # 2. Kolom Input Teks (LineEdit)
        self.input_teks = QLineEdit()
        self.input_teks.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.input_teks.setStyleSheet("font-size: 14px; padding: 4px; border: 1px solid #cccccc; border-radius: 4px;")
        self.input_teks.setPlaceholderText("Contoh: 01:23:45 atau 90")
        tata_letak.addWidget(self.input_teks)

        # 3. Baris Tombol (Horizontal)
        tata_letak_tombol = QHBoxLayout()

        self.btn_lompat = QPushButton("Oke bro")
        self.btn_lompat.setStyleSheet("padding: 5px 15px; font-weight: bold;")
        self.btn_lompat.clicked.connect(self.kirim_dan_keluar)

        self.btn_batal = QPushButton("Gak jadi")
        self.btn_batal.setStyleSheet("padding: 5px 15px;")
        self.btn_batal.clicked.connect(self.close)

        tata_letak_tombol.addWidget(self.btn_lompat)
        tata_letak_tombol.addWidget(self.btn_batal)
        tata_letak.addLayout(tata_letak_tombol)

        # Hubungkan aksi Enter di kolom input langsung ke fungsi kirim
        self.input_teks.returnPressed.connect(self.kirim_dan_keluar)

        # Otomatis fokus ke kolom ketik saat jendela terbuka
        self.input_teks.setFocus()
        self.pusatkan_jendela()

    def pusatkan_jendela(self):
        # Logika agar pop-up selalu muncul tepat di tengah layar monitor Anda
        # Menggunakan .geometry() yang kompatibel dengan PySide6
        layar = QApplication.primaryScreen().geometry()
        x = (layar.width() - self.width()) // 2
        y = (layar.height() - self.height()) // 2
        self.move(x, y)

    def keyPressEvent(self, event):
        # Menutup jendela jika pengguna menekan tombol Escape (Esc)
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)

    def kirim_dan_keluar(self):
        waktu = self.input_teks.text().strip()
        if waktu:
            # Mencetak data ke standar output agar dibaca oleh skrip Lua MPV
            print(waktu)
            sys.stdout.flush()
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    jendela = JendelaInputWaktu()
    jendela.show()
    sys.exit(app.exec())
