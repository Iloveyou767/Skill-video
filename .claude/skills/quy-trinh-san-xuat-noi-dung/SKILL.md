---
name: quy-trinh-san-xuat-noi-dung
description: SOP 6 bước sản xuất nội dung (ưu tiên video ngắn TikTok/Reels/Shorts) từ mục tiêu → ý tưởng → kịch bản → sản xuất → duyệt & đăng → đo lường. Dùng khi chủ repo nhờ lên kế hoạch nội dung, làm brief, lập content calendar, viết kịch bản, chuẩn bị đăng bài, viết caption/hashtag, hoặc phân tích số liệu sau đăng. Mỗi bước có đầu vào, đầu ra và cổng kiểm tra (gate) trước khi sang bước sau.
---

# Quy trình sản xuất nội dung (SOP 6 bước)

Trả lời bằng tiếng Việt. Mỗi bước có **đầu vào → việc cần làm → đầu ra → gate**. Chỉ sang bước sau khi đã qua gate. Nếu người dùng chỉ cần một bước (ví dụ "viết kịch bản"), nhảy thẳng vào bước đó, nhưng vẫn kiểm tra xem đầu vào của bước đó đã có chưa. Thiếu thì hỏi ngắn hoặc tự giả định rõ ràng.

## Bước 0: Xác định ngữ cảnh (chỉ hỏi khi chưa biết)

Hỏi gộp một lần, tối đa 3 câu:
1. **Loại nội dung**: video ngắn TikTok/Reels/Shorts (mặc định), YouTube dài, bài viết Facebook/blog.
2. **Quy mô**: làm một mình (mặc định) hay theo team. Nếu theo team, gán vai trò theo bảng "Phân vai" ở cuối.
3. **Mục tiêu chính của quy trình**: tăng tốc sản xuất, giữ chất lượng đồng đều, hay đào tạo người mới.

Người dùng không trả lời thì dùng mặc định và ghi rõ giả định ở đầu câu trả lời.

---

## Bước 1: Mục tiêu và chân dung người xem

**Việc cần làm**
- Chốt **một** mục tiêu chính cho nội dung: nhận diện thương hiệu, tương tác, hoặc chuyển đổi. Ghi kênh đăng (TikTok, Reels, Shorts, Facebook…).
- Mô tả người xem: họ là ai, họ đang gặp vấn đề gì, họ muốn điều gì, họ dùng từ ngữ nào.
- Chốt giọng văn (tone of voice) của kênh. Với kênh này, mặc định là giọng vui, gần gũi, xưng "các vợ"/"mọi người", có meme (xem CLAUDE.md).
- Kiểm tra sự phù hợp với định hướng kênh, và xác minh mọi số liệu/thông tin sẽ nói ra.

**Đầu ra**: Brief theo `templates/brief.md`.

**Gate 1**
- [ ] Có đúng 1 mục tiêu chính và 1 chỉ số đo được gắn với mục tiêu đó.
- [ ] Chân dung người xem cụ thể (không phải "mọi người").
- [ ] Thông tin, số liệu đã có nguồn. Chưa xác minh được thì đánh dấu ⚠️ và không đưa vào kịch bản.

| Mục tiêu | Chỉ số chính (KPI) |
|---|---|
| Nhận diện | Lượt xem, reach, tỉ lệ người xem mới, follow mới |
| Tương tác | Tỉ lệ giữ chân, lượt lưu, chia sẻ, bình luận |
| Chuyển đổi | Click link bio, inbox, đơn hàng, đăng ký |

## Bước 2: Nghiên cứu và lên ý tưởng

**Nguồn ý tưởng** (lấy ít nhất 2 nguồn):
- Insight khách hàng: bình luận, inbox, câu hỏi lặp lại.
- Từ khoá tìm kiếm: gợi ý tìm kiếm của TikTok/YouTube, "Mọi người cũng tìm kiếm".
- Đối thủ: video top của 3–5 kênh cùng ngách, ghi lại hook và format.
- Xu hướng: âm thanh/format đang lên. Chỉ dùng khi hợp kênh, không ép trend.

