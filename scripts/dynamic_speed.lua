local utils = require 'mp.utils'
local msg = require 'mp.msg'

function change_speed()
    -- Mengambil path folder config mpv secara otomatis (~/.config/mpv/scripts/speed_input.py)
    local python_script_path = mp.command_native({"expand-path", "~~/scripts/speed_input.py"})

    local mpv_w = mp.get_property_number("osd-width", 0)
    local mpv_h = mp.get_property_number("osd-height", 0)
    local mpv_x = mp.get_property_number("window-pos-x", 0)
    local mpv_y = mp.get_property_number("window-pos-y", 0)

    local res = mp.command_native({
        name = "subprocess",
        playback_only = false,
        capture_stdout = true,
        args = {
            "python3", python_script_path, -- Disarankan menggunakan 'python3' agar lebih konsisten di Linux
            tostring(mpv_x), tostring(mpv_y),
            tostring(mpv_w), tostring(mpv_h)
        }
    })

    if res and res.stdout then
        local input_val = res.stdout:gsub("%s+", "")
        local input_num = tonumber(input_val)

        if input_num then
            local current_speed = mp.get_property_number("speed", 1.0)
            local new_speed

            if input_num < 0 then
                new_speed = current_speed + input_num
            elseif input_num > 0 and input_num < 1.0 then
                new_speed = input_num
            else
                new_speed = input_num
            end

            -- Menggunakan perintah teks polos bawaan (Putih, Ukuran Normal, Kiri Atas)
            if new_speed < 0.3 then
                new_speed = 0.3
                mp.osd_message("Batas Minimum Audio! Kecepatan ditahan di: 0.30x", 5)
            else
                local status = "DIPERCEPAT"
                if new_speed < 1.0 then status = "DIPERLAMBAT" end
                if new_speed == 1.0 then status = "NORMAL" end
                mp.osd_message(string.format("%s: %.2fx -> %.2fx", status, current_speed, new_speed), 5)
            end

            mp.set_property("speed", new_speed)
        end
    end
end

mp.add_forced_key_binding("ctrl+g", "dynamic_speed_input", change_speed)
