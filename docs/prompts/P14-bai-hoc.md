# P14 – Bản nháp bài học tổng kết (vấn đề → con số → cách xử lý)

Chạy **sau P13a, trước P13**. Làm trên nhánh `phase/P14`, xong thì merge vào `main`. Không push nếu chưa được bảo.

## Mục đích
Thầy chấm "Bài học tổng kết" thành một cột riêng (nhóm khác được 3–4 điểm). Prompt này soạn sẵn **một bản nháp** để cả nhóm dựa vào rồi sửa, thêm, bớt:
- bài học lấy từ những gì đã xảy ra thật trong dự án: kho, ETL, EDA, dashboard, ghép file tổng;
- mỗi bài học có con số kiểm được.

## Ràng buộc
- **Khuôn bắt buộc** cho mỗi bài học:

  | Vấn đề | Con số | Cách xử lý | Lần sau |
  | --- | --- | --- | --- |
  | chuyện gì đã xảy ra | đo được bao nhiêu | đã làm gì | làm gì từ đầu |

- **Không bịa số.** Mỗi con số ghi nguồn (file và mục, hoặc truy vấn). Không tìm được nguồn thì bỏ bài học đó, hoặc để `[__]` và ghi "cần người … xác nhận".
- **Không sửa `.pbix`.** Muốn đọc file tổng thì copy sang thư mục tạm, giải nén, đọc `Report/definition` (PBIR). Measure lấy từ `powerbi/olist_base/*.tmdl` và `powerbi/measures.md`.
- Viết tiếng Việt, câu ngắn, không dùng câu khẩu hiệu.
- Không nhắc tên công cụ AI trong nội dung bài học.

## Nguồn
1. Bài học đã có sẵn:
   - `report/chapters/06-ket-luan.tex` (mục Bài học kinh nghiệm);
   - `slides/slide-script.md`, `slides/sections/05-tong-ket.tex`, `03-dashboard.tex` (frame S112, S144);
   - `huong-dan/05-nghiep-vu-nhap.md` mục 13 (giới hạn dữ liệu);
   - `huong-dan/phan-viec/Nguoi-4.md` mục 3 và 8.1.
2. Bài thành viên gửi:
   - `attach/Nguoi 3/goi-cho-Phu-nguoi3/noi-dung/GUI-NGUOI-4.md` mục 2 (5 bài học của Người 3);
   - `attach/Nguoi 1/TV1.docx` mục 2.2.6 (giới hạn dữ liệu);
   - phần của Người 2 sẽ bổ sung sau: để chỗ trống có ghi chú.
3. Handoff các phase (`handoff/*.md`): lỗi đã gặp và cách sửa (ETL, đối soát, nạp tăng dần, benchmark, lakehouse, API).
4. **Quá trình ghép file Power BI tổng** (`powerbi/DB_nhom_19_half_done.pbix`, `powerbi/SUA-DB3-FILE-TONG.md`). Các sự cố dưới đây đã xảy ra thật khi ghép, hãy kiểm lại trong file rồi đưa vào nhóm "Công cụ và làm việc nhóm":
   - Measure **trùng tên** giữa file riêng và file tổng: chép trang sang thì visual gọi bản cũ trong file tổng (Late rate và Avg lead days của DB3). Ví dụ có số: chọn cỡ XL, đúng phải ra 15,2 ngày và 9,5%, nhưng file tổng vẫn ra 12,5 ngày và 6,8%.
   - **Dim chỉ nối một fact:** `dim_product` chỉ nối `fact_order_item`, nên slicer ngành và cỡ hàng không lọc được measure trên `fact_order_fulfillment` và `fact_review`. Đã sửa bằng `TREATAS` qua `order_id`.
   - **Tử và mẫu lọc khác nhau:** khi chỉ sửa mẫu số của `% negative`, thẻ ra 1398,9%. Phải lọc cả tử lẫn mẫu.
   - **Bảng mart rời** (`v_review_vs_delay`, `v_seller_scorecard`, `v_seller_by_channel`) không nhận slicer và không drill-through được. Phải vẽ lại từ fact và dim.
   - **Copy/dán visual không mang theo cài đặt trang:** trang drill-through mất field drill-through; định dạng có điều kiện (fx) bị mất.
   - **Thuộc tính chỉ có ở một phần dữ liệu:** `business_segment` chỉ có ở deal đã chốt, nên lọc ngành nào thì tỷ lệ chốt MQL cũng ra 100%. Đã tắt tương tác slicer với các visual tính trên MQL.
   - **Display units:** thẻ GMV của một seller đặt đơn vị triệu nên luôn hiện 0.
   - **Tenant trường tắt Publish to web:** phải publish qua tenant khác, và publish đè (Replace) để giữ link và QR.
