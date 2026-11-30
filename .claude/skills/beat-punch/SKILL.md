---
name: beat-punch
description: Style edit "Beat Punch": bản nâng cấp của beat-cut-showcase, hiệu ứng đập mạnh theo nhịp (zoom giật mỗi beat, chớp trắng + rung + tách màu RGB ở phách mạnh, whip blur). Dùng khi muốn clip khoe tóc hoặc người mẫu nổi bật, bốc, khớp nhạc trend.
---
# Beat Punch
Timeline giống skill `beat-cut-showcase`: hook, cảnh rộng, dồn cảnh cận 0.21s, whip, cảnh rộng, dồn cảnh lần 2, kết. Thêm các lớp hiệu ứng bám nhịp:
- **Trước drop** (build-up): mỗi beat zoom giật nhẹ (+3.5%), không chớp.
- **Từ drop trở đi**:
  - Mỗi beat zoom giật +8%, giảm dần trong khoảng 0.1s.
  - Mỗi phách mạnh (đầu ô nhịp, cứ 4 beat):
    - chớp trắng 65%
    - rung khung ±30px
    - tách màu RGB khoảng 22px
  - Tất cả đều tắt dần trong khoảng 0.09s.
- **Đoạn dồn cảnh**: thêm zoom giật +10% và chớp nhẹ 25% ở mỗi nửa beat.
- **Whip blur** ở 2 điểm chuyển đoạn: nhoè ngang cộng trượt ngang khoảng 160px, kéo dài ±3 frame.
- Cảnh quay chậm 0.6x ở giữa. Chỉnh màu sáng, ấm, thêm vignette. Mờ dần 0.3s cuối.
- CapCut tương đương: Hiệu ứng → "Rung lắc", "Chớp trắng", "Tách màu RGB" đặt đúng điểm beat. Hoạt ảnh → "Phóng to giật" cho từng clip ngắn.
- Code: `tools/beat-edit/variants.py` style `1`.
