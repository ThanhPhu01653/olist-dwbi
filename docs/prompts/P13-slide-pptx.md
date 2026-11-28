# P13 – Dựng bộ slide PowerPoint (.pptx) từ bài nhóm đã gửi

Làm trên nhánh `phase/P13`, commit sau từng bước. Xong thì merge vào `main`. Không push nếu chưa được bảo.

**Không xoá** `slides/` (bộ Beamer cũ) và `report/` (báo cáo LaTeX vẫn dùng cho giai đoạn 2).

**Thứ tự chạy:**
1. P13a: sinh nội dung Người 4;
2. P14: bản nháp bài học;
3. P13 (prompt này).

P13 **dừng sau bước 1** để nhóm duyệt khung. Sau đó mới làm bước 2–4.

---

## 0. Bối cảnh và quyết định đã chốt

- **Bỏ Beamer**, chuyển sang **.pptx do script sinh ra từ repo**. Thành viên không sửa file pptx, chỉ gửi **ảnh và nội dung**.
- **Thời lượng 30–35 phút**, kể cả demo khoảng 2 phút. Tính theo ba mức:
  - Nói kỹ: 30 giây;
  - Vừa: 12 giây;
  - Lướt: 4 giây.

  Nếu vượt thì chuyển Vừa → Lướt, hoặc đưa sang phụ lục.
- **Ảnh dashboard:** mọi ảnh dashboard (DB1–DB4, D8, gồm trang drill-through, tooltip, OLAP và đi sâu) **đều sẽ chụp lại** từ file tổng `powerbi/DB_nhom_19_half_done.pbix` sau khi nhóm góp ý xong.
  - **Không dùng** ảnh dashboard cũ nào (`attach/Nguoi 2/ảnh/4_DB2_*`, `figures/human_takes/`, ảnh trong `TV1.docx`, ảnh trong `slides/`…). Chỉ dùng chúng để hiểu bố cục.
  - Mọi slide ảnh dashboard đặt **khung chờ** có tên file cố định, trỏ vào một thư mục duy nhất `slides-pptx/anh-dashboard/`. Tên file theo `slides-pptx/nop/Nguoi-4/danh-sach-anh-can-chup.md` (P13a sinh).
  - Vòng tròn số trên slide *Câu chuyện* đặt theo toạ độ tỷ lệ %. Khi ảnh thật vào, vòng tròn vẫn đúng chỗ, nếu ảnh chụp cả trang và đúng khung 16:9.
- **Giao diện có sẵn, không thiết kế lại** (mọi thứ nằm trong `slides-pptx/template/`):
  - màu: tím pastel (`7E66B8` nền, `6F55A8` chữ nhấn, `3A2C5E` chữ đậm), nhấn vàng pastel `F2C46D`;
  - `slides-pptx/template/Olist_Nhom19_template.pptx` có 9 layout: BIA, CHUYEN_PHAN, NOI_DUNG, NOI_DUNG_KL, HINH, HINH_KL, HAI_COT_KL, PHU_LUC, CAM_ON;
  - placeholder: `muc`, `tieu_de`, `noi_dung` / `cot_trai`, `chu_thich`, `ket_luan`, `phan`;
  - `layout_spec.json`: idx của placeholder, vùng tự do, màu, cỡ chữ;
  - `assets/`: ảnh nền, panel, viên (pill), logo HUST, dùng lại khi vẽ;
  - `Olist_Nhom19_giao_dien_mau.pptx` / `.pdf`: 12 slide mẫu (bìa, thành viên, mục lục 5 thẻ, chuyển phần, hộp điểm nhấn, sơ đồ shape, hình + chú thích, bảng, thẻ số, hộp code DAX, phụ lục, cảm ơn).

  Muốn đổi giao diện thì sửa `build.js` (hoặc `apply_theme.js` nếu chỉ đổi màu), rồi chạy `python make_shapes.py`, `node build.js`, `python fix_names.py`. Không sửa tay template.
