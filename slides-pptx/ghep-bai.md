# Ghép bài: file thành viên và nguồn → slide (P13 bước 1)

Sinh bởi `scripts/p13_khung.py` từ `khung.yaml`. Mỗi dòng cho biết nội dung đi vào những slide nào. Phụ lục không tính giờ.

## 1. File thành viên → slide

| File | Nội dung | Slide (id) | Số slide | Ghi chú |
| --- | --- | --- | ---: | --- |
| `attach/Nguoi 1/TV1.docx` | 2.1 khảo sát, 2.2 yêu cầu, 2.3 KPI và cây phân tích | s1-02 … s1-34 (31 slide) | 31 | Dùng ảnh rời `3-2-*` thay ảnh nhúng. Thiếu hình chủ điểm 5 (Seller) |
| `attach/Nguoi 1/3-2-*.jpg` (10 ảnh) | BMC, 2 BPMN, cây nghiệp vụ, 5 chủ điểm, cây yêu cầu | s1-03 … s1-22 (10 slide) | 10 | Ảnh chủ điểm 5 chưa có |
| `attach/Nguoi 2/ảnh/` (13 ảnh không phải DB2) | taxonomy 4 nhánh, data flow, ERD gạch chân, OLTP → OLAP, ToolPak | s1-46 … s2-12 (11 slide) | 11 | Nội dung chữ của Người 2 chưa có: các slide này `cho_nguoi_2` |
| `attach/Nguoi 3/.../DAN-Y-SLIDE-NGUOI-3.md` (S1–S29) | kiến trúc, ETL, dimension, data model, OLAP, hiệu năng | s2-24 … s2-60 (32 slide) | 32 | S30–S35 (DB3) nằm ở nhóm dưới |
| `attach/Nguoi 3/.../DAN-Y-SLIDE-NGUOI-3.md` (S30–S35) và `GUI-NGUOI-4.md` | DB3: tình huống, trang chính, drill-through, kỹ thuật, phát hiện, quyết định | s3-18, s3-19, s3-20, s3-21, s3-22 | 5 | Số DB3 đã đối chiếu kho ở P13a; gộp S33 (kỹ thuật theo barem) vào checklist |
| `slides-pptx/nop/Nguoi-4/01…09` | tổng quan dashboard, DB1–DB4, OLAP, đi sâu, DAX, publish, checklist, lời nói | s3-01 … s3-40 (40 slide) | 40 | P13b: Nhi chốt người nói toàn bộ phần dashboard (DB1–DB4) là Người 4, khớp `09-ghi-chu-nguoi-noi.md` |
| `slides-pptx/nop/bai-hoc/` | 5 slide: 3 bài học, kết quả, kiến thức | s5-02, s5-03, s5-04, s5-05, s5-06 | 5 | Dòng 3 của bài học 3/3 chờ nhóm |
| `slides/sections/00-mo-dau.tex`, `04-mo-rong.tex`, `05-tong-ket.tex` (Phú) | mở đầu, lakehouse, API và D8, tổng kết | s0-01 … s5-08 (30 slide) | 30 | Thêm slide lý thuyết lakehouse và API (chưa có trong Beamer) |
| `slides/sections/02a-kham-pha.tex` (bổ trợ cho Người 2) | khám phá dữ liệu, tương quan, mùa vụ | s2-01 … s2-22 (17 slide) | 17 | Dùng thay phần chữ của Người 2 cho tới khi có bài |
| `slides/sections/01b-du-lieu-nguon-erd.tex` | dữ liệu nguồn, taxonomy, data flow, ERD | s1-35 … s1-55 (8 slide) | 8 | Bổ trợ cho Người 2 |
| `slides/sections/99-du-phong.tex` | 100 frame dự phòng | pl-001 … pl-100 (100 slide) | 100 | Toàn bộ vào phụ lục, cách Lướt, không tính giờ |

## 2. Nội dung không vào slide chính, và lý do

