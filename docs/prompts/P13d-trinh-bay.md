# P13d – Sửa trình bày theo góp ý của Nhi (tiêu đề, bố cục ảnh, slide sơ đồ thiếu)

Đọc trước: `handoff/2026-11-28-P13-pptx.md` (mục P13b, P13c), `scripts/gen_pptx.py`, `scripts/kiem_tra_pptx.py`, `slides-pptx/khung.yaml`, `attach/nhom5-tham-khao/danh-sach-trang.md` và `xem-truoc-*.png` (mẫu nhóm 5).
Quy tắc như P13: không commit `attach/`, `.pbix`, `.env`; `git --no-optional-locks`. Sửa nội dung trong `khung.yaml`, sửa vẽ trong `gen_pptx.py`. **Đóng PowerPoint trước khi chạy** (file đang bị khoá thì ghi ra tên khác và báo).
Số slide theo người và tổng 30–35 phút giữ như hiện tại; slide mới thêm thì là Lướt hoặc bù bằng cách hạ/bỏ slide trùng.

## 1. Tiêu đề kiểu nhóm 5
Nhi: tiêu đề hiện "đặt ngu", nhồi số và câu khẳng định, có cả câu hỏi. Theo nhóm 5 (xem danh sách trang): **tiêu đề là tên chủ đề ngắn**, cụm danh từ, thường ≤ 40 ký tự, không số liệu, không câu hỏi, không dấu ":" kiểu "chủ đề: kết luận".
- Ví dụ nhóm 5: "Data flow", "ERD OLTP tổng thể", "Bản đồ nhiệt giá trị thiếu", "Kiến trúc Data Warehouse", "Tầng staging", "Data pipeline", "Mô hình logic", "Mô hình vật lý", "Data mart", "Lựa chọn fact", "Thuộc tính dẫn xuất và quy tắc", "D1 – Câu chuyện", "D1 – Phát hiện và khuyến nghị", "D1 – DAX tăng trưởng MoM, YoY".
- Áp cho ta, ví dụ:
  - "Tần suất cập nhật: lô hằng ngày là đủ" → "Tần suất cập nhật dữ liệu"
  - "Chất lượng dữ liệu: bản đồ nhiệt ô rỗng theo bảng và cột" → "Bản đồ nhiệt giá trị thiếu"
  - "Phân bố theo thời gian: 99,6% số đơn trong 01/2017–08/2018" → "Phân bố đơn hàng theo thời gian"
  - "Kiến trúc: sáu tầng, thành phần, công nghệ, số dòng" → "Kiến trúc kho dữ liệu"
  - "Tầng staging: giữ nguyên dữ liệu gốc, gắn mã lô" → "Tầng staging"
  - "OLTP sang OLAP: mỗi bảng đích lấy từ đâu" → "Mapping bảng nguồn → bảng đích"
  - "Hệ thống chiều khái niệm: 10 chiều trên một hình" → "Hệ thống chiều khái niệm"
  - "Ví dụ: một đơn đi qua các lớp" → "Một đơn hàng qua các lớp"
  - "Checklist dashboard: dự báo, Key Influencers, drill-through" → "Checklist dashboard"
  - "DB1 – Câu chuyện: GMV đỉnh 11/2017, …" → "DB1 – Câu chuyện"; "DB1 – Phát hiện và quyết định: …" → "DB1 – Phát hiện và khuyến nghị"; "DB1 – DAX chính: …" → "DB1 – DAX chính"
  - phụ lục "DB1 – Tình huống: ban điều hành hỏi gì" → "DB1 – Tình huống sử dụng"
- Thông điệp/con số chuyển xuống **dải kết luận** dưới slide (đã có) hoặc gạch đầu dòng. Không mất ý.
- Đổi toàn bộ ~200 tiêu đề chính và tiêu đề phụ lục. Trùng tên thì thêm "(1/2)", "(2/2)" như nhóm 5.
- `kiem_tra_pptx.py`: lỗi khi tiêu đề có "?", cảnh báo khi > 45 ký tự hoặc có số liệu.

## 2. Bố cục ảnh: ảnh to khi chữ ít
Nhi tự sửa slide 68 bằng cách thu cột chữ cho ảnh to ra. Làm thành quy tắc trong `gen_pptx.py`:
- Đo lượng chữ cột trái. Chữ ít (≤ 3 gạch đầu dòng ngắn) thì cột chữ ~30–35% bề rộng, ảnh ~65–70%. Chữ rất ít (≤ 1 câu) hoặc ảnh là sơ đồ dày (kiến trúc, ERD, data model, data flow, heatmap) thì **ảnh chiếm toàn bề rộng**, ý chính đặt ở dải kết luận, phần giải thích vào Notes.
- Ảnh luôn phóng tới kích thước lớn nhất vừa ô (giữ tỉ lệ), không để khoảng trắng lớn quanh ảnh.
- Slide 89 (kiến trúc): ảnh toàn bề rộng; câu về etl_log đưa vào Notes.
- Kiểm tra: cảnh báo khi ảnh chiếm < 45% diện tích vùng nội dung mà còn chỗ trống.