- **Phân công nói** (theo `huong-dan/phan-viec/README.md`):

  | Người | Phần nói |
  | --- | --- |
  | Phú | mở đầu, mở rộng (Lakehouse, API, D8), kết luận |
  | Người 1 | khảo sát 2.1–2.3, DB1 |
  | Người 2 | dữ liệu nguồn, ERD, khám phá dữ liệu, DB2 |
  | Người 3 | kiến trúc, ETL, chiều khái niệm, data model, DB3 |
  | Người 4 | phần Dashboard và bài học |

  Ghi `nguoi` cho từng slide theo bảng này.

## 1. Nguồn nội dung (đọc hết trước khi làm)

**Bài thành viên đã gửi.** Đọc thẳng trong `attach/`, không chuyển file đi:

| Người | Thư mục | Ghi chú |
| --- | --- | --- |
| Người 1 | `attach/Nguoi 1/`: `TV1.docx` (2.1 khảo sát → 2.3 KPI và cây phân tích dashboard, 15 hình nhúng) và các ảnh `3-2-*` (BPMN, BMC, cây nghiệp vụ, chủ điểm, cây yêu cầu) | Ảnh rời nét hơn ảnh trong docx thì dùng ảnh rời |
| Người 2 | `attach/Nguoi 2/ảnh/`: taxonomy, data flow, ERD gạch chân, OLTP → OLAP, ToolPak (ảnh DB2 trong đó sẽ chụp lại, không dùng) | **Nội dung chữ sẽ bổ sung sau** (xem mục 6) |
| Người 3 | `attach/Nguoi 3/goi-cho-Phu-nguoi3/`: đọc `00_DOC-TRUOC.md` trước. Dàn ý 39 slide ở `noi-dung/DAN-Y-SLIDE-NGUOI-3.md`, báo cáo ở `BAO-CAO-NGUOI-3.md`, hình ở `hinh/` (không dùng `hinh/bao-cao/` cho slide). Thư mục `dashboard/` (ảnh DB3) **chưa có** trong attach; ảnh DB3 sẽ chụp lại từ file tổng | Gói này đã rà soát ngày 27/11; số đã đối chiếu với kho |
| Người 4 | `slides-pptx/nop/Nguoi-4/` (do P13a sinh) | |
| Bài học | `slides-pptx/nop/bai-hoc/` (do P14 sinh) | Nhóm có thể đã sửa sau khi góp ý: dùng bản mới nhất |
| Phú | `slides/sections/00-mo-dau.tex`, `04-mo-rong.tex`, `05-tong-ket.tex`, handoff P9, P10, `huong-dan/dashboards/D8.md` | Ảnh D8 cũng chụp lại: khung chờ `slides-pptx/anh-dashboard/4_D8_mot_trang.png` |

**Nguồn bổ trợ:** dùng khi bài thành viên thiếu, và để đối chiếu số.
- `slides/sections/*.tex`: nội dung đã kiểm qua P12–P12g.
- `handoff/`, `report/`, `huong-dan/dashboards/DBx.md`, `powerbi/measures.md`.

**Khung phương pháp:** `attach/huong-dan-lam-slide.md`. Dùng cấu trúc 6 phần, công thức số slide, khung chi tiết mục 4, checklist mục 6. Đây là hướng dẫn của nhóm khác: chỉ học cách làm, không chép câu, ví dụ hay số liệu Synthea.

**Cách trình bày tham khảo:** slide nhóm 5 (213 trang).
- **Dùng bản trích sẵn** `attach/nhom5-tham-khao/`:
  - `danh-sach-trang.md`: tiêu đề và dòng đầu của cả 213 trang;
  - `xem-truoc-01.png` … `10.png`: 60 trang tiêu biểu, 6 trang mỗi ảnh, có ghi số trang. Mở từng ảnh để xem bố cục.
- PDF gốc `attach/Slide_Nhom05_DW_BI.pdf` có thể không mở được trên máy này. Không cần mở khoá.
- **Chỉ học cách trình bày**, không chép câu, số hay hình.
- `attach/dont do this/` là ví dụ cần tránh (nhóm 11, 15 bị trừ điểm). Xem `checklist.jpg` và `diem.jpg` để biết vì sao.

## 2. Học cách trình bày của nhóm 5 (áp dụng bằng giao diện tím của nhóm mình)

Những điểm làm nên chất lượng bộ slide nhóm 5, cần làm tương đương:

1. **Khung trang nhất quán:**
   - tên nhóm ở góc trên trái, tiêu đề đậm căn trái;
   - chân trang trái ghi "Phần N · tên phần", chân trang phải là viên số "x / tổng".

   Template của mình đã có `muc`, `phan`. Thêm số trang dạng "x / tổng".
2. **Mở đầu 4 slide:**
   - bìa có chủ đề lớn và 2 viên "Thực hiện / Giảng viên";
   - thành viên;
   - mục lục 5 thẻ đánh số;
   - mục tiêu (một hộp câu mục tiêu tổng quát + 5 thẻ icon).
3. **Mỗi quy trình 2 slide:** sơ đồ BPMN (Nói kỹ), rồi bảng *Mô tả quy trình* (bước – dữ liệu sinh ra – KPI).
4. **Bảng chủ điểm 3 cột** (chủ điểm | chỉ số | khía cạnh), rồi mỗi chủ điểm 1 slide Lướt.
5. **Thẻ số lớn** cho quy mô:
   - tổ chức giả định: bản đồ + 4 thẻ;
   - quy mô dữ liệu;
   - kết quả đạt được.
6. **Slide EDA:** biểu đồ bên trái, 2–3 gạch đầu dòng có **số in đậm** bên phải.
7. **Before–After:** ảnh trước/sau có shape khoanh, kèm danh sách "Các thay đổi". Ít nhất 4 bảng.
8. **Kiến trúc:** các cột tầng tô màu, có logo công nghệ, ghi tên fact/dim/mart/dashboard cụ thể.
9. **Bảng KPI:** các cột nhóm KPI tô màu khác nhau, mã KPI ngắn (V1, T1…).
10. **Tổng quan dashboard:** lưới thẻ màu, mỗi thẻ có tên DB, câu hỏi in nghiêng, 3–4 gạch đầu dòng. Dưới cùng có viên tóm tắt (số DB, số measure, nguồn).
11. **Mỗi dashboard 3–4 slide:**
    - **ảnh** cả trang (Nói kỹ);
    - **Câu chuyện:** hộp *Tình huống* có icon; ảnh dashboard đặt các **vòng tròn số 1–4** đè lên visual; cột phải là 4 phát hiện đánh số khớp vòng tròn;
    - **Phát hiện và khuyến nghị:** hộp *Kết luận từ dashboard* (nhãn đậm → số → ý nghĩa), rồi hộp *Quyết định* nổi màu nhấn;
    - **DAX chính:** hộp code nền tối bên trái, các bước gắn vào visual bên phải.
12. **Phân tích đi sâu 4 slide:** cách dò → slicer → drill-through (3 ô nối mũi tên + "Cách thiết lập" 3 bước) → bảng *Phát hiện – Nguyên nhân – Hành động*.
13. **Publish:** 4 bước đánh số; slide link + QR riêng.
14. **Tổng kết:**
    - 4 thẻ số kết quả, kèm một dải "Mở rộng";
    - bảng đối chiếu yêu cầu;
    - 5 mảng kiến thức;
    - bài học dạng dòng đánh số (tiêu đề | chi tiết có số);
    - hạn chế | hướng phát triển (2 cột);
    - cảm ơn.

Quy mô nhóm 5: 213 slide trong khoảng 40 phút (P0 4, P1 59, P2 86, P3 34, P4 22, P5 8). Phần lớn là slide Lướt.

Mình có 30–35 phút: tính số slide theo công thức ở mục 3 của khung md, và kiểm giờ theo ba mức.

## 3. Chỗ khác nhóm 5 hoặc khung md: giữ cách của nhóm mình
- **Tương quan giữa các measure:** dùng Spearman (P12c), không dùng Pearson. Tương quan phân loại–phân loại: χ² → Cramér's V → Theil's U; OR giao trễ → review tiêu cực 16,3. MCA đưa vào phụ lục.
- **Dashboard:** mỗi DB 1 trang (cộng trang drill-through, tooltip ẩn). DB1 giữ Forecast, DB2 giữ Key Influencers.
- **Chủ đề mở rộng có hai phần:** Lakehouse (5.1) và Thu thập API (5.2) kèm D8. Mỗi phần theo khung: lý thuyết → thiết kế → triển khai → thử nghiệm → so sánh → đánh giá. Gọn hơn mức 15–25 slide khung gợi ý.
- **Tiêu đề slide:** tên mục theo checklist của thầy + kết luận ngắn, ≤ 65 ký tự. Tiêu đề biểu đồ là cụm danh từ có đơn vị, không dùng dạng câu hỏi.
- **Chỉ nói cái lớn:** lỗi nhỏ và quyết định nhỏ để ở ghi chú hoặc phụ lục.
- **Phạm vi số:**
  - slide có ảnh dashboard dùng số cửa sổ 01/2017–08/2018 và ghi rõ phạm vi;
  - slide tổng quan kho dùng số toàn bộ dữ liệu (GMV 13.494.400,74; cửa sổ 13.449.529,68; 98.199 đơn).