| Nội dung | Lý do | Đi đâu |
| --- | --- | --- |
| `BAO-CAO-NGUOI-3.docx` và `.md` | văn xuôi cho báo cáo, quá dài cho slide | báo cáo giai đoạn 2 |
| `attach/Nguoi 3/.../hinh/bao-cao/`, `drawio/` | khổ báo cáo; P13 chỉ dùng `hinh/` và `drawio/slide/` | không dùng |
| Ảnh DB trong `attach/Nguoi 2/ảnh/` (`4_DB2_*`) và ảnh trong `TV1.docx`, `slides/`, `figures/human_takes/` | P13 quy định chụp lại toàn bộ ảnh dashboard từ file tổng | không dùng; khung chờ trong `slides-pptx/anh-dashboard/` |
| `slides/sections/03-dashboard.tex` (38 frame Beamer) | thay bằng nội dung P13a (`nop/Nguoi-4/`) | không dùng |
| `slides/sections/01a-nghiep-vu-yeu-cau.tex` | trùng với TV1 (nguồn chính của Người 1) | đối chiếu số; một số frame vào phụ lục |
| Bảy slide `Giám sát ETL`, `etl_log`, nhật ký (99-du-phong) | quá chi tiết | phụ lục |
| Bài nhỏ S1–S7 của `bai-hoc-nhap.md` | để trả lời khi được hỏi | ghi chú người nói / phụ lục |

## 3. Mục khung yêu cầu mà chưa ai gửi

| Mục | Cách xử lý | Slide |
| --- | --- | --- |
| Trường dữ liệu từng bảng | tự làm từ `docs/DW_DESIGN.md` và kho | s1-40, s1-41, s1-42, s1-43, s1-44, s1-45 |
| Quy mô chi tiết, dung lượng cập nhật mới | tự làm từ `handoff/stats.md` và P5 | s1-36, s1-37, s1-39 |
| Lựa chọn fact, thuộc tính dẫn xuất, dim_date | tự làm từ `docs/DW_DESIGN.md`, `sql/40_dw` | s2-48, s2-49, s2-50 |
| Cây KPI | tự làm từ `powerbi/measures.md` | s1-30 |
| Thời gian nạp dữ liệu | tự làm từ `handoff/2026-11-19-etl-loi-va-api.md` | - |
| Pareto thứ ba (khung yêu cầu ≥ 3) | tự làm từ kho (bang hoặc khách); hoặc Người 2 | s2-10 |
| DAX cảnh báo và thư viện measure | đã có ở `nop/Nguoi-4/07` | s3-34, s3-35, s3-36 |
| Mapping nguồn → đích | đã có ở Người 3 slide 10b và `docs/mapping.csv` | s1-54, s2-37 |
| Lý thuyết lakehouse và API, bảng so sánh sáu tiêu chí | viết ở bước 2 từ `handoff` P9, P10 | - |
| Bảng đối chiếu barem | làm ở bước 3 từ `attach/chamdiem.jpg`, `muctieu.jpg` | s5-01 |

Chỉ người nêu tên làm được (để `[__]`): họ tên và MSSV, tên nhóm, giảng viên (Phú); hình chủ điểm 5 (Người 1); nội dung chữ phần dữ liệu nguồn, ERD, khám phá dữ liệu, DB2 (Người 2); nguyên nhân MA giao chậm 02/2018 (Người 3); link Publish và QR (Phú); ảnh dashboard (người dựng từng DB).

## 4. Số lệch giữa thành viên, tài liệu cũ và nguồn