## 3. Biểu đồ không đọc được
- Slide 47 (tần suất cập nhật): ảnh 6 biểu đồ nhỏ bị bóp, chữ chồng lên nhau, không đọc được. Vẽ lại bằng `scripts/slide_fig.py` đúng kích thước ô (300 dpi, chữ ≥ 12 pt khi chiếu): chọn 2 biểu đồ chính (số đơn mỗi ngày có đánh dấu Black Friday; số đơn mỗi tháng), 4 biểu đồ còn lại đưa phụ lục hoặc bỏ. Không có nhãn đè nhau.
- Slide 72: chú thích (legend) đè lên nhãn cột 7.544; dời legend ra ngoài vùng cột.
- Rà các biểu đồ khác cùng lỗi (nhãn chồng, chữ quá nhỏ khi đặt vào ô) và vẽ lại.

## 4. Trang chuyển phần bị vỡ
Slide 88 ("Kiến trúc, ETL, dimension và mô hình dữ liệu"): tiêu đề xuống 3 dòng, đè lên chữ "Trang chuyển phần" và vạch màu. Sửa layout trang chuyển phần cho mọi phần:
- dùng kiểu nhóm 5: "PHẦN 2" lớn + tên phần một dòng + dòng phụ liệt kê nội dung (ví dụ "Khám phá dữ liệu, kiến trúc, ETL, OLTP → OLAP, chiều");
- **bỏ chữ "Trang chuyển phần"** (là nhãn nội bộ);
- đo bề rộng, không để chữ đè vạch.

## 5. Slide sơ đồ còn thiếu so với nhóm 5 (dùng hình đã có)
| Slide | Hiện tại | Sửa |
| --- | --- | --- |
| Kiến trúc Data Warehouse (thêm, trước slide 89) | chưa có | vẽ bằng **shape** kiểu nhóm 5 trang 88: các cột Nguồn → Staging → ODS → Kho (dim/fact) → Data mart → Dashboard, mỗi cột liệt kê thành phần và số bảng/số dòng (số chốt) |
| Data pipeline (thay slide 92 "Tầng staging" đang chỉ có 3 dòng chữ, hoặc thêm ngay sau) | chỉ chữ | **5 thẻ shape** kiểu nhóm 5 trang 93: 1) Extract (nạp nguồn), 2) Staging, 3) ODS làm sạch, 4) Build DW + mart, 5) Validate (dq_check, đối soát). Mỗi thẻ 3–5 gạch đầu dòng có số chốt (1.559.764 dòng, 42 dòng loại, 136 kiểm thử, 396,0 giây…). Có thể đặt thêm `figures/slide/3-4-1_pipeline_sl.png` ở slide kế |
| Tầng staging (slide 92) | 3 dòng chữ trơn | giữ nhưng thêm hình/bảng đối soát số dòng (nguồn = staging = ODS + loại) dạng thẻ số; không để slide trắng |
| Một đơn hàng qua các lớp (slide 97) | **mất nội dung**, chỉ còn 1 dòng kết thúc bằng ":" | khôi phục từ nguồn "N3 slide 6b" (`attach/Nguoi 3/…`): bảng hoặc chuỗi thẻ theo lớp (nguồn → staging → ODS → DW → mart → dashboard) với giá trị của đơn 19c36691… |
| Hệ thống chiều khái niệm (slide 113) | bảng | dùng hình `attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/3-4_he_thong_chieu.png` (hoặc bản `bao-cao/`), toàn bề rộng; bảng chuyển phụ lục |
| Mô hình logic (thêm/thay 119–120) | bus matrix + constellation | thêm slide "Mô hình logic" dùng `figures/3-5_data_model_logic.png` toàn bề rộng; giữ bus matrix |
| Mô hình vật lý (slide 123) | 1 hình fact_order_item | slide tổng `figures/3-5_data_model_vat_ly.png` (hoặc `figures/3-3-4_erd_dw.png`) toàn bề rộng; 6 ERD từng fact đưa phụ lục, mỗi ERD một slide |
| Data mart (slide 125) | bảng | dùng `figures/3-5_data_mart.png` kiểu nhóm 5 trang 141; bảng giữ ở slide kế hoặc phụ lục |
| Data flow, ERD OLTP (60–63) | đã có | giữ, áp quy tắc ảnh to mục 2 |
Ảnh dưới 250 ppi vẫn đặt, ghi vào danh sách.

## 6. Checklist dashboard (slide 168)
Nhóm 5 **không có** slide checklist. Chuyển slide này vào **phụ lục** (tiêu đề "Checklist dashboard"), không tính giờ.

