# Phiếu góp ý bài học tổng kết

Mỗi người đánh dấu **Giữ / Sửa / Bỏ** cho từng bài (đánh X vào một ô), ghi nội dung sửa ở cột cuối, rồi thêm tối đa 2 bài mới theo khuôn ở cuối phiếu. Chi tiết từng bài: `bai-hoc-nhap.md`.

**Người góp ý:** ____________________   **Ngày:** ____________

| Mã | Bài (★ = đề xuất lên slide) | Giữ | Sửa | Bỏ | Nội dung sửa hoặc lý do bỏ |
| --- | --- | :-: | :-: | :-: | --- |
| | **A. Chỉ số và định nghĩa** | | | | |
| A1 | ★ Một KPI một định nghĩa: GMV lệch gần 0,1 triệu BRL | ☐ | ☐ | ☐ | |
| A2 | ★ Điểm review đúng hạn sai 0,08: đơn chưa giao bị tính vào nhóm | ☐ | ☐ | ☐ | |
| A3 | ★ Đúng hạn 93,2% che lời hứa rộng: hứa 24,4 ngày, giao 12,6 | ☐ | ☐ | ☐ | |
| A4 | 380 hay 379 seller: phạm vi đơn quyết định cả số 462 và 463 | ☐ | ☐ | ☐ | |
| A5 | Cửa sổ 01/2017–08/2018 lệch 0,33% so với toàn bộ dữ liệu | ☐ | ☐ | ☐ | |
| | **B. Dữ liệu, ETL và thiết kế kho** | | | | |
| B1 | ★ Đối soát với nguồn bắt lỗi mà log không thấy: thiếu 21.206 đơn | ☐ | ☐ | ☐ | |
| B2 | ★ Gắn cờ thay vì xoá: giữ 1.411 đơn, chỉ loại 42 điểm có lý do | ☐ | ☐ | ☐ | |
| B3 | Dòng con đến trước dòng cha: thử lại mồ côi, 16/16 bảng khớp | ☐ | ☐ | ☐ | |
| B4 | ★ Dựng lại bằng một lệnh trong 396 giây, 16/16 bảng khớp | ☐ | ☐ | ☐ | |
| B5 | Chọn grain là dòng hàng: 1.278 đơn có từ hai seller | ☐ | ☐ | ☐ | |
| B6 | Phân cấp phải mang theo cấp trên: 303 tên thành phố bị trùng | ☐ | ☐ | ☐ | |
| | **C. Công cụ (Power BI, Git, môi trường) và làm việc nhóm** | | | | |
| C1 | ★ Measure trùng tên: chép trang sang vẫn chạy bản cũ của file tổng | ☐ | ☐ | ☐ | |
| C2 | ★ Slicer không tới measure: dim_product chỉ nối một fact | ☐ | ☐ | ☐ | |
| C3 | Bảng mart rời không nhận slicer: thẻ tooltip ra 3,08 thay vì 4,09 | ☐ | ☐ | ☐ | |
| C4 | Thuộc tính chỉ có ở một phần dữ liệu: lọc ngành, chốt ra 100% | ☐ | ☐ | ☐ | |
| C5 | Power BI Desktop tự lưu đè 64 file dự án; 7 file .pbix nặng 42 MB | ☐ | ☐ | ☐ | |
| | **Bài nhỏ (phụ lục)** | | | | |
| S1 | Sao chép visual không mang theo cài đặt trang | ☐ | ☐ | ☐ | |
| S2 | Display units: thẻ GMV của một seller luôn hiện 0 | ☐ | ☐ | ☐ | |
| S3 | Tenant trường tắt Publish to web; Key Influencers không hiện khi publish | ☐ | ☐ | ☐ | |
| S4 | Overleaf nhận tối đa 180 file mỗi lần tải | ☐ | ☐ | ☐ | |
| S5 | Cơ sở dữ liệu nằm trên một máy: mọi thứ phải xuất ra file | ☐ | ☐ | ☐ | |
| S6 | Tương quan cao do định nghĩa, không phải do quan hệ thật | ☐ | ☐ | ☐ | |
| S7 | Mô hình sao không tự nhanh: tốc độ đến từ chỉ mục và materialized view | ☐ | ☐ | ☐ | |

**Bài nên đưa thêm hoặc bớt khỏi slide:** ______________________________

## Bài thêm 1 (tuỳ chọn)

Tiêu đề (câu kết luận có số, tối đa 65 ký tự): ______________________________

| Vấn đề | Con số (kèm nguồn) | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| | | | |

Nhóm: ☐ Chỉ số  ☐ Dữ liệu, ETL, kho  ☐ Công cụ và làm việc nhóm. Người liên quan: ____________

## Bài thêm 2 (tuỳ chọn)

Tiêu đề (câu kết luận có số, tối đa 65 ký tự): ______________________________

| Vấn đề | Con số (kèm nguồn) | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| | | | |

Nhóm: ☐ Chỉ số  ☐ Dữ liệu, ETL, kho  ☐ Công cụ và làm việc nhóm. Người liên quan: ____________

## Gợi ý chủ đề cho phần còn trống
- Người 2: dữ liệu nguồn, khám phá dữ liệu, DB2 (bài học riêng của Người 2 chưa có).
- Cả nhóm: phân công, Git, thời gian, khó khăn khi dựng dashboard (dòng 3 của slide bài học 3/3).
