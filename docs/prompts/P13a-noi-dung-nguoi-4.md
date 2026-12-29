# P13a – Sinh sẵn nội dung phần Người 4 (Dashboard) để P13 dựng slide

Chạy **trước P14 và P13**. Làm trên nhánh `phase/P13a`, xong thì merge vào `main`. Không push nếu chưa được bảo.

## Bối cảnh
- Người 4 không làm được phần việc của mình. Nhóm đã dựng xong DB4 và ghép 4 dashboard vào `powerbi/DB_nhom_19_half_done.pbix` (file tổng).
- Phần của Người 4 trong slide là **chương Dashboard**:
  - tổng quan bộ dashboard, nguyên tắc thiết kế;
  - DB1–DB4, mỗi DB có: ảnh, câu chuyện, phát hiện và khuyến nghị, DAX chính;
  - thao tác OLAP, phân tích đi sâu, DAX cảnh báo, thư viện measure;
  - publish và QR, slide checklist.
- Hướng dẫn gốc của Người 4: `huong-dan/phan-viec/Nguoi-4.md` (mục 4–7 và phụ lục).
- Prompt này **chỉ viết nội dung** (markdown), không sinh pptx. P13 sẽ đọc kết quả ở `slides-pptx/nop/Nguoi-4/`.
- **Mọi ảnh dashboard đều chụp lại** từ file tổng sau khi nhóm góp ý xong, kể cả ảnh thành viên đã gửi. Không dùng ảnh dashboard cũ nào; chỉ xem để hiểu bố cục. Vì vậy:
  - mọi chỗ cần ảnh ghi **tên file cố định** trong thư mục `slides-pptx/anh-dashboard/`;
  - P13 dùng ảnh nếu đã có, chưa có thì để khung chờ;
  - sau này chỉ cần thay file ảnh rồi chạy lại bước sinh pptx.

## Ràng buộc
- **Không sửa file `.pbix` nào.** Muốn đọc file tổng thì copy sang thư mục tạm ngoài repo, giải nén (`.pbix` là zip), rồi đọc `Report/definition/pages/*/page.json` và `visuals/*/visual.json` (định dạng PBIR).
- `DataModel` bị nén XPress9, không đọc được. Measure và quan hệ thì lấy ở `powerbi/olist_base/olist_base.SemanticModel/definition/*.tmdl` và `powerbi/measures.md`.
- **Không bịa số.** Mọi con số lấy từ một trong các nguồn sau:
  - `huong-dan/dashboards/DBx.md` mục 8 (insight) và mục 9 (giá trị kỳ vọng);
  - `powerbi/measures.md`;
  - handoff;
  - bài thành viên đã gửi trong `attach/`;
  - truy vấn kho (nếu kết nối được database qua `.env`).

  Ghi nguồn cạnh mỗi số. Số tìm không ra thì để `[__]`.
- **Phạm vi số:**
  - slide đặt ảnh dashboard dùng số cửa sổ 01/2017–08/2018 và ghi rõ phạm vi;
  - slide tổng quan kho dùng số toàn bộ dữ liệu.
- Tiêu đề biểu đồ là cụm danh từ có đơn vị, **không dùng dạng câu hỏi**.
- Không commit `attach/`, `.pbix`, `.env`.

## Nguồn cần đọc
1. `huong-dan/dashboards/DB1.md` … `DB4.md`, `README.md` (ma trận checklist).
2. `huong-dan/phan-viec/Nguoi-4.md`, `huong-dan/phan-viec/README.md` (phân công, ma trận checklist), `huong-dan/04-cau-hoi-van-dap.md` (Q33–Q38, Q-D1–Q-D7).
3. Bài thành viên trong `attach/`:
   - `attach/Nguoi 3/goi-cho-Phu-nguoi3/noi-dung/GUI-NGUOI-4.md`: nhận xét có số cho 4 ảnh DB3, và 5 bài học;
   - `attach/Nguoi 1/TV1.docx`: phần DB1, KPI và cây phân tích dashboard ở mục 2.3;
   - `attach/Nguoi 2/ảnh/4_DB2_*.png`: nội dung chữ của Người 2 **sẽ bổ sung sau**. Phần DB2 tạm viết từ `DB2.md`, đánh dấu `chờ Người 2`.
4. File tổng `powerbi/DB_nhom_19_half_done.pbix` (đọc bản sao):
   - danh sách trang;
   - số visual, slicer, loại biểu đồ mỗi trang;
   - trang drill-through, tooltip;
   - visual Key Influencers, đường dự báo;
   - tiêu đề visual.
5. `powerbi/olist_base/README.md`, các file `.tmdl`: số bảng, số quan hệ, số measure, measure `Color …`.
6. Cách trình bày tham khảo: `attach/nhom5-tham-khao/` (ảnh xem trước, trang 150–183 là phần Dashboard). **Chỉ học cách trình bày**, không chép chữ hay số.

## Việc cần làm
Ghi vào `slides-pptx/nop/Nguoi-4/`, mỗi mục một file `.md`. Đầu mỗi file có bảng "slide đề xuất": tiêu đề ≤ 65 ký tự, cách (Nói kỹ / Vừa / Lướt), hình, nguồn số.

