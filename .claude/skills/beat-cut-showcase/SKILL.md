---
name: beat-cut-showcase
description: Công thức edit video "showcase người mẫu / kiểu tóc" cắt theo nhịp nhạc trong CapCut (rút từ video mẫu @hoangtungnam28, 18s). Dùng khi được nhờ dựng, lên timeline hay viết kịch bản edit cho clip khoe kiểu tóc, makeup, outfit hoặc người mẫu ngồi tạo dáng, kiểu nhạc trend cắt nhanh.
---

# Skill video: Beat-cut showcase (khoe kiểu tóc / người mẫu)

Trả lời bằng tiếng Việt. Skill này mô tả **nhịp cắt và chuyển cảnh**. Nếu chủ repo muốn thêm sticker, chữ hay emoji thì lấy từ bộ style trong `CLAUDE.md`. Riêng kiểu video này thì mặc định giữ hình **sạch, không chữ, không sticker**, để mặt và tóc người mẫu là trọng tâm.

## 1. Nguồn quay
- Một người mẫu ngồi ghế ở salon (tường trắng có chữ decor, cây monstera, kính). Quay nhiều take, mỗi take một kiểu: ngồi thẳng, bắt chéo chân, nghiêng đầu, hất tóc, nhắm mắt cười, nhìn thẳng camera.
- Quay 2 cỡ cảnh:
  - **Toàn/trung (wide)**: thấy cả người và ghế.
  - **Cận mặt (close-up)**: từ ngực trở lên. Có thể lấy bằng cách crop/zoom khoảng 150–180% từ chính cảnh wide.
- Quay dọc 9:16, ánh sáng trắng sáng, da hồng.

## 2. Âm thanh
- Nhạc trend được **trích xuất từ video khác** (CapCut: Âm thanh → Trích xuất), trải suốt timeline.
- **Tắt tiếng gốc** của mọi clip (icon loa gạch chéo).
- Video dài khoảng 17s, đúng một đoạn nhạc có build-up và drop. Cắt nhạc sao cho câu nhạc kết tròn, không bị cụt.

## 3. Cấu trúc timeline (mốc thời gian của bản mẫu, 30fps)
| Thời gian | Nội dung | Cách cắt |
|---|---|---|
| 0.0 – 1.6s | Hook: wide, người mẫu ngồi thẳng nhìn camera | Giữ 1 shot, nhạc intro |
| 1.6 – 3.6s | Wide, đổi tư thế | Cắt đúng phách mạnh (cứ 2s một cắt) |
| **3.6 – 5.1s** | **Dồn cảnh cận mặt** | **Flash cut khoảng 0.2s/cảnh (6 frame)**, 7–8 cảnh liên tiếp, đổi góc trái/phải, nghiêng đầu, nháy mắt, cười |
| ~5.1s | Chuyển cảnh **whip / motion blur ngang** | Hình nhoè ngang 2–3 frame rồi bật về wide |
| 5.1 – 10.2s | Wide/trung, nhịp chậm, ngồi bắt chéo chân, tạo dáng | Mỗi cảnh 1.5–2s. Khoảng 9s có 1 transition (⋈) và 1 clip dùng **tốc độ Tùy chỉnh (speed curve)** để chậm rồi nhanh |
| **10.2 – 11.1s** | **Dồn cảnh cận lần 2** | Flash cut 0.2s/cảnh, khoảng 5 cảnh, xen kẽ 2 phông nền (kính/tường chữ ↔ cây) |
| 11.1 – 17.2s | Wide/trung, kết bằng cảnh đẹp nhất, nhìn thẳng camera | Cắt khoảng 1.7–2.5s/cảnh (11.9 → 13.6 → 16.1) |
| 17.2s → | Outro TikTok "@username" | Màn mặc định khi tải về |

Nguyên tắc nhịp: **chậm, rồi dồn dập, rồi whip, rồi chậm, rồi dồn dập, rồi chậm kết.** Hai lần dồn cảnh rơi vào đoạn nhạc lên cao trào (build/drop).

## 4. Kỹ thuật trong CapCut
1. **Hai track video**: track chính đặt các clip wide. Track lớp phủ (Lớp phủ/PIP) đặt các clip cận để chèn đoạn flash cut lên đúng beat, không phá track chính.
2. **Đánh dấu beat** (Nhịp → Tạo tự động, hoặc chấm tay), rồi cắt clip đúng từng điểm beat. Đoạn dồn thì cắt theo nốt móc đơn hoặc móc kép, khoảng 0.2s.
3. **Zoom punch-in** cho cảnh cận: Chỉnh sửa → Biến đổi, phóng to khoảng 160%, căn mặt vào khoảng 1/3 trên khung hình.
4. **Whip/blur transition** khi chuyển từ đoạn dồn về wide: chọn Chuyển cảnh "Lướt/Kéo mờ" (Blur slide / Whip), thời lượng 0.2–0.3s.
5. **Speed curve (Tùy chỉnh)** trên 1 clip hất tóc: chậm ở giữa, nhanh ở hai đầu.
6. Màu: tăng sáng và độ ấm nhẹ, giảm tương phản một chút, da hồng, đen tóc giữ sâu.
7. Không chèn chữ, sticker hay hiệu ứng rung lắc. Chỉ có cắt, zoom và blur.

## 5. Checklist khi áp dụng
- [ ] Hook 1.5s đầu là cảnh đẹp, giữ yên.
- [ ] Ít nhất 2 cụm flash cut khoảng 0.2s, rơi đúng đoạn nhạc cao trào.
- [ ] Mỗi cụm dồn cảnh kết thúc bằng whip blur hoặc cắt về wide.
- [ ] Mọi điểm cắt khớp beat. Tắt tiếng gốc.
- [ ] Tổng 15–20s. Cảnh cuối nhìn thẳng camera.
- [ ] Outro TikTok @username.
