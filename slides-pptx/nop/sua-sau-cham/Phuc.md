Các phần của nhóm bị ảnh hưởng khi sửa phần Kiến trúc (Người 3 – Phúc)
Cập nhật: 22/12/2026. Đối chiếu với Olist_Nhom19_final.pptx (203 slide) và repo olist-dwbi (commit 48b05d9, 27/11).
Số slide đã thay đổi (22/12): bản sửa của Phúc (Olist_Nhom19_final_sua_Nguoi3.pptx) nay có 207 slide. Hai thay đổi trong phần của Phúc:
Phần ETL: bỏ 2 slide mapping mức bảng (109–110 cũ), thay bằng 7 slide mapping mức cột OLTP → OLAP (slide 109–115), học theo cách trình bày của nhóm 3 kỳ trước (được 5/5 mục ETL).
Phần Data model: bỏ slide "Thời gian dựng lại theo bước" (136 cũ) vì trùng slide "Thời gian dựng lại" ở cuối phần ETL.
Vì vậy:
Slide 1–108 giữ nguyên số.
Slide 111–135 của bản final lùi 5.
Mọi slide từ 137 của bản final trở đi lùi 4: slide 137 cũ (đầu phần của bạn tiếp theo) nay là 141, slide 203 cũ nay là 207. Ô số trang "N / 207" đã được đánh lại trên toàn deck.
Các bạn kiểm tra lại mọi chỗ nhắc số slide (kịch bản, ghi chú, mục lục, file chia việc). Trong bảng dưới, số slide ghi theo bản 207 slide, kèm số cũ trong ngoặc.
1. Thay đổi đã làm ở phần Kiến trúc
Thầy nhận xét kiến trúc chưa hợp lý. Theo bài giảng (Bài 4 slide 17, 35, 36, 39; giáo trình mục 1.5.1), luồng chuẩn có 5 vùng:
ODS (nguồn dữ liệu hoạt động) → Staging (sao chép + làm sạch, tích hợp) → Kho dữ liệu → Data mart → BI
ODS là dữ liệu nguồn đang hoạt động (ở nhóm mình là oltp và crm), đứng trước staging.
Làm sạch và tích hợp diễn ra trong vùng staging.
Code không đổi. Schema ods trong PostgreSQL được gọi là khu 2 (làm sạch) của vùng Staging. Các bảng stg_* là khu 1 (bản sao thô).
Số liệu không đổi: nguồn 1.559.764 dòng = khu 1; khu 2 có 1.559.722 dòng; 42 dòng bị loại.
Trước đây deck viết "Staging → ODS → DW", tức dùng chữ ODS với nghĩa lớp làm sạch. Cách viết này nay mâu thuẫn với slide 92–96 mới.
2. Slide của các bạn cần sửa cho thống nhất
Slide	Người	Hiện tại	Đề xuất sửa
61 – Data flow đề xuất	Lê	Slide: "OLTP và CRM → Staging → ODS → DW → Data Mart → Power BI". Ghi chú: "nạp vào staging nguyên trạng, sau đó sang ODS để chuẩn hoá… Từ ODS, dữ liệu được nạp vào kho… Power BI đọc từ data mart."	Slide: "ODS (OLTP, CRM) → Staging (sao chép, làm sạch) → Kho dữ liệu → Data mart → Power BI". Ghi chú: "Dữ liệu từ hệ thống nguồn đang hoạt động (OLTP, CRM) được chép nguyên trạng vào khu 1 của staging, sau đó làm sạch, chuẩn hoá ở khu 2 của staging, rồi nạp vào kho…". Câu "Power BI đọc từ data mart" xem mục 3.Quan trọng nhất, vì slide này mâu thuẫn trực tiếp với slide 92.
65 – Nguồn nuôi dimension và fact	Lê	Trong hình, hai khung có tiêu đề "ODS" (cột giữa nguồn và dimension, cột giữa dimension và fact) chứa các bảngods.*.	Đổi tiêu đề khung thành "Staging – khu làm sạch (schema ods)". Tên bảngods.* giữ nguyên vì là tên thật trong code. Phải sửa trong file hình gốc.
69 – Lỗi dữ liệu	Lê	"xử lý và ghi nhận tại ODS"; ghi chú "được xử lý và ghi lại ở ODS".	"xử lý tại vùng staging (khu làm sạch), ghi nhận vào etl_log".
193 (cũ 189) – Thu thập dữ liệu qua API	Phú	"Dữ liệu ngoài vào kho qua landing zone, staging, ODS như dữ liệu nguồn"; "Staging api nạp bản ghi có mã lô, rồi ODS và ghép đô thị".	"… qua landing zone, staging (chép, rồi làm sạch) như dữ liệu nguồn"; "Staging api nạp bản ghi có mã lô, rồi làm sạch và ghép đô thị".
205 (cũ 201) – Kiến thức nền tảng	Phú	"ETL có kiểm thử: làm sạch ở ODS, ghi dòng bị loại…".	"làm sạch ở vùng staging, ghi dòng bị loại…".