| Mục | Các giá trị | Chốt |
| --- | --- | --- |
| Dựng lại từ đầu (giây) | Người 3: 396,0; slide Beamer 02b: 443; handoff có API: 500,0 (540 gồm xoá DB và nạp olist_full) | chốt 396,0 (REBUILD_SEC); Người 3 sửa slide cũ |
| Số test ETL | Beamer 02b: 142 test đạt; Người 3 và handoff: 136 | chốt 136 (TESTS_DW) và 162 (TESTS_ALL) |
| Số điểm phân tích | Beamer 01a: A1 đến A11; TV1 của Người 1: A1–A10 | chốt A1–A10; Người 1 xác nhận |
| Số dòng dim_geography | Beamer và handoff P5/P8: 19.178; Người 3: 19.015 zip ODS; 19.010 zip có toạ độ | chốt DIM_GEO 19.178 và DIM_GEO_COORD 19.010; Người 3 xác nhận 19.015 |
| Số dòng dim_date | handoff P3: 1.461/1.462; kho: 1.828 (2016–2020, thêm cột API) | chốt 1.828 |
| Deal chốt chưa bán | tài liệu cũ: 462; kho: 463 | chốt 463 (đã sửa ở P13a2) |
| Key Influencers: giao trễ | ảnh cũ Người 2: ×5,38; Nhi đọc từ file tổng: ×5,56 | chốt ×5,56; Người 2 xác nhận |
| Số test API | slide cũ và handoff P9: 156; kho: 162 | chốt 162 khi nói về dq_check; 156 chỉ khi nói kho + API |
| Ngày hứa giao | 24,4 (toàn bộ) và 24,3 (cửa sổ); giao 12,6 và 12,5 | slide ảnh dashboard dùng 24,3 và 12,5 (cửa sổ); slide kho dùng 24,4 và 12,6 |
| Điểm review theo mức trễ (biểu đồ Người 2) | ảnh: khoảng 4,3 / 3,8 / 3,3 / 2,2 / 1,8; kho: 4,29 / 4,03 / 3,29 / 2,10 / 1,70 | chốt số kho; chụp lại ảnh sau khi Người 2 sửa |
| Thẻ tooltip điểm trung bình | ảnh Người 2: 3,08; đúng: 4,09 | chốt 4,09; Người 2 sửa |
| Số bảng, quan hệ, measure Power BI | mô hình gốc 46 / 33 / 76; file tổng 47 / 35 / 99 | chốt số file tổng (MODEL_*) |
| Chủ điểm 5 (Seller) của Người 1 | TV1 có 6 chủ điểm; thiếu ảnh 3-2-6 cho chủ điểm 5 | Người 1 gửi hình |
| Điểm đơn trễ và review tiêu cực (docx Người 2, mục 4) | docx đọc từ ảnh DB2 cũ: Key Influencers 5,96×; điểm đơn trễ 2,27; review tiêu cực 14,6%; điểm theo mức trễ 4,3 / 3,8 / 3,3 / 2,2 / 1,8 | chốt ×5,56 và 4,29 / 4,03 / 3,29 / 2,10 / 1,70; điểm đơn trễ theo EDA 1,70; Người 2 sửa docx |
| Black Friday: gấp bao nhiêu lần (docx Người 2) | gấp 7,2 lần trung bình toàn kỳ (163 đơn/ngày) và gấp 6,6 lần trung bình 23 ngày đầu tháng 11 (178 đơn/ngày) | slide chọn một cơ sở: 6,6 lần so với 23 ngày đầu tháng 11, ghi rõ trên slide (BF_MULT) |
| Excel ToolPak (docx Người 2, mục 3.1.5) | docx: chưa có ảnh Excel thực chạy; thư mục ảnh có 3-1_toolpak_descriptive.png | đọc ảnh: 8 số (mean, median, std của price_total; mean, std của lead_days và review_score) khớp Python; slide ghi khớp |
| Phạm vi thống kê giá và lead time (docx Người 2) | bảng 3.1.2: giá trung bình 120,65, lead time 12,56 (theo dòng hàng); bảng ToolPak: giá đơn 138,22, lead time 12,43 (mẫu 5.000 đơn) | slide ghi rõ phạm vi từng số; không trộn |
| Bang MA giao trễ | DB2.md mục 8: 17,4%; DB3 và so-lieu-chot: 17,5% | slide DB3 dùng 17,5% (MA_LATE); slide EDA không nêu số MA |
| 462 và 463 (docx Người 2) | docx: deal chưa có seller trong OLTP 462/842; kho: 463 deal chốt chưa có đơn đầu | giữ 462 (seller chỉ có trong CRM); thêm câu phân biệt với 463 trên slide funnel |

## 5. `[__]` theo người

| Người | Slide | Nội dung cần |
| --- | --- | --- |
| Phú | s3-38 | Link Publish to web và ảnh QR: [__] Phú |
| Phú | s3-40 | Link Publish to web và video dự phòng: [__] Phú |
| Người 1 | s1-19 | Hình chủ điểm 5: [__] Người 1 |
| Người 3 | s3-33 | Nguyên nhân MA giao chậm 02/2018: [__] Người 3 (không đoán) |
| Người 4 | s5-04 | Dòng 3 (làm việc nhóm): [__] chờ nhóm bổ sung, xem mau-gop-y.md |

Ngoài `[__]` trong ô ghi chú: các slide `thieu` mà người nêu tên tự làm được (mục 3) chưa có nội dung; slide `cho_nguoi_2` chờ chữ của Người 2; slide `cho_anh` chờ ảnh chụp lại từ file tổng.
