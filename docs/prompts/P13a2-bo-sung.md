# P13a2 – Bổ sung sau P13a: lấp chỗ trống và thống nhất số

Chạy **sau khi Nhi đã lưu bản PBIP của file tổng** (xem mục "Chuẩn bị"). Làm trên nhánh `phase/P13a2`, xong thì merge vào `main`. Không push nếu chưa được bảo.

## Chuẩn bị (Nhi làm trong Power BI Desktop)
1. Mở `powerbi/DB_nhom_19_half_done.pbix` → **File → Save as**, chọn kiểu **Power BI project (.pbip)**, lưu vào thư mục tạm `powerbi/_file_tong_pbip/`. Thư mục này **không commit**: thêm vào `.gitignore`.
2. Ghi lại giá trị cho 2 mục chỉ đọc được trên màn hình, rồi dán vào `slides-pptx/nop/Nguoi-4/gia-tri-doc-tay.md`:
   - **Dự báo DB1:** rê chuột vào đường dự báo, ghi giá trị 3 tháng dự báo và khoảng tin cậy;
   - **Key Influencers DB2:** thứ tự 3–5 yếu tố đầu, mỗi yếu tố ghi "×… lần".

## Việc cần làm
1. **Đọc PBIP** `powerbi/_file_tong_pbip/` (TMDL, đọc được):
   - đếm số bảng, quan hệ, measure cuối của file tổng;
   - liệt kê các measure có trong file tổng nhưng chưa có trong `powerbi/measures.md` (khoảng 17 cái). Ghi công thức của chúng vào `powerbi/measures.md`, mục mới "Measure thêm khi ghép file tổng";
   - lấy ngưỡng thật của `Color MQL to won rate`, `Color Seller late rate` (và các `Color …` khác) để thay `[__]`.
2. **Tính từ kho** `olist_dw`: ngành kéo tăng trưởng GMV T1–8/2018 so với T1–8/2017, gồm top 3 nhóm ngành theo mức tăng tuyệt đối và theo %. Ghi truy vấn vào nguồn.
3. **Thống nhất 463 deal chốt chưa bán**, vì `842 − 379` (379 = Sellers with first sale, không tính đơn Failed):
   - sửa `huong-dan/dashboards/DB4.md`, `huong-dan/phan-viec/Nguoi-4.md` và mọi chỗ ghi 462 trong `slides/`, `report/`, `handoff/` (handoff cũ thì chỉ thêm ghi chú, không sửa lịch sử);
   - thêm một dòng giải thích: tài liệu cũ ghi 462 vì tính theo 380 seller (có tính đơn Failed).
4. **Thay `[__]`** trong `slides-pptx/nop/Nguoi-4/` bằng số vừa có. Các chỗ còn lại giữ `[__]` kèm tên người:
   - nguyên nhân MA giao chậm 02/2018: hỏi Người 3; **không đoán**;
   - link Publish và QR: Phú.
5. **Ghi chú DB2** vào `02-DB2.md` (để Người 2 và Nhi sửa trong Power BI, không tự sửa file):
   - biểu đồ "điểm theo mức trễ" đang lấy *trung bình của trung bình tháng* trên `v_review_vs_delay`, nên số lệch kho (4,29 / 4,03 / 3,29 / 2,10 / 1,70). Cách sửa: vẽ từ `fact_review[Delay bucket]` với measure `Avg review`;
   - thẻ tooltip 3,08 phải là 4,09, vì đang lấy trung bình đơn giản của 5 nhóm;
   - trên trang có 6 màu đỏ gán tay: đổi sang màu thường, đỏ chỉ để qua rule cảnh báo.
6. **Ghi chú DB4** vào `05-DB4.md`: còn thiếu trang `Tooltip_Kenh`, drill-down Nhóm kênh → Kênh trên biểu đồ thanh, và thẻ `Small sample warning` ở trang chi tiết. Nhi sẽ làm.
7. **Tên D8:** trong file tổng, trang D8 đang tên "DB5 Thị trường" và nút ghi "D5". Slide và báo cáo dùng **D8**: ghi vào `08-publish-checklist.md` là cần đổi tên trang và nút cho khớp.
8. **Giờ nói:** đề xuất hạ mức để phần Người 4 còn khoảng 9 phút (hiện 39 slide, khoảng 12 phút):
   - ảnh dashboard giữ Nói kỹ;
   - DAX, thư viện measure, checklist hạ xuống Lướt;
   - "Câu chuyện" giữ Vừa.

   Ghi bảng mức mới vào `09-ghi-chu-nguoi-noi.md`.

## Kết thúc
- Commit (không commit `powerbi/_file_tong_pbip/`), merge.
- Cập nhật `handoff/2026-11-28-P13a-nguoi-4.md`.
- Báo lại các `[__]` còn lại theo người.
