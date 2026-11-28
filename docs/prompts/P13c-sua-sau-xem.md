# P13c – Sửa bản pptx sau khi xem (chạy cùng lúc thả ảnh dashboard mới)

Đọc trước: `handoff/2026-11-28-P13-pptx.md` (mục P13b), `scripts/gen_pptx.py`, `scripts/kiem_tra_pptx.py`, `slides-pptx/khung.yaml`.
Quy tắc như P13: không commit `attach/`, `.pbix`, `.env`; dùng `git --no-optional-locks`. Chỉ sửa nội dung trong `khung.yaml` / `so-lieu-chot.xlsx` và hàm vẽ trong `gen_pptx.py`; không chạy lại P13 bước 1.

## 1. Không cắt chữ bằng "…"
Bản hiện tại có khoảng 25 gạch đầu dòng bị cắt cụt bằng "…" (ví dụ slide 137, 139, 142, 80: "+52,1% so với…", "95,8%)…", "152.654 BRL…"). Mất nội dung là lỗi, không phải cảnh báo.
- Viết lại gạch đầu dòng cho ngắn mà đủ ý (mỗi ý ≤ 2 dòng ở 18 pt), hoặc tách slide "(tiếp)"; **không thu nhỏ chữ, không cắt**.
- Mã seller rút gọn (slide 99, 115: `0184d4dd…`) là cố ý, giữ nguyên.
- Thêm vào `kiem_tra_pptx.py` một **lỗi** (không phải cảnh báo) khi chữ hiển thị kết thúc bằng "…" mà không phải mã rút gọn.

## 2. Tiêu đề xuống 2 dòng
Nhiều tiêu đề ≤ 65 ký tự nhưng vẫn xuống 2 dòng ở 28 pt (ví dụ "DB1 – Câu chuyện: GMV đỉnh 11/2017, đúng hạn tụt cùng tháng", "Bài học 1/3 – …", "DB1 – Phát hiện và quyết định: …"). Đo bề rộng thật (font Arial 28 pt, vùng tiêu đề của layout):
- tiêu đề vừa 1 dòng thì giữ;
- không vừa thì rút gọn tiêu đề; nếu bắt buộc 2 dòng thì đẩy nội dung xuống để không đè/sát.
- Thêm kiểm tra bề rộng tiêu đề vào `kiem_tra_pptx.py`.

## 3. Thống nhất số
- Black Friday: slide 139 ghi "ngày cao điểm gấp **5,2 lần** ngày thường", trong khi phần EDA dùng **6,6×** (so với trung bình 23 ngày đầu tháng 11). Kiểm tra 5,2 tính theo gì (đơn hay GMV, cơ sở nào). Nếu cùng đại lượng thì dùng một số; nếu khác đại lượng thì ghi rõ cơ sở ngay trên slide.
- DB2 "review tiêu cực 14,6%" (slide 142) lấy từ docx Người 2 (ảnh cũ): đối chiếu lại với thẻ `% negative` trên ảnh DB2 mới, hoặc truy vấn kho cùng phạm vi. Ghi vào sheet `lech` nếu khác.
- Rà toàn bộ deck: mọi con số có trong `so-lieu-chot.xlsx` phải dùng đúng giá trị chốt (in danh sách chỗ lệch nếu còn).

## 4. Ảnh
- Nếu `slides-pptx/anh-dashboard/` đã có ảnh mới: chạy lại `gen_pptx.py` (ảnh tự vào khung). Đọc số trên ảnh DB1–DB4 và so với số trên slide câu chuyện/phát hiện tương ứng; khác thì báo, không tự sửa số chốt.
- Hình chủ điểm 5 của Người 1 đã có: `attach/Nguoi 1/Chu diem 5.png` (tên khác với tên khung đang chờ `3-2-6 chủ điểm 5 - seller.jpg`): dùng file này, bỏ `[__]` của Người 1.
- Ảnh draw.io của Người 2 (`2-4_data_*`, dưới 250 ppi) **giữ nguyên, không cần xuất lại**: bỏ khỏi danh sách cảnh báo ảnh.
- Liệt kê lại các ảnh khác < 250 ppi kèm kích thước cần xuất (px).

