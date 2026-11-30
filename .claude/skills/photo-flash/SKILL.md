---
name: photo-flash
description: Style edit "Photo Flash / Polaroid": build-up mỗi beat chụp một tấm ảnh polaroid rơi chồng lên nền mờ kèm chớp flash, drop thì vào video cắt nhịp, mỗi phách mạnh đóng băng khung kèm flash, kết bằng polaroid NEW HAIR. Dùng cho clip lookbook, khoe kiểu tóc, outfit.
---
# Photo Flash / Polaroid
- **Build-up (0 → 3.48s)**: nền là video mờ (blur 25) và tối 45%.
  - Mỗi beat: chớp flash 80% và một tấm polaroid mới rơi xuống. Polaroid có viền kem, đáy dày, bóng đổ, nghiêng ngẫu nhiên ±10°, scale 135% → 95% trong 0.12s.
  - Ảnh xếp chồng lên nhau, mỗi tấm lấy một góc hoặc clip khác nhau.
- **Drop (3.48s)**: vào video full màn hình, dồn cảnh cận 0.21s, xen kẽ cảnh màu và trắng đen.
- **Phần giữa**:
  - Mỗi phách mạnh: đóng băng khung 0.2s (snap) kèm chớp flash 85%.
  - Mỗi beat: zoom giật.
  - Whip blur ở các điểm chuyển đoạn.
- **Kết (từ 15.44s)**: khung hình cuối biến thành polaroid lớn, chữ "NEW HAIR" ở đáy, nằm trên nền mờ.
  - Lấy khung hình **trước** khi áp flash, nếu không ảnh sẽ bị bạc.
- Code: `tools/beat-edit/variants.py` style `3`.