**Việc cần làm**
- Liệt kê 5–10 ý tưởng. Mỗi ý tưởng có: **thông điệp chính trong 1 câu**, góc tiếp cận, format, nguồn.
- Chấm điểm mỗi ý tưởng 1–5 theo ba tiêu chí: hợp người xem, hợp mục tiêu, dễ sản xuất. Chọn ý tưởng điểm cao nhất.
- Xếp vào content calendar (bảng trong `templates/brief.md`), cân bằng giữa bài giá trị, giải trí và bán hàng (gợi ý 3 : 2 : 1).

**Gate 2**
- [ ] Mỗi ý tưởng nói được thông điệp chính trong 1 câu.
- [ ] Không trùng ý với bài đã đăng trong 30 ngày gần nhất.

## Bước 3: Viết kịch bản / bản thảo

Dùng `templates/kich-ban.md`. Cấu trúc **Hook → Thân bài → CTA**:

**Hook (0–3 giây đầu / câu đầu tiên)**: chọn một công thức:
- Kết quả trước: "Giọng AI này làm trong 30 giây trên CapCut."
- Câu hỏi tò mò: "Các vợ có để ý vì sao giọng AI nghe giả không?"
- Xung đột/sai lầm: "Đừng chọn giọng AI kiểu này nữa."
- Con số: "4 bước nâng cấp giọng AI."
- Hook phải có cả **hình** (chữ to, sticker shock, burst đỏ) lẫn **lời**, khớp nhau.

**Thân bài**
- Chia bước rõ ràng (bước 1, 2, 3…), mỗi bước 1 ý.
- Có ví dụ thật, demo hoặc câu chuyện dễ liên hệ.
- Cứ 3–5 giây thay đổi hình ảnh một lần (sticker, zoom, chữ pop-in) để giữ chân người xem.

**CTA**: cụ thể và chỉ một hành động: "Lưu lại để làm theo", "Comment 'AI' mình gửi link", "Follow để xem phần 2".

**Gate 3**
- [ ] Đọc to kịch bản thấy tự nhiên. Độ dài khớp nền tảng (TikTok/Reels: 15–60 giây là tối ưu, tối đa khoảng 90 giây).
- [ ] Hook nằm trong 3 giây đầu. CTA chỉ có 1 hành động.
- [ ] Mỗi câu thoại đã gán sticker/hiệu ứng theo bộ style trong CLAUDE.md.

## Bước 4: Sản xuất hình ảnh, âm thanh và biên tập

**Áp dụng style**: luôn dùng bộ style trong `CLAUDE.md` (chữ vàng viền đen, glow trắng xanh cho từ khoá, sticker meme viền trắng, mascot cố định ở góc, ✨❗⭐, outro TikTok @username). Nếu có skill style riêng trong `.claude/skills/` hợp với loại video (beat-cut, POV makeup…), dùng skill đó. Giữ nhân vật luôn ở giữa khung hình qua mọi cảnh chuyển.

**Chuẩn kích thước**

| Nền tảng | Tỉ lệ | Độ phân giải | Vùng an toàn |
|---|---|---|---|
| TikTok / Reels / Shorts | 9:16 | 1080×1920, 30fps | Chừa ~250px dưới, ~150px trên, ~120px phải |
| YouTube dài | 16:9 | 1920×1080 | Thumbnail 1280×720 |
| Facebook/Instagram feed | 4:5 | 1080×1350 | — |

**Biên tập**
- Cắt bỏ khoảng lặng, chữ hiện từng cụm theo nhịp nói.
- Phụ đề: luôn có (nhiều người xem không bật tiếng), soát chính tả từng dòng.
- Âm thanh: lời nói rõ, nhạc nền thấp hơn giọng khoảng 15–20dB.
- Bản quyền: chỉ dùng nhạc trong thư viện thương mại của nền tảng hoặc nhạc có license. Sticker/ảnh phải tự làm, có quyền dùng, hoặc là meme phổ biến không gắn thương hiệu.

**Gate 4**: chạy phần "Sản xuất" trong `templates/checklist-qc.md`.

## Bước 5: Kiểm duyệt và xuất bản

