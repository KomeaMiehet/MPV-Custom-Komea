-- Skrip MPV: Memanggil Pop-up PyQt6 untuk Input Waktu (Khusus Linux)
-- Cara pakai: Tekan Ctrl+t saat memutar video

local utils = require 'mp.utils'

function panggil_gui_pyqt()
    -- Mengambil path folder config mpv secara otomatis (~/.config/mpv/scripts/gui_input.py)
    local path_python = mp.command_native({"expand-path", "~~/scripts/gui_input.py"})

    -- Menggunakan perintah teks polos bawaan (Putih, Ukuran Normal, Kiri Atas)
    mp.osd_message("Oki ganteng mo lompat ke waktu...", 1)

    -- Eksekusi menggunakan python3 untuk lingkungan Linux
    local cmd = {
        name = "subprocess",
        args = {"python3", path_python},
        capture_stdout = true,
        capture_stderr = true
    }

    -- Jalankan subproses
    local hasil = mp.command_native(cmd)

    -- Memproses hasil tangkapan teks jika proses PyQt6 berhasil ditutup
    if hasil and hasil.stdout then
        -- Menghapus spasi ilegal atau karakter baris baru (\n)
        local waktu = hasil.stdout:gsub("%s+", "")

        if waktu ~= "" then
            -- Memerintahkan MPV melompat ke lini masa yang dituju secara instan
            mp.commandv("seek", waktu, "absolute", "exact")

            -- Menggunakan perintah teks polos bawaan (Putih, Ukuran Normal, Kiri Atas)
            mp.osd_message("Melompat ke: " .. waktu, 3)
        end
    end
end

-- Mendaftarkan kombinasi tombol Ctrl + t untuk memicu fungsi
mp.add_key_binding("ctrl+t", "panggil_gui_pyqt", panggil_gui_pyqt)
