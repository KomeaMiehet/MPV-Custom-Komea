local utils = require 'mp.utils'

local function buka_banyak_file_dan_bersihkan(mode)
    local tipe = (mode == "--audio") and "audio" or "video"
    mp.osd_message("Oki ganteng buka " .. tipe .. "...")

    -- '~~/' otomatis mendeteksi folder ~/.config/mpv/ Anda
    local script_path = mp.command_native({"expand-path", "~~/scripts/window_buka_file.py"})

    local res = mp.command_native({
        name = "subprocess",
        playback_only = false,
        capture_stdout = true,
        -- Menggunakan script_path yang sudah diterjemahkan secara otomatis
        args = {"/usr/bin/python3", script_path, mode}
    })

    if res.status == 0 and res.stdout ~= "" then
        local output = res.stdout:gsub("%s+$", "")

        mp.command("playlist-clear")

        local count = 0
        for path in string.gmatch(output, "([^|]+)") do
            if count == 0 then
                mp.commandv("loadfile", path, "replace")
            else
                mp.commandv("loadfile", path, "append")
            end
            count = count + 1
        end

        mp.osd_message("Playlist dibersihkan & memuat " .. count .. " " .. tipe .. " baru")
    else
        mp.osd_message("Oki ganteng gak jadi buka " .. tipe .. "nya")
    end
end

-- P untuk Video, Alt+p untuk Audio
mp.add_key_binding("P", "buka_banyak_video", function()
    buka_banyak_file_dan_bersihkan("--video")
end)

mp.add_key_binding("Alt+p", "buka_banyak_audio", function()
    buka_banyak_file_dan_bersihkan("--audio")
end)