## 5b. Slide gần như trống (lỗi lớn nhất)
Quét bản hiện tại (296 slide) thấy **95 slide không có hình, không có bảng và chỉ 1–4 dòng chữ**, tức là phần bảng/hình dự kiến trong `khung.yaml` không được vẽ:
- **Slide chính:** 92 "Tầng staging" (3 dòng), 93 "Tóm tắt ETL" (1 dòng, khung dự kiến là *bảng bước – nội dung – công cụ* từ N3 slide 4), 97 "Một đơn qua các lớp" (mất bảng), 169 "Demo", 180 "Bài học Silver", 181 "Time travel và rollback". Mỗi slide phải có nội dung trực quan (bảng thật, thẻ số, sơ đồ shape hoặc hình), lấy từ nguồn đã ghi ở trường `nguon` (bài thành viên trong `attach/`, `slides/sections/*.tex`, `figures/`). Slide chỉ có 1–3 dòng ở trên cùng rồi trống phía dưới là **không chấp nhận**.
- **Phụ lục:** khoảng 70 slide (pl-0xx, slide ~211–296) chỉ có tiêu đề và đúng câu tiêu đề lặp lại làm thân (ví dụ "Chất lượng dữ liệu", "Phân bố", "Tóm tắt ETL: extract chỉ lấy dòng chưa có", "Data model logic: sáu quy trình…"). Với mỗi slide: mở frame tương ứng trong `slides/sections/99-du-phong.tex` (trường `nguon`), **chép nội dung thật** (bảng, gạch đầu dòng, hình trong `figures/`). Frame không có gì đáng giữ thì **xoá slide**. Không để slide phụ lục rỗng.
- Slide hỏi đáp phụ lục (204–210) giữ, nhưng bỏ "(33)", "Slide chính liên quan: S45, S98" (nhãn nội bộ) hoặc đổi thành số slide thật.
- `kiem_tra_pptx.py`: **lỗi** khi slide (trừ bìa, chuyển phần, hỏi đáp kết thúc) không có hình/bảng/shape nội dung và thân ≤ 3 dòng; **lỗi** khi thân slide trùng tiêu đề.

## 5c. Chữ nội bộ trên slide chiếu
- Dòng "Nguồn:" hiện ghi tên file nội bộ: "TV1.docx mục 2.3.1", "N3 slide 24", "02-DB1.md", "04-mo-rong.tex", "01b", "attach/Nguoi 2", "tự làm từ repo (…)". Người xem không hiểu. **Bỏ hết** dòng nguồn kiểu này trên slide (giữ trong Notes để truy vết). Chỉ ghi nguồn khi là nguồn dữ liệu/tài liệu thật cho người xem, ví dụ "Nguồn: Olist (Kaggle)", "Nguồn: kho olist_dw, 01/2017–08/2018", "Nguồn: IBGE API".
- Chú thích "Hình x.y. <lặp lại tiêu đề>" dưới ảnh: nhóm 5 không có; **bỏ** khi chú thích chỉ lặp tiêu đề. Chỉ giữ chú thích khi nói thêm điều gì (đơn vị, phạm vi).
- Ngoặc đơn chú thích kiểu báo cáo trên slide (ví dụ slide 89: "(phần lõi, chụp 14/11; không tính phần API của chương 5)") chuyển vào Notes.

## 6b. Bỏ slide nội bộ (Nhi không yêu cầu)
- **Xoá hẳn** slide 192–193 "Đối chiếu với yêu cầu của thầy" (s5-01 và trang tiếp). Đây là việc kiểm tra nội bộ ở P13 bước 3, chỉ ghi vào `slides-pptx/_kiem_tra.md`, **không được lên slide chiếu**. Phú mất 30 giây thì bù vào slide kết luận hoặc để tổng giảm.
- Rà toàn deck, xoá mọi slide kiểu nội bộ khác: đối chiếu barem, checklist kiểm tra, danh sách việc còn thiếu, bảng "nguồn số liệu".
- `kiem_tra_pptx.py`: lỗi khi tiêu đề chứa "barem", "đối chiếu với yêu cầu", "checklist kiểm tra".
- Slide 191 "Hướng mở rộng AI": bảng đang tràn/vỡ vì ô chữ dài. Rút ô Key Influencers còn "Desktop; bản publish thay bằng biểu đồ cột", mỗi ô ≤ 8 từ, bảng ≥ 14 pt, không tràn khung.

## 7. Kiểm tra và kết thúc
- `kiem_tra_pptx.py` 0 lỗi; xem bằng mắt (LibreOffice) **toàn bộ slide chính**, không chỉ slide đã sửa; ghép ảnh xem trước 12 slide: 47, 68, 72, 88, 89, kiến trúc mới, pipeline mới, 97, 113, mô hình logic, mô hình vật lý, data mart.
- Commit trên `phase/P13d`, merge vào main, không push. Cập nhật handoff (mục "P13d").
- Báo lại: số tiêu đề đã đổi (kèm 15 ví dụ trước → sau), slide thêm/bỏ/chuyển phụ lục, tổng phút theo người, ảnh xem trước.