**Kiểm duyệt**: đối chiếu bản cuối với Brief (bước 1) và chạy hết `templates/checklist-qc.md`. Một mục không đạt thì sửa rồi mới đăng.

**Tối ưu khi đăng**
- **Tiêu đề / dòng đầu caption**: nhắc lại hook, chứa từ khoá tìm kiếm chính.
- **Mô tả**: 1–3 câu, có từ khoá, CTA.
- **Hashtag**: 3–5 cái = 1–2 ngách rộng + 2–3 ngách hẹp. Không dùng hashtag spam.
- **Ảnh bìa**: chữ to tối đa 5 chữ, mặt người/sticker có cảm xúc, nằm trong vùng an toàn.
- **Khung giờ**: đăng theo giờ người xem online nhiều nhất trong analytics của kênh. Chưa có dữ liệu thì thử 11h–13h hoặc 19h–22h, rồi điều chỉnh theo số liệu thật.
- Trả lời bình luận trong 30–60 phút đầu.

**Đầu ra**: bài đã đăng hoặc đã lên lịch + link ghi vào bảng đo lường.

## Bước 6: Đo lường và tối ưu

Dùng `templates/bao-cao-do-luong.md`. Kiểm tra số liệu 3 mốc:
- **24h**: lượt xem, tỉ lệ xem hết, thời gian xem trung bình. Biết được hook ổn hay không.
- **72h**: tương tác (lưu, chia sẻ, bình luận), follow mới.
- **7 ngày**: tổng reach, chuyển đổi (click, inbox, đơn hàng).

**Đọc số liệu → hành động**

| Triệu chứng | Nguyên nhân thường gặp | Sửa ở bài sau |
|---|---|---|
| Rơi mạnh trong 3 giây đầu | Hook yếu, hình mở đầu chậm | Đổi công thức hook, để kết quả lên trước |
| Giữ chân ổn nhưng ít tương tác | CTA mờ hoặc không có | CTA 1 hành động, đặt cả lời lẫn chữ |
| Nhiều lượt lưu, ít follow | Nội dung hữu ích nhưng không rõ kênh là ai | Thêm câu nhận diện kênh/series |
| Rơi ở giữa video | Một đoạn dài không đổi hình | Cắt ngắn, thêm sticker/zoom mỗi 3–5 giây |

**Không bao giờ bịa số liệu.** Chỉ phân tích số người dùng cung cấp hoặc số đọc được từ analytics của nền tảng.

**Ghi bài học**: mỗi bài ghi 1 điều giữ lại, 1 điều đổi, 1 thử nghiệm cho bài sau. Ghi vào cột "Bài học" trong báo cáo. Khi một bài học lặp lại 3 lần trở lên, đề xuất cập nhật SOP này hoặc CLAUDE.md.

---

## Phân vai (khi làm theo team)

| Bước | Solo | Team |
|---|---|---|
| 1. Mục tiêu & người xem | Chủ kênh | Content lead / Marketing |
| 2. Ý tưởng | Chủ kênh + Claude | Content lead + Writer |
| 3. Kịch bản | Claude nháp, chủ kênh duyệt | Writer, lead duyệt |
| 4. Sản xuất | Chủ kênh (CapCut) | Quay + Editor + Designer |
| 5. Duyệt & đăng | Chủ kênh | Lead duyệt, Social admin đăng |
| 6. Đo lường | Chủ kênh + Claude | Analyst/lead, họp tuần |

## Claude hỗ trợ được gì ở từng bước

- Bước 1–3: soạn brief, danh sách ý tưởng có chấm điểm, content calendar, kịch bản đầy đủ kèm bảng gán sticker/hiệu ứng.
- Bước 4: timeline edit chi tiết (giây → chữ → sticker → hiệu ứng), soát chính tả phụ đề.
- Bước 5: caption, hashtag, chữ ảnh bìa, chạy checklist QC.
- Bước 6: phân tích số liệu người dùng đưa, rút bài học, đề xuất thử nghiệm.
- Không làm được: tự đăng bài, tự xem analytics của kênh, xác nhận bản quyền nhạc thay người dùng.
