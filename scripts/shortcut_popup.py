import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QScrollArea, QLineEdit
from PySide6.QtCore import Qt

class ShortcutDialog(QWidget):
    def __init__(self, mpv_x=None, mpv_y=None, mpv_w=None, mpv_h=None):
        super().__init__()
        self.mpv_x = mpv_x
        self.mpv_y = mpv_y
        self.mpv_w = mpv_w
        self.mpv_h = mpv_h
        self.daftar_widget_shortcut = []  # Menyimpan referensi baris untuk kebutuhan pencarian
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Daftar Shortcut MPV Oki')
        self.setFixedSize(480, 560)  # Menambah sedikit tinggi jendela untuk kolom pencarian
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.CustomizeWindowHint | Qt.WindowType.WindowTitleHint | Qt.WindowType.WindowCloseButtonHint)

        # Tema Gelap Modern
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel {
                font-size: 13px;
            }
            QLineEdit {
                background-color: #2d2d2d;
                color: #ffffff;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 6px 10px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1px solid #3b82f6;
            }
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)

        layout_utama = QVBoxLayout()
        layout_utama.setContentsMargins(15, 15, 15, 15)
        layout_utama.setSpacing(12)

        # 1. Judul Pop-up
        judul = QLabel("Shortcut MPV Oki Ganteng")
        judul.setStyleSheet("font-size: 16px; font-weight: bold; color: #3b82f6;")
        judul.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout_utama.addWidget(judul)

        # 2. Kolom Pencarian (Search Bar)
        self.kolom_cari = QLineEdit()
        self.kolom_cari.setPlaceholderText("🔍 Cari shortcut (contoh: shift, screenshot, shader)...")
        self.kolom_cari.textChanged.connect(self.filter_shortcut)  # Picu fungsi filter saat mengetik
        layout_utama.addWidget(self.kolom_cari)

        # 3. Area Scroll untuk menampung baris shortcut
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        konten_scroll = QWidget()
        self.layout_scroll = QVBoxLayout(konten_scroll)
        self.layout_scroll.setSpacing(6)
        self.layout_scroll.setContentsMargins(0, 0, 5, 0)

        # Data Master Shortcut
        shortcuts = [
            ("Kategori", "📂 FILE & INFORMASI"),
            ("Shift + P", "Membuka file video"),
            ("Alt + P", "Membuka file audio"),
            ("Shift + i", "Memunculkan statistik video"),
            ("Ctrl + T", "Melompat ke jam:menit:detik tertentu"),
            ("Ctrl + G", "Mengatur kecepatan video"),

            ("Kategori", "📸 SCREENSHOT"),
            ("S", "Screenshot bersih (resolusi asli, tanpa subtitle/jendela)"),
            ("Shift + S", "Screenshot video + teks subtitle di layar"),
            ("Ctrl + S", "Screenshot apa yang terlihat di jendela monitor (OSD/skala)"),

            ("Kategori", "🎨 SHADER CONFIG"),
            ("K", "Cek shader yang sedang digunakan"),
            ("F1", "Play video TANPA shader"),
            ("F2", "Play dengan shader: adaptive-sharpen.glsl"),
            ("F3", "Play dengan shader: adaptive-sharpen + ravu-lite-ar-r4"),
            ("F4", "Play dengan shader: adaptive-sharpen + FSRCNNX_x2_8-0-4-1"),
            ("F5", "Play dengan shader: adaptive-sharpen + FSRCNNX_x2_16-0-4-1"),

            ("Kategori", "⏳ NAVIGASI WAKTU"),
            ("Panah Kiri / Kanan", "Mundur / Maju 10 detik"),
            ("Panah Bawah / Atas", "Mundur / Maju 1 menit"),
            ("Shift + Kiri / Kanan", "Mundur / Maju 1 detik")
        ]

        for tombol, deskripsi in shortcuts:
            if tombol == "Kategori":
                lbl_kat = QLabel(deskripsi)
                lbl_kat.setStyleSheet("font-weight: bold; color: #a855f7; margin-top: 10px; font-size: 12px;")
                self.layout_scroll.addWidget(lbl_kat)
                # Simpan kategori dengan penanda khusus agar bisa disembunyikan/ditampilkan
                self.daftar_widget_shortcut.append(("KATEGORI", lbl_kat, deskripsi.lower()))
            else:
                # Membuat container QWidget untuk satu baris shortcut agar mudah disembunyikan
                widget_baris = QWidget()
                baris = QHBoxLayout(widget_baris)
                baris.setContentsMargins(0, 0, 0, 0)

                lbl_tombol = QLabel(tombol)
                lbl_tombol.setFixedWidth(140)
                lbl_tombol.setStyleSheet("font-weight: bold; color: #10b981; background-color: #2d2d2d; padding: 3px 6px; border-radius: 4px;")
                lbl_tombol.setAlignment(Qt.AlignmentFlag.AlignCenter)

                lbl_desk = QLabel(deskripsi)
                lbl_desk.setWordWrap(True)
                lbl_desk.setStyleSheet("color: #dddddd;")

                baris.addWidget(lbl_tombol)
                baris.addWidget(lbl_desk, 1)

                self.layout_scroll.addWidget(widget_baris)
                # Gabungkan teks tombol dan deskripsi untuk basis pencarian
                teks_pencarian = f"{tombol} {deskripsi}".lower()
                self.daftar_widget_shortcut.append(("BARIS", widget_baris, teks_pencarian))

        self.layout_scroll.addStretch()
        scroll.setWidget(konten_scroll)
        layout_utama.addWidget(scroll)

        # 4. Tombol Tutup
        btn_tutup = QPushButton("Tutup (Esc)")
        btn_tutup.setStyleSheet("""
            QPushButton {
                background-color: #3b82f6;
                color: white;
                font-weight: bold;
                border: none;
                padding: 8px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2563eb;
            }
        """)
        btn_tutup.clicked.connect(self.close)
        layout_utama.addWidget(btn_tutup)

        self.setLayout(layout_utama)
        self.kolom_cari.setFocus()  # Otomatis arahkan kursor ke kolom pencarian saat terbuka
        self.pusatkan_jendela()

    def filter_shortcut(self, teks_kunci):
        teks_kunci = teks_kunci.lower().strip()

        # Jika kolom pencarian kosong, tampilkan semua baris dan kategori
        if not teks_kunci:
            for tipe, widget, _ in self.daftar_widget_shortcut:
                widget.setVisible(True)
            return

        # Saring shortcut berdasarkan teks kunci
        for tipe, widget, teks_pencarian in self.daftar_widget_shortcut:
            if tipe == "BARIS":
                if teks_kunci in teks_pencarian:
                    widget.setVisible(True)
                else:
                    widget.setVisible(False)
            elif tipe == "KATEGORI":
                # Sembunyikan judul kategori saat pencarian aktif agar tampilan tetap rapi
                widget.setVisible(False)

    def pusatkan_jendela(self):
        if self.mpv_x is not None and self.mpv_y is not None and self.mpv_w is not None and self.mpv_h is not None:
            center_x = int(self.mpv_x + (self.mpv_w / 2) - (self.width() / 2))
            center_y = int(self.mpv_y + (self.mpv_h / 2) - (self.height() / 2))
            self.move(center_x, center_y)
        else:
            layar = QApplication.primaryScreen().geometry()
            x = (layar.width() - self.width()) // 2
            y = (layar.height() - self.height()) // 2
            self.move(x, y)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)

if __name__ == '__main__':
    app = QApplication(sys.argv)

    mpv_x, mpv_y, mpv_w, mpv_h = None, None, None, None
    if len(sys.argv) >= 5:
        try:
            mpv_x = int(sys.argv[1])
            mpv_y = int(sys.argv[2])
            mpv_w = int(sys.argv[3])
            mpv_h = int(sys.argv[4])
        except ValueError:
            pass

    ex = ShortcutDialog(mpv_x, mpv_y, mpv_w, mpv_h)
    ex.show()
    sys.exit(app.exec())
