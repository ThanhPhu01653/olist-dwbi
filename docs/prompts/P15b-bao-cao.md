# P15b – Hoàn thiện báo cáo LaTeX theo nhận xét của thầy

Đọc trước: `CLAUDE.md`, `handoff/2026-12-29-chuyen-session.md`, `docs/prompts/P15a-slide-Le-Hien-Phu.md` (mục 3 là quyết định dùng chung), và `slides-pptx/nop/sua-sau-cham/` (`Phuc.md`, `PhuongAnh.md`).

**Hạn nộp: trước thứ Hai 04/01/2027.** Chạy song song với P15a, nên P15b dùng thư mục làm việc riêng và chỉ sửa trong `report/` và `figures/bao-cao/`.

## Quy tắc
- **Chỉ sửa chữ và hình trong báo cáo.** Không viết hay chạy lại pipeline, ETL, API, lakehouse; không đổi database, SQL của kho, file `.pbix`. Được chạy SELECT để kiểm số và script nhỏ để vẽ hình.
- Tạo worktree riêng: `git worktree add ../project-baocao -b phase/P15-bao-cao`. `attach/` và ảnh chưa commit không có trong worktree; đọc chúng từ thư mục dự án gốc, chép hình cần dùng vào `figures/bao-cao/`.
- Không chạy `bootstrap_report.py`, `gen_beamer.py`, `gen_pptx.py`, `export_latex.py`. Sửa bảng trong `report/tables/` thì sửa trực tiếp và ghi lại trong handoff.
- Không commit `.env`, `attach/`, `.pbix`. Không push khi Phú chưa đồng ý.
- Số lấy từ `slides-pptx/so-lieu-chot.xlsx` hoặc SELECT, ghi rõ phạm vi: toàn bộ dữ liệu hay giai đoạn 01/2017–08/2018.
- Không bịa trải nghiệm của thành viên. Chỗ chỉ con người biết thì để `\todo` và liệt kê.
- Hình trong báo cáo: chữ từ 9 pt sau khi chèn. Hình nào P15a đã vẽ lại thì dùng chung, không vẽ hai lần.

## Quyết định dùng chung
- **ODS** = hệ thống nguồn đang hoạt động (`oltp`, `crm`). Luồng: ODS → Staging (khu 1 chép nguyên trạng, khu 2 làm sạch) → Kho → Data mart → BI. Schema `ods` trong code là khu 2 của staging. Đặt bảng đối chiếu nhãn và schema ở đầu mục kiến trúc, vì phụ lục SQL vẫn dùng tên `ods.*`.
- Power BI đọc fact, dim của kho và view của mart, xuất qua 45 file CSV.
- Dashboard gọi DB1–DB5; DB5 là Thị trường Brazil, tên cũ D8.

## Thứ tự làm

Biên dịch và commit sau mỗi bước. Hết lượt thì dừng ở bước đang xong, ghi tiến độ.

### 1. Dimension (thầy cho 1 điểm) – `3-4-chieu-khai-niem.tex`
Tách hai phần:
- **Phân tích – hệ thống chiều khái niệm:** chỉ dùng tên nghiệp vụ, phân cấp và ví dụ thật; mỗi chiều trả lời câu hỏi nào. Không có tên `dim_*`, khoá, SCD.
- **Thiết kế – các bảng dimension:** một bảng tổng hợp gồm nhóm, bảng, mỗi dòng là gì, số dòng, loại SCD, fact sử dụng. Mười bảng chia sáu nhóm, mỗi bảng thuộc một nhóm:
  - Thời gian: `dim_date`
  - Địa lý: `dim_geography`
  - Đối tượng: `dim_customer`, `dim_seller`, `dim_sales_rep`
  - Sản phẩm: `dim_product`
  - Trạng thái, thanh toán: `dim_order_status`, `dim_payment_type`
  - Marketing: `dim_lead_origin`, `dim_lead_profile`
