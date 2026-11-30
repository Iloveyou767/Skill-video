---
name: before-after-text
description: Style edit "Trước/Sau + chữ meme": nửa đầu trắng đen với chữ pop từng cụm và đếm ngược 3-2-1, drop ra màu kèm chữ SAU vàng viền đen, nhãn từ khoá glow, câu đùa hồng, sparkle. Dùng cho clip cắt tóc, makeup, biến hình kiểu trước/sau.
---
# Before/After + chữ meme (dùng bộ màu chữ trong CLAUDE.md)
- **0 → 2.18s (TRƯỚC)**: trắng đen khoảng 75%, chớp nhẹ ở mỗi beat. Chữ hiện từng cụm, cứ 1–2 beat một cụm: "VÀO TIỆM" → "NHỜ THỢ" (trắng viền đen) → "LÊN FORM" (vàng viền đen, nghiêng).
- **2.18 → 3.48s (build-up)**: zoom tăng dần (zoom-in nhanh dần). Số đếm ngược khổng lồ vàng "3", "2", "1", mỗi số đúng 1 beat.
- **3.48s (DROP)**:
  - chớp trắng 90%, chuyển sang màu
  - chữ "SAU" vàng to, nghiêng
  - dồn cảnh cận 0.21s
  - ✨ sparkle 4 cánh nhấp nháy khắp màn
- **Phần giữa**:
  - Nhãn từ khoá dạng glow trắng xanh trong ngoặc vuông: "[ form bồng xù ]", "[ gáy fade gọn ]".
  - Câu chọc vui màu hồng viền vàng: "đẹp trai bất ngờ / chưa ???".
- **Kết**: "Nói chung là..." rồi "ƯNG CÁI BỤNG!" (vàng). Chữ không được rộng quá 90% khung hình.
- Mọi chữ vào bằng pop (scale 0 → 125% → 100% trong 0.18s) và nảy nhẹ theo beat.
- Code: `tools/beat-edit/variants.py` style `2`.