5. Các bài học chỉ số đã biết (kiểm lại số trước khi dùng):
   - GMV có hai cách đo (13,49 và 13,59 triệu BRL);
   - review đúng hạn 4,21 sửa thành 4,29 (thêm `is_delivered = 1`);
   - 380 so với 379 seller (khác phạm vi đơn);
   - hứa 24,4 ngày nhưng giao 12,6 ngày, nên đúng hạn 93,2% không phản ánh trải nghiệm;
   - cửa sổ 01/2017–08/2018 so với toàn bộ dữ liệu (13.449.529,68 và 13.494.400,74).

## Việc cần làm
Ghi vào `slides-pptx/nop/bai-hoc/`:

1. **`bai-hoc-nhap.md`**
   - 12–16 bài học, chia **3 nhóm**:
     - Chỉ số và định nghĩa;
     - Dữ liệu, ETL và thiết kế kho;
     - Công cụ (Power BI, Git, môi trường) và làm việc nhóm.
   - Mỗi bài học gồm:
     - tiêu đề là **câu kết luận có số**, ≤ 65 ký tự, ví dụ "Một KPI một định nghĩa: GMV lệch 0,1 triệu BRL";
     - bảng 4 cột theo khuôn;
     - nguồn số;
     - người liên quan (Người 1–4, Phú).
   - Đánh dấu **★ 6–8 bài đề xuất lên slide**: mỗi nhóm ít nhất 2 bài, ưu tiên bài có số rõ và bài thầy hay hỏi.
2. **`bai-hoc-slide.md`**
   - Nội dung cho 3–4 slide bài học, theo cách trình bày của nhóm 5 (`attach/Slide_Nhom05_DW_BI.pdf` trang 207–212): mỗi slide 3–4 dòng đánh số, mỗi dòng có tiêu đề ngắn ở trái và chi tiết có số ở phải.
   - Thêm slide "Kết quả đạt được": 4 thẻ số lớn, ví dụ số dòng, số fact + dim, số dashboard và measure, kết quả benchmark.
   - Thêm slide "Kiến thức nền tảng thu được": 5 mảng.
   - Mỗi slide có ghi chú người nói 2–3 câu.
3. **`mau-gop-y.md`**
   - Phiếu ngắn để từng người sửa: mỗi người đánh dấu Giữ / Sửa / Bỏ cho từng bài, và thêm tối đa 2 bài theo khuôn.
   - Có chỗ ghi tên người góp ý.
4. Xuất thêm **`bai-hoc-nhap.docx`** (python-docx) để gửi nhóm sửa trên Word. Nội dung giống `.md`.

## Kiểm tra
- Mỗi bài có đủ 4 cột, có ít nhất một con số, có nguồn.
- Không trùng ý giữa các bài. Hai bài cùng ý thì gộp.
- Tổng số bài và số bài ★ theo từng nhóm.

## Kết thúc
- Commit `slides-pptx/nop/bai-hoc/`, merge vào `main`.
- Handoff `handoff/2026-11-28-P14-bai-hoc.md`.
- Báo lại:
  - danh sách bài theo nhóm (đánh dấu bài ★);
  - bài nào thiếu nguồn hoặc cần người xác nhận.
