# 🎬 MPV Custom Scripts: Bikin MPV Rasa Pemutar Video Modern!

Siapa yang nggak suka sama **MPV**? Ringan, ngebut, dan bisa diputar di laptop kentang sekalipun. **TAPI**, jujur aja, kalau disuruh buka file video pakai skrip bawaan yang beredar di internet, tampilan jendela *file picker*-nya kadang suka *alakadarnya* banget. Rasanya kurang estetik gitu, lho!

Berawal dari rasa penasaran buat bikin tampilan window buka video di MPV jadi layak dan modern kayak aplikasi pemutar video kekinian, lahirlah proyek iseng ini. 

Karena MPV secara bawaan nggak mendukung skrip Python langsung, di sinilah **Lua** turun tangan jadi jembatan buat mengeksekusi skrip Python (**PySide6**). Dari yang awalnya cuma pengen benerin tampilan *window*, eh lama-lama malah keterusan nambahin fitur-fitur berguna lainnya!

---

## 🖼️ Preview Tampilan

Intip tampilan Window Buka Video

<details>
  <summary><b>Klik buat lihat preview-nya</b></summary>
  <br>
  <a href="gambar/window_buka_video.png" target="_blank">
    <img src="gambar/window_buka_video.png" alt="Window Buka Video" width="100%">
  </a>
</details>

## Shortcut
Tekan tombol "h" untuk menampilkan custom shortcut

![Shortcut](gambar/shortcut.png)

## ✨ Fitur-Fitur Utama

* 📂 **Modern File Picker:** Buka video lewat window GUI yang jauh lebih manusiawi dan sedap dipandang (berkat PySide6).
* ⏱️ **Smart Go-To Timestamp:** Mau lompat ke adegan tertentu? Tinggal ketik mau loncat ke **jam, menit, dan detik** ke berapa dengan presisi.
* 🎨 **Low-End Friendly Shaders:** Kumpulan *shader* pilihan yang sudah dikurasi khusus buat spesifikasi laptop *low-end*—biar tampilan video makin tajam tanpa bikin kipas laptop teriak minta tolong.
* 🛠️ **Dan Fitur Printilan Lainnya:** Berbagai tambahan kecil yang bikin pengalaman nonton di MPV jauh lebih nyaman.

---

## ⚙️ Persiapan & Instalasi

Karena skrip antarmukanya dibangun menggunakan Python dengan *library* **PySide6**, pastikan kamu sudah menginstalnya terlebih dahulu sebelum menjalankan skrip ini di MPV.

### 1. Install PySide6
Kebetulan saya menggunakan distro **CachyOS** (berbasis Arch Linux), jadi cara instalasinya cukup jalankan perintah ini di terminal:

```bash
sudo pacman -S pyside6
```

*(Catatan: Kalau kamu pakai distro lain seperti Ubuntu/Fedora, silakan sesuaikan perintah instalasinya atau install lewat `pip install PySide6`).*

### 2. Pasang ke Direktori MPV
Salin seluruh file input.conf, file mpv.conf beserta folder scripts dan folder shader ke dalam folder konfigurasi MPV kamu:

```text
~/.config/mpv/
```
---

> [!WARNING]
> **Disclaimer (Baca Dulu Sebelum Pakai!)**
> 
> **Repo ini sejatinya dibuat untuk keperluan *backup* pribadi.** 
> 
> Semua konfigurasi, *shortcut*, dan pilihan *shader* di dalamnya disesuaikan dengan selera dan spesifikasi laptop saya sendiri. Kalau kamu tertarik buat mencobanya, silakan saja! **Namun, jika terjadi *error*, *crash*, atau masalah apa pun di perangkat kamu setelah menggunakan skrip ini, saya tidak bertanggung jawab ya.** *Use at your own risk!* ✌️

## Puji dan Syukur

Segala puji bagi Alloh SWT, Tuhan Semesta Alam, atas rahmat dan kemudahan-Nya sehingga skrip ini bisa selesai dan berfungsi. Segala bentuk pencapaian, kemudahan, dan kelancaran dalam proses pengembangan konfigurasi ini tidak terlepas dari pertolongan-Nya.