- Nếu slide của Phúc đã chia nhóm khác thì theo Phúc.
- Sửa số cũ: `dim_date` ghi 1.461 ngày, đúng là 1.828 dòng (1.827 ngày và một dòng Unknown).

### 2. Kiến trúc và ETL – `3-2-kien-truc.tex`, `3-3-etl.tex`
- Sửa ODS ở mọi chỗ trong `report/chapters/` và chú thích hình.
- Hình tổng quan dễ hiểu: năm vùng, có logo, khối cuối là năm dashboard kèm icon và câu hỏi trả lời.
- Bảng "Mỗi vùng để làm gì": giải thích dễ hiểu, ví dụ với một đơn hàng, công nghệ.
- Hình chi tiết của Phúc; mô tả OLTP → OLAP; bảng Power Query, Python, SQL kèm ảnh trước và sau.

### 3. Data model và ERD – `3-5-data-model.tex`, `2-5-erd-oltp.tex`
- Hình tổng quan phân biệt ngay fact và dim bằng màu, kích thước, vị trí. Sau đó từng star schema, rồi mô hình vật lý.
- ERD OLTP: một hình tổng thể, một hình rút gọn làm nổi các trường đi sang kho.

### 4. Lakehouse – `5-1-lakehouse.tex` (đang gần như trống)
- Mở đầu bằng vấn đề của kho hiện tại, rồi kiến trúc, triển khai, kết quả, DB1 trên Superset, hạn chế.
- Nguồn: `docs/LAKEHOUSE.md`, `handoff/2026-11-19-P10-*.md`, `figures/5-1_*`.
- Ghi "16/16 bảng khớp, 2 zip lệch tên thành phố do quy tắc chọn khi hoà điểm", không ghi "khớp 100%".

### 5. Dashboard – `4-dashboard.tex`, `5-2-thu-thap-api.tex`
- Chèn ảnh dashboard, bỏ các đoạn và khung ảnh lặp. Mỗi DB kể theo mạch: tình huống → bất thường → đào sâu → yếu tố đi kèm → hành động, dùng cùng nội dung với P15a.
- Mục riêng về xu thế, mùa vụ, dự báo.
- Không dùng ảnh tooltip DB2 có số 3,08, ảnh chi tiết seller ghi bang Acre, hay ảnh chi tiết bang chưa chọn MA cho nội dung về MA.
- Chèn link publish và mã QR; ảnh DB5 vào mục 5.2.

### 6. Khảo sát và khám phá dữ liệu – `2-1` đến `2-4`, `3-1`
- Lấy nội dung từ `attach/Nguoi 1/TV1.docx` và `attach/Nguoi 2/Bao_cao_Nguoi_2_Olist.docx`; áp dụng các sửa đổi trong `PhuongAnh.md` (thứ tự mục 2.1, bảng A8–A9, làm tròn). Docx mới hơn của Phương Anh thì dùng bản mới.
- Quy trình: bảng bước, chỉ số, khía cạnh, giá trị hiện tại, dashboard.
- Mỗi biểu đồ có bình luận: thấy gì, vì sao đáng chú ý, dẫn tới quyết định nào.
- Hai docx lệch số với bảng chốt thì theo bảng chốt.

### 7. Phần đầu và cuối
- Nháp lời mở đầu, kết luận, bài học (vấn đề → con số → cách xử lý → lần sau).
- Chương 1: viết gọn, tối đa 10 trang, chỉ trích nguồn có trong `refs.bib`.
- Điền bảng tự đánh giá theo những gì thật sự có trong báo cáo.
- Bảng điểm thành viên và chữ ký: để trống cho nhóm.

### 8. Kiểm tra và bàn giao
- `latexmk -xelatex main.tex`: không lỗi, không tham chiếu thiếu.
- Xem PDF từng trang có hình; không còn chữ "BẢN NHÁP".
- `\todo` còn lại chỉ là việc của người; lập danh sách kèm tên người.
- Viết `handoff/<ngày>-P15b.md`: số trang, đã sửa gì, còn gì, số nào đã đổi.
- Dừng, chờ Phú đọc trước khi merge.
