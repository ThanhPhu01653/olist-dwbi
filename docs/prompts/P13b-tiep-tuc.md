# P13b – Ghép nội dung Người 2, chốt khung, chạy tiếp P13 bước 2–3

Đọc trước: `docs/prompts/P13-slide-pptx.md` (bước 2–4), `handoff/2026-11-28-P13-pptx.md`, `slides-pptx/khung.yaml`, `slides-pptx/so-lieu-chot.xlsx`, `slides-pptx/ghep-bai.md`.
Quy tắc chung giữ như P13: không commit `attach/`, `.pbix`, `.env`; dùng `git --no-optional-locks`; không chạy `scripts/bootstrap_report.py`, `scripts/gen_beamer.py`.

## 0. Việc đầu tiên
- Commit `docs/prompts/P13-slide-pptx.md` (bản đã sửa trước P13, đang chưa commit) và file prompt này.
- Các file chỉ khác ký tự xuống dòng (CRLF/LF) thì không coi là thay đổi nội dung.

## 1. Nhi đã duyệt khung, với các quyết định sau
- **Người nói phần dashboard: đều là người 4
- Giữ 192 slide chính + phụ lục, kiểu nhiều slide Lướt như nhóm 5. Mục tiêu tổng 30–35 phút.
- Tham khảo nhóm 5: dùng `attach/nhom5-tham-khao/` (đã trích sẵn, **không cần mở PDF**).

## 2. Ghép nội dung Người 2 (P13 bước 4, chỉ các slide `trang_thai: cho_nguoi_2`)
Nguồn: `attach/Nguoi 2/Bao_cao_Nguoi_2_Olist.docx` (mục 2.4, 2.5, 3.1, 4) và `attach/Nguoi 2/ảnh/`.
- Điền chữ, bảng, ghi chú người nói cho 39 slide `cho_nguoi_2`. Xong thì đổi `trang_thai` thành `du` (hoặc `cho_anh` nếu chỉ còn thiếu ảnh). Không dựng lại slide của người khác.
- Hình EDA: ưu tiên `figures/slide/` rồi `figures/`, `report/figures/` trong repo; ảnh trong docx chỉ là ảnh DB2 cũ, không dùng.
- **Số liệu lệch: số chốt trong `so-lieu-chot.xlsx` thắng.** Các chỗ đã biết trong docx của Người 2:
  - DB2 trong docx đọc từ ảnh cũ: Key Influencers 5,96x, điểm theo mức trễ 4,3 / 3,8 / 3,3 / 2,2 / 1,8, "điểm đơn trễ 2,27", review tiêu cực 14,6%. Dùng số chốt: **×5,56**; **4,29 / 4,03 / 3,29 / 2,10 / 1,70** (đọc lại từ file tổng sau khi chụp ảnh mới). Ghi chênh lệch vào sheet `lech`.
  - "Deal chưa có seller OLTP 462/842" là **seller chỉ có trong CRM** (đại lượng khác), giữ nguyên, không đổi thành 463. Thêm một câu phân biệt với "463 deal chốt chưa bán" để người nghe không lẫn.
  - Black Friday: docx có cả "gấp 7,2 lần trung bình toàn kỳ (163 đơn/ngày)" và "gấp 6,6 lần trung bình 23 ngày đầu tháng 11 (178 đơn/ngày)". Trên slide chọn **một** cơ sở và ghi rõ cơ sở đó.
  - ToolPak: docx viết "chưa có ảnh Excel thực chạy", nhưng thư mục ảnh có `3-1_toolpak_descriptive.png`. Đọc ảnh đó, đối chiếu với số Python (price_total mean 138,22, median 85,00, std 204,06; lead_days mean 12,43, std 8,86; review mean 4,15, std 1,29). Khớp thì ghi "khớp"; không khớp hoặc ảnh không đọc được thì giữ `[__ Người 2]`, **không tự kết luận**.
  - Tooltip DB2 3,08 so với 4,09: giữ là lỗi đã biết (bài học C3), không đưa 3,08 lên slide như một con số.
- **s2-10 "Pareto thứ ba" (đang `thieu`):** tính từ kho `olist_dw` Pareto GMV theo **bang của khách** (đơn không Failed, cửa sổ 01/2017–08/2018), vẽ bằng `scripts/slide_fig.py`, ghi truy vấn vào nguồn. Nếu không kết nối được kho thì bỏ slide này và ghi lý do.
- Các con số còn lại trong docx đối chiếu `so-lieu-chot.xlsx`; số mới thì thêm mã số mới (kèm phạm vi, nguồn = docx Người 2 mục …).

## 3. Cập nhật P14 (chỉ 2 dòng, chạy lại `scripts/p14_bai_hoc.py`)
- C2: thẻ % negative ra **1398,9%** đã có ảnh chụp màn hình của Nhi (27/11, khi chỉ lọc mẫu số bằng TREATAS). Bỏ `[__]`, nguồn ghi "ảnh chụp màn hình Nhi 27/11".
- S2: thẻ GMV seller hiện 0 là do Display units quá lớn so với giá trị (Millions cho số vài trăm nghìn). **Nhi đã sửa**, file tổng hiện hiển thị đúng (Display units = Thousands). Bỏ `[__]`.

## 4. Chạy P13 bước 2 và bước 3
- Làm đúng bước 2 và bước 3 trong `P13-slide-pptx.md`.
- Xem bằng mắt: nếu `soffice` không có trong PATH, thử `"C:\Program Files\LibreOffice\program\soffice.exe"`. Vẫn không có thì dừng ở đó và báo, không tự cài.
- Ảnh dashboard chưa chụp lại: để khung chờ có tên file (đúng như P13), liệt kê tên file cần chụp ở cuối báo cáo.

## 5. Kết thúc
- Commit trên nhánh `phase/P13b`, merge vào main, **không push**.
- Cập nhật `handoff/2026-11-28-P13-pptx.md` (thêm mục "P13b").
- Báo lại: số slide theo phần/mức/người, tổng phút; `[__]` còn lại theo người; số lệch mới phát sinh từ docx Người 2; kết quả kiểm tra; 6–8 ảnh xem trước; danh sách ảnh dashboard cần chụp.