## Bước 1 – Số liệu chốt và khung slide (DỪNG sau bước này để nhóm duyệt)
1. **`slides-pptx/so-lieu-chot.xlsx`:** mỗi con số trên slide là một dòng gồm mã (ví dụ `GMV_TOTAL`), giá trị, đơn vị, phạm vi (toàn bộ / cửa sổ), nguồn.
   - Lấy từ handoff, `measures.md` (mục kỳ vọng), `report/tables/` và bài thành viên.
   - **Số thành viên ghi** thì đối chiếu với nguồn. Lệch thì ghi cả hai số và đánh dấu.
2. **`slides-pptx/khung.yaml`:** mỗi slide một mục, gồm các trường:
   - `id`, `phan` (0–5), `muc_nho`, `tieu_de`;
   - `bo_cuc`: tên mẫu trình bày ở mục 2 (ví dụ `cau_chuyen_dashboard`, `the_so`, `bpmn_mo_ta`);
   - `y`, `hinh` (đường dẫn thật trong `attach/` hoặc `figures/`; chưa có thì `[__]` kèm tên file dự kiến), `ket_luan`, `ghi_chu`;
   - `nguoi`, `cach`, `giay`, `muc_bc`, `nguon` (file thành viên nào);
   - `trang_thai`: `du` / `thieu` / `cho_nguoi_2` / `cho_anh`.

   Con số viết dạng `{MA}`. Phụ lục (từ `99-du-phong.tex`) để cuối file, cách Lướt, không tính giờ.
3. **Ghép bài:** lập bảng *file thành viên → slide*.
   - Nội dung thành viên không vào slide nào thì ghi lý do (trùng, quá chi tiết → phụ lục).
   - Mục khung yêu cầu mà chưa ai gửi:
     - **tự làm được từ repo** thì tự làm: trường dữ liệu từng bảng, bảng quan hệ khoá, dung lượng cập nhật mới, lựa chọn fact, thuộc tính dẫn xuất, `dim_date`, cây KPI, DAX cảnh báo, thư viện measure, mapping;
     - **chỉ người làm được** thì để `[__]` và ghi tên người.
4. **`slides-pptx/khung.xlsx`:** một dòng mỗi slide, có cột Trạng thái, SUM cột Giây, tổng phút theo phần và theo người.
5. **Dừng.** Báo lại:
   - số slide theo phần, theo mức và theo người, tổng phút;
   - bảng ghép bài;
   - chỗ số lệch;
   - danh sách `[__]` theo người.

## Bước 2 – Sinh .pptx (`scripts/gen_pptx.py`, python-pptx trong `.venv`)
- Tách **nội dung** (`khung.yaml` + `so-lieu-chot.xlsx`) khỏi **dựng hình** (`gen_pptx.py`). Đổi ảnh hoặc sửa câu chữ thì chỉ chạy lại `gen_pptx.py`, không chạy lại cả P13.
- `gen_pptx.py`:
  - mở template, thêm slide theo layout, điền placeholder theo idx;
  - vẽ mỗi `bo_cuc` ở mục 2 bằng một hàm riêng (thẻ số, câu chuyện dashboard có vòng tròn số, hộp quyết định, before–after, bảng KPI nhiều cột màu, lưới thẻ dashboard, đi sâu 3 ô mũi tên…), giống phong cách file mẫu;
  - nội dung dài hơn vùng thì tách slide, **không thu nhỏ chữ**;
  - ghi chú người nói vào Notes;
  - **ảnh chưa có:** vẽ khung chờ có tên file. Khi thả file đúng tên vào thư mục ảnh rồi chạy lại, ảnh tự vào chỗ.
