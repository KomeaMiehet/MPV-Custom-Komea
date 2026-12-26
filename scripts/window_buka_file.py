import sys
import os

def open_file_dialog():
    # Paksa integrasi tema KDE desktop portal
    os.environ["QT_QPA_PLATFORMTHEME"] = "kde"
    os.environ["XDG_CURRENT_DESKTOP"] = "KDE"

    # Ambil argumen mode dengan aman tanpa indexing keras
    script_name = sys.argv.pop(0)
    if len(sys.argv) > 0:
        mode = sys.argv.pop(0)
    else:
        mode = "--video"

    # Inisialisasi PySide6 secara aman
    from PySide6.QtWidgets import QApplication, QFileDialog
    app = QApplication([script_name])

    if mode == "--audio":
        title = "Komea's Course - Oki ganteng buka Audio"
        filters = "File audio aja (*.mp3 *.wav *.flac *.ogg *.m4a *.aac *.opus *.wma);;Semua File (*)"
    else:
        title = "Komea's Course - Oki ganteng buka Video"
        filters = "File video aja (*.mp4 *.m4v *.webm *.asf *.ts *.m2ts *.vob *.avi *.mkv *.mov *.flv *.wmv);;Semua File (*)"

    # PySide6 mengembalikan tuple (list, str) yang sama persis seperti PyQt6
    file_paths, _ = QFileDialog.getOpenFileNames(None, title, "/home/komea", filters)

    if file_paths:
        print("|".join(file_paths))

if __name__ == "__main__":
    open_file_dialog()