## 4b. Theo quyết định của Nhi (28/11)
- **Slide 2 "Thành viên và phân công":** giữ danh sách thành viên, **bỏ khối "Phân công phần trình bày"** (dàn lại cho cân).
- **Không có video demo:** bỏ mọi `[__]` về video demo (Phú). Slide demo giữ là demo trực tiếp trên dashboard publish (link + QR), không nhắc video.
- **Slide chiếu không chứa kịch bản:** chữ hướng dẫn người nói phải nằm trong Notes, không nằm trên slide. Đã thấy: slide 123 ("Hình (6 hình, bấm qua từng hình hoặc chọn 1–2 hình tiêu biểu): hinh/…") và slide 128 ("Lời nói (không phóng đại): …"). Chuyển các câu này vào Notes; slide 123 đặt 1–2 hình tiêu biểu thật (hoặc lưới 6 hình nhỏ), không ghi đường dẫn file. Quét toàn deck các mẫu `Lời nói`, `Hình (`, `bấm qua`, `chọn 1–2`, `hinh/`, `.png` trong chữ hiển thị, tên file trong chữ hiển thị; thêm thành **lỗi** trong `kiem_tra_pptx.py`. (Trừ khung chờ ảnh — nhưng khung chờ chỉ được tồn tại khi ảnh chưa có.)
- **Slide phụ lục trống:** slide 283, 284, 285 ("DB2/DB3/DB4 – DAX chính", phụ lục) chỉ có tiêu đề. Bản chính đã có slide DAX (140, …) nên **xoá 3 slide phụ lục này** (hoặc chứa phần DAX bị tách nếu có). Thêm vào kiểm tra: slide không có nội dung ngoài tiêu đề là lỗi (trừ slide chuyển phần).

## 4c. Duyệt các slide Claude Code tự viết (Nhi giao cho Claude duyệt thay Người 3)
Đã đối chiếu với repo. Giữ nội dung, chỉ sửa các chỗ sau:
- **s2-48 (slide 116, thuộc tính dẫn xuất):** cột trong kho tên `size_class`, không phải `size_group`: sửa tên và quy tắc theo SQL thật (`sql/30_ods/020_ods_procs.sql`). Đối chiếu "gom 71 danh mục" với số danh mục thật (Pareto dùng 74): ghi đúng số và nói rõ đang đếm cái gì.
- **s2-49 (slide 117, dim_date):** giữ. `InWindow` là cột thêm trong **Power BI** (theo `docs/DW_DESIGN.md`), còn trong kho là `in_window` nếu có: ghi đúng tầng.
- **s2-50 (slide 118, lựa chọn fact):** giữ.
- **s2-61 (slide 129):** **thiếu biểu đồ** (slide chỉ có tiêu đề và nguồn). Vẽ biểu đồ cột thời gian từng bước dựng lại từ bảng trong `handoff/2026-11-19-etl-loi-va-api.md` bằng `scripts/slide_fig.py`; tổng phải ra số chốt 396,0 giây.
- **s4-02, s4-03, s4-15 (slide 171, 172, 184):** giữ.
- **s4-04 (slide 173, so sánh kho và lakehouse):** "bảy dịch vụ" đúng (7 container trong handoff P10); "cần 4 GB RAM" chưa thấy nguồn: lấy số thật trong `docs/LAKEHOUSE.md` mục 0, không có thì bỏ. "136 kiểm thử" đối chiếu số chốt.
- **Slide 191 (Hướng mở rộng: AI…):**
  - nhãn mục trên đầu đang ghi "5.2 Thu thập dữ liệu từ API": sửa đúng mục của slide này;
  - tiêu đề 2 dòng đè sát bảng: rút gọn, ví dụ "Hướng mở rộng AI: đã dùng, Copilot, khai phá";
  - Key Influencers: "giữ" → "dùng trên Desktop; Publish to web không hỗ trợ nên bản publish thay bằng biểu đồ cột tỷ lệ tiêu cực theo mức trễ";
  - "RFM theo quy tắc ở DB2" → RFM là mart `v_customer_rfm` trong kho, **không có trên trang DB2** của file tổng: sửa cho đúng.

## 5. Kiểm tra và kết thúc
- Chạy `kiem_tra_pptx.py`: 0 lỗi; xem bằng mắt bằng `"C:\Program Files\LibreOffice\program\soffice.exe"` các slide đã sửa.
- Commit trên `phase/P13c`, merge vào main, không push. Cập nhật handoff (mục "P13c").
- Báo lại: số chỗ "…" đã sửa, số tiêu đề đã rút gọn, chỗ số lệch còn lại, ảnh còn thiếu hoặc < 250 ppi, tổng phút.