- **Khổ và chữ:** 16:9 (13,333 × 7,5 inch), font Arial. Tiêu đề 28 pt, thân bài ≥ 18 pt, bảng ≥ 14 pt, nguồn 11 pt.
- **Chống răng cưa:**
  - **sơ đồ khối đơn giản** (≤ 12 khối) vẽ bằng shape thật: pipeline, phễu, data flow tổng quan, bản đồ bộ dashboard (theo `slides-pptx/nop/Nguoi-4/01-tong-quan-dashboard.md`), cây KPI;
  - **biểu đồ** vẽ lại bằng `scripts/slide_fig.py` đúng kích thước ô, 300 dpi;
  - **bảng** là bảng PowerPoint thật;
  - **ảnh chụp** không phóng vượt độ phân giải gốc. Ảnh dưới 250 ppi tại kích thước đặt thì vẫn đặt, nhưng liệt kê để chụp lại.
  - Sơ đồ draw.io thành viên gửi dạng PNG: ưu tiên bản `drawio/slide/` hoặc PNG lớn nhất.
- Mỗi hình có số và chú thích ("Hình 3.4. …"); mỗi biểu đồ có 1–2 câu nhận xét.
- Kết quả: `slides-pptx/Olist_Nhom19.pptx`. Không commit nếu nặng hơn 20 MB; ghi đường dẫn vào handoff.

## Bước 3 – Kiểm tra (bắt buộc)
1. **`scripts/kiem_tra_pptx.py`:**
   - tiêu đề ≤ 65 ký tự;
   - thân bài ≥ 18 pt, bảng ≥ 14 pt;
   - không có shape ra ngoài slide hay đè footer;
   - ước lượng tràn chữ;
   - ảnh ≥ 250 ppi;
   - không còn `{MA}` chưa thay;
   - đếm `[__]` theo người;
   - tổng giờ trong khoảng 30–35 phút (phụ lục không tính).
2. **Xem bằng mắt:**
   - có `soffice` thì xuất PDF → PNG, ghép ảnh xem trước, mở từng trang kiểm tra;
   - không có thì dừng và báo, **không tự cài**.
3. **Đối chiếu checklist** mục 6 của khung md và barem của thầy (`attach/chamdiem.jpg`, `attach/muctieu.jpg`): bảng có / thiếu, kèm số slide.
4. **So với nhóm 5:** mỗi mẫu trình bày ở mục 2 đã có slide nào dùng. Mẫu nào chưa dùng thì nêu lý do.

## Bước 4 – Cập nhật khi có thêm bài (chạy lại một phần)
- **Người 2 gửi nội dung chữ** (sẽ đặt ở `attach/Nguoi 2/`): chỉ cập nhật các slide có `trang_thai: cho_nguoi_2` và số liệu liên quan, rồi chạy lại `gen_pptx.py` và kiểm tra. Không dựng lại slide của người khác.
- **Ảnh dashboard chụp lại** (sau khi nhóm góp ý): thả ảnh đúng tên vào `slides-pptx/anh-dashboard/`, chạy lại `gen_pptx.py` và `kiem_tra_pptx.py`. Báo những khung chờ còn trống.
- **Bài học sau góp ý:** cập nhật từ `slides-pptx/nop/bai-hoc/`.

## Kết thúc
- Commit (không commit `attach/`, `.pbix`, `.env`), rồi merge.
- Handoff `handoff/2026-11-28-P13-pptx.md`.
- Báo lại:
  - số slide theo phần, mức, người; tổng phút;
  - `[__]` theo người; chỗ số lệch;
  - kết quả kiểm tra;
  - 6–8 ảnh xem trước tiêu biểu: bìa, sơ đồ shape, câu chuyện dashboard, bảng KPI, thẻ số, bài học;
  - chỗ khác nhóm 5 hoặc khung md và cách đã xử lý.

## Tiết kiệm quota
- Chạy **một lần** khi đủ bài; bổ sung sau thì dùng bước 4.
- Việc máy móc (đọc docx, đếm, xuất PNG, kiểm tra) có thể giao cho model nhẹ hơn.
