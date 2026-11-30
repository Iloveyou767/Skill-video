---
name: split-grid
description: Style edit "Split Screen / Grid": số khung tăng theo beat (1 → 2 → 3 → lưới 2x2) ở build-up, drop về full màn hình cắt nhịp, giữa video có chia 2 trượt vào, 3 cột đổi chỗ mỗi beat, lưới 2x2 xoay vòng. Dùng khi có nhiều góc quay của cùng một kiểu tóc hoặc sản phẩm.
---
# Split Screen / Grid
- **0 → 1.74s**: một cảnh full (hook).
- **Build-up**, mỗi bước kèm chớp nhẹ:
  - 1.74s: chia đôi trên/dưới, hai nửa trượt vào từ hai bên trong 0.12s.
  - 2.62s: 3 dải ngang.
  - 3.07s: lưới 2x2.
- **Drop (3.48s)**: full màn hình. Dồn 8 cảnh cận 0.21s, xen kẽ màu và trắng đen.
  - Không dùng hiệu ứng soi gương với mặt người, vì sẽ làm méo mặt.
- **Phần giữa**:
  - Chia đôi trượt vào, rồi một cảnh full quay chậm.
  - 3 cột dọc đổi thứ tự mỗi beat.
  - Lưới 2x2 xoay vòng nội dung mỗi nửa beat.
- **Kết**: chia đôi 2 góc nghiêng, rồi một cảnh full 3/4.
- Hiệu ứng chung:
  - khe đen 12px giữa các khung
  - zoom giật theo beat trong từng khung
  - chớp trắng và tách màu RGB ở phách mạnh
  - whip blur
- Code: `tools/beat-edit/variants.py` style `4`.