1. **`01-tong-quan-dashboard.md`**
   - **Bảng thống kê bộ dashboard theo loại**, đếm thật từ file tổng: DB1 dòng thời gian có dự báo, DB2 vận hành và thống kê (Key Influencers), DB3 OLAP, DB4 vận hành funnel. Mỗi DB ghi số trang (chính, drill-through, tooltip), số visual, số slicer, loại biểu đồ.
   - Ghi chú D8 thuộc chương 5 (Phú).
   - **Nội dung "bản đồ bộ dashboard"** để P13 vẽ bằng shape (không cần draw.io):
     - 4 khối, mỗi khối có: loại, câu hỏi chính, KPI chính kèm số, người dùng, số trang;
     - liên kết drill-through (DB3 → Chi tiết bang, DB4 → Chi tiết seller), tooltip;
     - dùng chung một mô hình (số bảng, quan hệ, measure).
   - **Nguyên tắc thiết kế:**
     - khuôn chung mỗi DB một trang: thanh tiêu đề, nút chuyển trang, slicer, 4–6 thẻ, khoảng 6 biểu đồ;
     - đỏ chỉ để cảnh báo;
     - định dạng số;
     - bộ lọc InWindow cho mọi trang.
   - **Mô hình Power BI:** số bảng, quan hệ, measure; role-playing date bằng `USERELATIONSHIP`.
2. **`02-DB1.md` … `05-DB4.md`**: mỗi DB đủ 4 khối theo cách nhóm 5 trình bày (slide 153–176 của PDF):
   - **Ảnh:** tên file cố định `4_DBx_ca_trang.png`, cộng ảnh phụ (drill-through, tooltip, Key Influencers, dự báo).
   - **Câu chuyện:**
     - hộp *Tình huống*: ai, khi nào, cần quyết định gì;
     - 3–4 *điểm đánh số* trên ảnh: vị trí visual (theo toạ độ trong `visual.json`, quy ra tỷ lệ % chiều rộng và cao trang) và câu trả lời có số.
   - **Phát hiện và khuyến nghị:**
     - 3–4 dòng, mỗi dòng: nhãn đậm → con số → ý nghĩa;
     - một hộp *Quyết định* gồm 2–3 hành động.
   - **DAX chính:** 2–3 measure tiêu biểu, chép từ `measures.md`, kèm một dòng giải thích.

   Nguồn số theo từng DB:
   - DB3: lấy từ `GUI-NGUOI-4.md`;
   - DB4: lấy `DB4.md` mục 8;
   - DB1: lấy `DB1.md`, có đối chiếu `TV1.docx`;
   - DB2: lấy `DB2.md`, đánh dấu `chờ Người 2`.
3. **`06-olap-di-sau.md`**
   - **Thao tác OLAP:** 4 ảnh (roll-up / drill-down Vùng → Bang → Thành phố, slice, dice). Mỗi ảnh có tên file và một câu có số.
   - **Phân tích đi sâu 4 bước** theo khuôn nhóm 5 (slide 178–181): phát hiện bất thường → lọc bằng slicer → drill-through → nguyên nhân và hành động.
     - Chọn một câu chuyện có số thật trong dữ liệu nhóm. Gợi ý: phí vận chuyển Nordeste 21,7% → MA 26,2% → São Luís, theo `GUI-NGUOI-4.md`.
     - Có bảng *Cách thiết lập* 3 bước.
4. **`07-dax-canh-bao-measure.md`**
   - **DAX cảnh báo:** các measure `Color …` cùng ngưỡng; các bước gắn fx.
   - **Thư viện measure:** đếm measure theo thư mục (display folder) trong `_Measures.tmdl`.
5. **`08-publish-checklist.md`**
   - **Publish và QR:** để khung chờ link và QR (Phú đang lo publish qua tenant khác). Ghi các bước publish.
   - **Bảng checklist 4 dashboard**: điền theo những gì đọc được trong file tổng. Mục nào không tự kiểm được (ví dụ số khớp kỳ vọng) thì để ☐ và ghi "cần bấm thử".
6. **`09-ghi-chu-nguoi-noi.md`**
   - Lời nói cho khoảng 7 slide của Người 4 (khoảng 9 phút), theo thứ tự ở mục 5 của `Nguoi-4.md`: bản đồ → demo DB1 → DB2 → DB3 → DB4 → checklist và QR → (bài học do P14 lo).
   - Mỗi slide 2–4 câu, có số.
7. **`danh-sach-anh-can-chup.md`**
   - Bảng ảnh cần chụp từ file tổng: tên file, trang, thao tác trước khi chụp (slicer nào, chuột phải đâu), ai chụp.
   - Gộp mọi ảnh mà các file trên trỏ tới, gồm DB1–DB4, trang drill-through, tooltip, Key Influencers, dự báo, 4 ảnh OLAP, ảnh đi sâu, và cả D8 (`4_D8_mot_trang.png`).
   - Cách chụp chung: Power BI Desktop, View → Fit to page, ẩn khung Filters/Visualizations; ưu tiên **File → Export → PDF** rồi xuất PNG ≥ 1920 px chiều ngang (nét hơn chụp màn hình); không chọn slicer trừ khi bảng ghi khác.
   - Cột cuối: ai chụp (mặc định Nhi).

## Kiểm tra trước khi kết thúc
- Mỗi số có nguồn. Không còn số mâu thuẫn giữa các file.
- Đếm `[__]` và `chờ Người 2`.
- Tiêu đề slide ≤ 65 ký tự.

## Kết thúc
- Commit `slides-pptx/nop/Nguoi-4/` (không commit ảnh lớn hơn 5 MB). Merge vào `main`.
- Handoff ngắn `handoff/2026-11-28-P13a-nguoi-4.md`.
- Báo lại:
  - danh sách file;
  - số slide đề xuất theo mức;
  - các chỗ `[__]`;
  - danh sách ảnh cần chụp.