Không đổi tên schema ods trong code: tên này xuất hiện ở 397 dòng trong 29 file. Trên slide chỉ cần ghi rõ schema ods là khu làm sạch của staging.
3. Cần nhóm trưởng quyết: Power BI lấy dữ liệu từ đâu
Hiện tại (theo code):
scripts/export_powerbi.py xuất 45 file CSV: 17 bảng kho (10 dim, 7 fact) + 15/17 view mart lõi + 7 view mart_market + 6 bảng/view etl_log.
Power BI nạp các file này qua hàm fnCsv. Mô hình sao (76 measure, 33 quan hệ) dựng trên dim/fact của schema dw.
View mart chỉ là bảng rời, không lọc theo slicer. Theo sơ đồ data mart, chỉ 7 view được dashboard dùng.
Schema mart_* trong PostgreSQL chỉ có view tổng hợp. Fact và dim nằm ở dw.
Mâu thuẫn:
Sơ đồ data mart (docs/diagrams/data-model-theo-mart.drawio, tạo ở pha P8-E ngày 13/11) vẽ mỗi mart gồm fact + dim + view.
docs/DW_DESIGN.md mục 8 và code mart (pha P6, ngày 05/11) chỉ có view v_*.
Bài giảng: BI đọc từ data mart (Bài 4 slide 35, 39).
Hai lựa chọn:
Sửa code theo sơ đồ (khuyến nghị, khớp bài giảng):
(a) Tạo view fact/dim trong từng schema mart theo sơ đồ. Dim dùng chung chỉ nạp một lần.
(b) Đổi nguồn Power BI sang PostgreSQL, chế độ Import, chỉ đọc các schema mart_*. Giữ nguyên tên bảng và tên cột, chỉ sửa hàm fnCsv, nên measure, quan hệ và visual không đổi.
Sau khi đổi: chạy lại 136 phép kiểm thử, đối chiếu KPI trước và sau (tổng price 13.591.643,70 BRL; GMV 13,45 triệu BRL).
Máy làm Refresh cần có PostgreSQL đang chạy kho.
Sửa sơ đồ theo code: ghi rõ fact/dim "dùng chung từ dw", chỉ view nằm trong schema mart, BI đọc cả dw lẫn mart. Cách này ít việc hơn, nhưng vẫn lệch luồng Kho → Mart → BI của thầy.
Slide của các bạn phụ thuộc quyết định này:
Slide	Người	Nội dung liên quan
61 (ghi chú)	Lê	"Power BI đọc từ data mart": chỉ đúng nếu chọn lựa chọn 1.
144 (cũ 140)	Hiền	"Mô hình gốc: 46 bảng, 33 quan hệ, 76 measure": kiểm tra lại số bảng sau khi đổi nguồn.
203 (cũ 199)	Phú	"trao đổi qua Git: 45 CSV": sửa nếu bỏ bước xuất CSV.

Slide của Người 3 phụ thuộc quyết định này (Phúc tự sửa sau khi nhóm chốt): 92, 93, 95, 98, 101, hai slide mô hình data mart (136, 137 trong bản 207 slide) và ghi chú 92, 95, 101.
4. Việc cần làm (tóm tắt)
Lê: sửa slide 61 (slide và ghi chú), slide 65 (tiêu đề khung trong hình), slide 69.
Phú: sửa slide 193, 205 (và 203 nếu bỏ CSV); số cũ 189, 201, 199.
Nhóm trưởng: chọn lựa chọn 1 hoặc 2 ở mục 3 và báo lại cả nhóm.
Hiền: sau khi nhóm chốt mục 3, kiểm tra slide 144 (cũ 140) và ảnh dashboard.
Phương Anh: sau khi nhóm chốt mục 3, kiểm tra con số "17 view" ở slide 4.
Cả nhóm: deck nay 207 slide; ai có số slide từ 137 (bản final) trở đi trong kịch bản, ghi chú hoặc file chia việc thì cộng thêm 4.
