local utils = require 'mp.utils'

function panggil_popup_shortcut()
    -- Ambil posisi jendela secara dinamis
    local mpv_x = mp.get_property_number("window-pos/x", 0)
    local mpv_y = mp.get_property_number("window-pos/y", 0)
    local mpv_w = mp.get_property_number("osd-width", 1280)
    local mpv_h = mp.get_property_number("osd-height", 720)

    -- Konversi ke string yang bersih
    local sx = string.format("%d", mpv_x)
    local sy = string.format("%d", mpv_y)
    local sw = string.format("%d", mpv_w)
    local sh = string.format("%d", mpv_h)

    -- PERBAIKAN: Sekarang mengarah ke folder 'scripts' agar seragam dengan skrip lainnya
    local script_path = mp.command_native({"expand-path", "~~/scripts/shortcut_popup.py"})

    mp.command_native_async({
        name = "subprocess",
        playback_only = false,
        args = {"python3", script_path, sx, sy, sw, sh}
    })
end

-- Ikat fungsi ke tombol 'h'
mp.add_key_binding("h", "tampilkan_bantuan_shortcut", panggil_popup_shortcut)
