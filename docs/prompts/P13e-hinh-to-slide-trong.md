# P13e: thay ảnh nháp, phóng hình nhỏ, lấp slide trống nửa dưới

Chạy sau P13d. Giữ mọi quy tắc cũ: dùng `git --no-optional-locks`; không commit `.env`, `attach/`, `docs/*.pdf`, `*.xlsx`, `.pbix`; không chạy `scripts/bootstrap_report.py`, `scripts/gen_beamer.py`. Sửa trong `slides-pptx/khung.yaml` và `scripts/gen_pptx.py`, rồi sinh lại `slides-pptx/Olist_Nhom19.pptx`. Số slide sẽ lệch sau khi sửa, nên dưới đây gọi slide theo **tiêu đề** (và id trong khung.yaml nếu có).

## 1. Thay ảnh nháp bằng ảnh sạch của Người 3

- `s2-52a` **Mô hình logic**: ảnh `figures/3-5_data_model_logic.png` có dòng đỏ "BẢN NHÁP – nhóm vẽ lại bằng draw.io". Đổi `hinh` sang `attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/bao-cao/3-5_data_model_logic.png` (bản vẽ lại, sạch, ngang 2508×1021).
- `s2-57` **Data mart**: đổi `hinh` sang `attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/bao-cao/3-5_data_mart.png`, đổi `bo_cuc` từ `bang` sang bố cục chỉ có hình (hình to + 1 dòng kết luận).
- Quét toàn bộ `hinh:` trong khung.yaml: nếu một ảnh lấy từ `figures/` mà Người 3 có file cùng tên trong `attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/bao-cao/` (ưu tiên) hoặc `.../hinh/`, thì dùng bản của Người 3. Liệt kê các thay đổi trong báo cáo.
- Slide **BMC** (phần 1): bỏ chữ "(bản nháp)" trong chú thích; ảnh BMC chiếm gần hết vùng nội dung.

## 2. Hình phải to, đọc được khi chiếu

Quy tắc: slide mà nội dung chính là hình (sơ đồ, ERD, BPMN, ảnh chụp màn hình, biểu đồ ảnh) thì hình phải rộng ít nhất 85% chiều rộng vùng nội dung **hoặc** cao ít nhất 80% chiều cao vùng nội dung (giữ tỉ lệ, chạm cạnh nào trước thì dừng), căn giữa. Chữ trên slide chỉ còn tối đa 1 dòng kết luận ở dưới; bullet dài chuyển xuống Notes.

Áp dụng cho các slide đang có hình nhỏ:
- Phần chính: **Hệ thống chiều khái niệm**, **Mô hình logic**, **Mô hình vật lý**, **Mô hình lớp ODS**, **Data mart**, **Cây yêu cầu phân tích**, các slide **taxonomy** (4 nhánh).
- Phụ lục: **Minh chứng hạ tầng**, **Spark UI**, **Lineage bốn tầng**, **Hai hệ thống nguồn rời nhau**, **Kho phục vụ hai quy trình**, **BPMN xử lý đơn hàng**, **Phân rã STL theo tháng**, **Lineage fact_order_item**, **Tương quan Spearman**, **MCA**, và hai slide phụ lục có ảnh mờ nhỏ quanh vị trí 211 và 213 của bản P13d.
- **Before – After: products, sellers** và **Before – After: mql, closed_deals**: hiện nhét 3–4 ảnh bảng bé trên một slide, không đọc được. Tách mỗi cặp trước/sau thành một slide riêng (ảnh to), hoặc thay bằng bảng pptx gõ 3–5 dòng tiêu biểu với chữ ≥ 14pt.

## 3. Slide phụ lục trống nửa dưới

Các slide sau chỉ có 3–5 dòng chữ/bảng ở trên cùng, nửa dưới trống: **Dung sai đối soát**, **Thông lượng nạp bù**, **RAM khi chạy liên tục**, **Kiểm thử ba lớp**, **Nguồn dữ liệu API**, **Collector thử lại**, **Landing zone của API**, **Staging và ODS của API**, **Ngưỡng ghép fuzzy**, **Kiểm thử mở rộng API**, **Bảng phân cấp của chiều**, **DB1/DB2/DB3/DB4 – Tình huống sử dụng**, **Lakehouse: Kafka và Bronze**.

Cách sửa:
- Gộp: 4 slide **DB1–DB4 – Tình huống sử dụng** thành 1 slide bảng 4 dòng (Dashboard | Ai dùng | Xem khi nào | Câu hỏi chính). **Collector thử lại** + **Landing zone của API** + **Staging và ODS của API** gộp thành 1–2 slide. **Kiểm thử ba lớp** + **Kiểm thử mở rộng API** gộp thành 1.
- Slide còn lại: phóng chữ (bảng 16–18pt, bullet 18–20pt), giãn hàng bảng để khối nội dung phủ ít nhất khoảng 2/3 chiều cao vùng nội dung; nếu có hình liên quan sẵn trong repo thì thêm vào nửa dưới.
- Không thêm chữ mới bịa ra cho đầy; chỉ dàn lại hoặc gộp.

## 4. Xoá slide nội bộ còn sót

Xoá slide **Checklist dashboard** ở cuối phụ lục (bảng ✓/☐ có dòng "Số liệu khớp bảng giá trị kỳ vọng (mục 9)", "Publish web và mã QR"). Đây là checklist nội bộ, không chiếu. Nhóm 5 cũng không có slide này.

## 5. Thêm kiểm tra tự động vào `scripts/kiem_tra_pptx.py`

Với mỗi slide (trừ bìa, chuyển phần, cảm ơn, Q&A), bỏ qua header/footer/logo/số trang:
- **Nửa dưới trống**: cạnh dưới thấp nhất của các shape nội dung nằm trên 60% chiều cao slide thì cảnh báo.
- **Hình nhỏ**: ảnh nội dung có chiều rộng < 50% chiều rộng slide **và** chiều cao < 55% chiều cao slide thì cảnh báo (trừ slide có từ 2 ảnh trở lên đặt cạnh nhau có chủ đích, như trước/sau).
- **Chữ nháp**: tìm "nháp", "draft", "TODO" trong text slide (không tính Notes và các ô `[__]`).

Chạy, sửa hết cảnh báo. Slide nào cố ý giữ nguyên thì ghi lý do trong báo cáo.

## 6. Kiểm tra bằng mắt

Xuất PDF bằng LibreOffice (`soffice --headless --convert-to pdf`), dựng contact sheet, tự xem lại **mọi slide đã sửa** ở mục 1–4. Không báo xong khi chưa xem ảnh render.

## 7. Commit

Nhánh `phase/P13e`, commit, merge vào `main`, **không push**.

## Báo cáo khi xong

- Ảnh đã thay (cũ → mới).
- Slide đã phóng hình, slide đã gộp (cũ → mới), slide đã xoá.
- Tổng số slide trước/sau.
- Kết quả `kiem_tra_pptx.py` (số cảnh báo còn lại và lý do giữ).
