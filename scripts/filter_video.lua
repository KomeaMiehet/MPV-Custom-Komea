-- filter_video.lua
local video_exts = {".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv"}

local function is_video_file(path)
    for _, ext in ipairs(video_exts) do
        if path:lower():sub(-#ext) == ext then
            return true
        end
    end
    return false
end

-- Fungsi untuk memfilter playlist
local function filter_playlist()
    local playlist = mp.get_property_native("playlist")
    local filtered_playlist = {}
    for _, entry in ipairs(playlist) do
        if is_video_file(entry.filename) then
            table.insert(filtered_playlist, entry)
        end
    end
    -- Jika playlist berisi file yang difilter, set playlist baru
    if #filtered_playlist > 0 then
        mp.set_property_native("playlist", filtered_playlist)
        mp.msg.info("Playlist difilter: hanya file video yang dipertahankan.")
    end
end

-- Panggil saat playlist dimuat
mp.register_event("on_load", filter_playlist)