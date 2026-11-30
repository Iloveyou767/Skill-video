# beat-edit: bộ dựng video cắt theo nhịp nhạc (Python + ffmpeg)

- `engine.py`: các hàm dùng chung: đọc frame bằng ffmpeg; hiệu ứng zoom, flash, rung, tách màu RGB, nhoè ngang (whip), trắng đen, chỉnh màu, vignette; chữ pop-in kiểu CLAUDE.md; sparkle; ghi video và ghép nhạc.
- `variants.py`: 4 style: `1` beat-punch, `2` before-after-text, `3` photo-flash, `4` split-grid.
- Danh sách `BEATS` và `BARS` trong engine.py lấy từ bài nhạc mẫu (khoảng 143 BPM, drop ở 3.48s). Đổi bài nhạc thì dò lại beat bằng librosa (`librosa.beat.beat_track`).

Chạy: `python3 -I variants.py <thư_mục_làm_việc> <1|2|3|4>`. Thư mục làm việc cần có `trend.wav` và thư mục `scripts/` chứa 2 file này. Đường dẫn tới clip nguồn sửa trong biến `U` của engine.py.
