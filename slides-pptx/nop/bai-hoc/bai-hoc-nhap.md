# Bản nháp bài học tổng kết (vấn đề → con số → cách xử lý → lần sau)

Bản nháp để cả nhóm sửa, thêm, bớt (phiếu góp ý: `mau-gop-y.md`; bản Word: `bai-hoc-nhap.docx`). Mọi bài học lấy từ việc đã xảy ra trong dự án; mỗi con số có nguồn ghi bên dưới bảng. Ngày soạn: 28/11/2026. Dấu ★ là bài đề xuất lên slide. `[__]` là chỗ cần người nêu tên xác nhận.

## Tổng hợp

| Nhóm | Số bài | Số bài ★ | Mã bài ★ |
| --- | ---: | ---: | --- |
| A. Chỉ số và định nghĩa | 5 | 3 | A1, A2, A3 |
| B. Dữ liệu, ETL và thiết kế kho | 6 | 3 | B1, B2, B4 |
| C. Công cụ (Power BI, Git, môi trường) và làm việc nhóm | 5 | 2 | C1, C2 |
| **Cộng** | **16** | **8** | |

Ngoài ra có 7 bài nhỏ ở phụ lục (S1–S7, không tính vào tổng): dùng để trả lời khi được hỏi, hoặc nâng lên nếu nhóm muốn.

Phần của Người 2 (nhận xét chữ về dữ liệu nguồn và DB2) **chưa có**: cần Người 2 bổ sung bài học theo khuôn ở `mau-gop-y.md`.

## Khuôn mỗi bài

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| chuyện gì đã xảy ra | đo được bao nhiêu | đã làm gì | làm gì từ đầu |

## A. Chỉ số và định nghĩa

### ★ A1. Một KPI một định nghĩa: GMV lệch gần 0,1 triệu BRL

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| GMV có hai cách đo: tổng giá hàng của mọi đơn, hoặc chỉ đơn không thuộc nhóm Failed (huỷ, không khả dụng). | 13.591.643,70 so với 13.494.400,74 BRL (lệch 97.242,96 BRL, 0,7%); Orders 98.199 so với Orders placed 99.441. | Dashboard dùng GMV loại đơn Failed bằng một measure DAX duy nhất, đối chiếu với SQL và ghi định nghĩa cạnh con số. | Viết từ điển KPI (tên, công thức, phạm vi đơn) trước khi dựng bảng và dashboard. |

- Nguồn số: huong-dan/05-nghiep-vu-nhap.md mục 13; truy vấn dw.fact_order_item ngày 28/11/2026 (hai tổng 13.591.643,70 và 13.494.400,74).
- Người liên quan: Người 1, Phú

### ★ A2. Điểm review đúng hạn sai 0,08: đơn chưa giao bị tính vào nhóm

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Cờ giao trễ của đơn chưa giao bằng 0, nên đơn chưa giao rơi vào nhóm "đúng hạn" và kéo điểm xuống. | Điểm nhóm đúng hạn 4,21 trước khi sửa, 4,29 sau khi thêm điều kiện is_delivered = 1. | Thêm cột is_delivered vào fact_review ở tầng kho; measure DAX lọc is_delivered = 1. Không sửa ở Power BI. | Mỗi cờ đúng/sai ghi rõ phạm vi áp dụng (chỉ đơn đã giao) và có test riêng. |

- Nguồn số: huong-dan/05-nghiep-vu-nhap.md mục 13; truy vấn mart_cx.v_review_vs_delay (nhóm Giao sớm 4,29 trên 88.653 review).
- Người liên quan: Người 2, Phú

### ★ A3. Đúng hạn 93,2% che lời hứa rộng: hứa 24,4 ngày, giao 12,6

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Ngày dự kiến giao quá rộng nên hầu hết đơn "đúng hạn"; chỉ số không phản ánh trải nghiệm của khách. | Hứa TB 24,4 ngày, giao thực tế 12,6 ngày (sớm hơn 11,8); đúng hạn 93,2%, nhưng điểm review 4,29 (giao sớm) rơi xuống 1,70 (trễ trên 7 ngày). | Thêm KPI Promised vs actual (days) và tách điểm review theo mức trễ trên DB2. | Với mỗi KPI dạng tỷ lệ, kiểm ngưỡng của nó (ở đây là ngày hứa) trước khi đặt làm KPI chính. |

- Nguồn số: huong-dan/dashboards/DB2.md mục 8 và 9 (số toàn bộ dữ liệu); truy vấn mart_cx.v_review_vs_delay (4,29 / 4,03 / 3,29 / 2,10 / 1,70).
- Người liên quan: Người 2

### A4. 380 hay 379 seller: phạm vi đơn quyết định cả số 462 và 463

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Khám phá dữ liệu đếm seller có đơn ở mọi trạng thái (380); kho chỉ tính đơn không thuộc Failed (379). Tài liệu cũ vì thế ghi 462 deal chốt chưa bán. | 380 so với 379 seller; deal chốt chưa bán là 842 − 380 = 462 hoặc 842 − 379 = 463. | KPI Sellers with first sale dùng 379; thống nhất 463 và thêm một dòng giải thích ở mọi chỗ ghi 462 (P13a2). | Ghi phạm vi (có hay không đơn Failed) cạnh mỗi con số đếm; sinh tài liệu từ một nguồn duy nhất. |

- Nguồn số: huong-dan/05-nghiep-vu-nhap.md mục 13; truy vấn dw.fact_lead_funnel (8.000 / 842 / 379 / 463); handoff/2026-11-28-P13a-nguoi-4.md.
- Người liên quan: Người 4, Phú

### A5. Cửa sổ 01/2017–08/2018 lệch 0,33% so với toàn bộ dữ liệu

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Năm 2016 và cuối 2018 rất thưa; nếu không lọc thì xu hướng và dự báo bị méo. | 2016 chỉ 329 đơn; 09/2018 có 16 đơn, 10/2018 có 4 đơn. GMV cửa sổ 13.449.529,68 so với toàn bộ 13.494.400,74 BRL (lệch 44.871,06 BRL). | Cột dim_date[InWindow] làm bộ lọc mức báo cáo; ghi phạm vi (cửa sổ hay toàn bộ) trên mỗi slide có số. | Chốt phạm vi thời gian ngay ở phần khảo sát và in nó cạnh mọi con số. |

- Nguồn số: huong-dan/05-nghiep-vu-nhap.md mục 13; huong-dan/dashboards/DB1.md mục 9; truy vấn dw.fact_order_item.
- Người liên quan: Người 1, Phú

## B. Dữ liệu, ETL và thiết kế kho

### ★ B1. Đối soát với nguồn bắt lỗi mà log không thấy: thiếu 21.206 đơn

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Lần nạp bù đầu của tầng Silver (lakehouse) chạy xong không báo lỗi nhưng thiếu gần một nửa số đơn. | 24.765 trên 45.971 đơn (53,9%), thiếu 21.206 đơn. Sau khi sửa, đối soát đạt 16/16 bảng. | So Silver với bảng nguồn mới lộ ra. Nguyên nhân: Spark tính lại DataFrame đã cache sau khi bảng nguồn bị xoá; sửa bằng localCheckpoint(). | Đặt phép đối soát số dòng và tổng tiền với nguồn ở cuối mỗi luồng, bắt buộc, thay vì tin log. |

- Nguồn số: handoff/2026-11-19-P10-lakehouse.md (mục đối soát); report/chapters/06-ket-luan.tex.
- Người liên quan: Phú

### ★ B2. Gắn cờ thay vì xoá: giữ 1.411 đơn, chỉ loại 42 điểm có lý do

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Một số đơn có mốc thời gian sai hoặc thiếu; một số toạ độ nằm ngoài Brazil. | 1.411 đơn (1,4% trong 99.441) có cờ chất lượng nhưng vẫn giữ vì là đơn thật có tiền; 42 điểm toạ độ ngoài Brazil bị loại và ghi etl_log.rejected_rows; tổng giá hàng ở kho khớp nguồn (13.591.643,70 BRL). | Cột dq_flag_count trên fact; dòng bị loại ghi etl_log.rejected_rows kèm lý do, không xoá âm thầm. | Quyết định "gắn cờ hay loại" theo từng loại lỗi trước khi viết ETL và đo số dòng bị ảnh hưởng. |

- Nguồn số: attach/Nguoi 3/.../GUI-NGUOI-4.md mục 2 bài 1; truy vấn dw.fact_order_fulfillment (1.411 / 99.441); handoff/2026-11-05-P2.md (42 điểm).
- Người liên quan: Người 3, Phú

### B3. Dòng con đến trước dòng cha: thử lại mồ côi, 16/16 bảng khớp

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Khi nạp tăng dần, deal có thể đến trước MQL; bị loại vĩnh viễn thì kết quả tăng dần lệch nạp đầy đủ. | Sau 11 đợt tăng dần, 16/16 bảng dim và fact khớp nạp đầy đủ; 3 phép kiểm thử kịch bản mồ côi đạt; funnel lấp dần: MQL 2.002 → 8.000, deal 3 → 842. | Mỗi thủ tục ODS lấy lại các bản ghi mồ côi của lô trước và nạp khi đã có cha; extract theo "chưa có trong staging" thay vì mốc ngày. | Giả định thứ tự đến của hai hệ thống không đảm bảo; viết sẵn test "đến muộn" từ đầu. |

- Nguồn số: handoff/2026-11-05-P5.md (mục thử lại dòng mồ côi và kết quả incremental = full).
- Người liên quan: Người 3, Phú

### ★ B4. Dựng lại bằng một lệnh trong 396 giây, 16/16 bảng khớp

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Một phụ thuộc ngầm: chạy pipeline không có --with-api trượt phép kiểm thử API cuối vì thiếu điều kiện "chưa nạp API thì đạt"; chỉ lộ ra khi dựng lại ở cấu hình khác. | Dựng lại không API 396,0 giây (có API: 500,0 giây cho các bước tương đương); 16/16 bảng dim và fact khớp; 136/136 phép kiểm thử đạt, cộng 20 phép API. | Sửa điều kiện test (commit 89fa340); dùng scripts/rebuild_all.py và scripts/compare_databases.py làm bài kiểm tra tái lập. | Chạy kiểm thử tái lập sau mỗi phase và với mọi công tắc bật/tắt. |

- Nguồn số: handoff/2026-11-19-etl-loi-va-api.md; handoff/rebuild-report.md.
- Người liên quan: Phú

### B5. Chọn grain là dòng hàng: 1.278 đơn có từ hai seller

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Một đơn có thể gồm hàng của nhiều seller và nhiều sản phẩm; sản phẩm và seller nằm ở cấp dòng hàng. | 1.278 trên 98.666 đơn có dòng hàng (1,3%) có từ 2 seller; 9.803 đơn (9,9%) có nhiều dòng hàng; 112.650 dòng hàng. | fact_order_item lấy grain là dòng hàng; fact_order_fulfillment lấy grain là đơn (accumulating snapshot). | Viết grain thành một câu và kiểm khoá duy nhất ở grain đó trước khi vẽ bảng fact. |

- Nguồn số: attach/Nguoi 3/.../GUI-NGUOI-4.md mục 2 bài 3 (không kèm số); truy vấn dw.fact_order_fulfillment (seller_count, item_count) và dw.fact_order_item.
- Người liên quan: Người 3

### B6. Phân cấp phải mang theo cấp trên: 303 tên thành phố bị trùng

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Tên thành phố không duy nhất; drill-down theo tên đơn thuần sẽ cộng nhầm hai nơi khác nhau. | 303 tên thành phố xuất hiện ở từ hai bang trở lên; "bom jesus" và "sao domingos" ở 6 bang. | Phân cấp Vùng → Bang → Thành phố → Zip, mỗi cấp mang theo cấp trên. | Kiểm tính duy nhất của từng cấp trong phân cấp trước khi dựng drill-down. |

- Nguồn số: attach/Nguoi 3/.../GUI-NGUOI-4.md mục 2 bài 2; truy vấn dw.dim_geography (đếm tên thành phố theo số bang).
- Người liên quan: Người 3

## C. Công cụ (Power BI, Git, môi trường) và làm việc nhóm

### ★ C1. Measure trùng tên: chép trang sang vẫn chạy bản cũ của file tổng

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Late rate và Avg lead days có ở file DB3 riêng (bản đã sửa) và ở file tổng (bản cũ). Visual gọi measure theo tên nên chạy bản cũ. | Chọn cỡ hàng XL: đúng phải ra 15,2 ngày và 9,5% trễ, file tổng ra 12,5 ngày và 6,8%. | Sửa thẳng công thức measure đang có trong file tổng (không tạo measure trùng tên, không đổi tên); kiểm lại bằng bảng thao tác và kết quả. | Cả nhóm dựng trên cùng một file gốc; khi ghép, so từng công thức của các measure trùng tên. |

- Nguồn số: powerbi/SUA-DB3-FILE-TONG.md mục 1 đến 4; PBIP file tổng (Late rate, Avg lead days có nhánh TREATAS); powerbi/measures.md mục 9.3.
- Người liên quan: Người 3, Nhi (người ghép file tổng)

### ★ C2. Slicer không tới measure: dim_product chỉ nối một fact

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| dim_product chỉ nối fact_order_item, nên slicer ngành và cỡ hàng không lọc measure tính trên fact_order_fulfillment và fact_review. Khi chỉ sửa mẫu số của % negative, tử số vẫn là toàn bộ. | 7 measure phải sửa (On-time rate, Late rate, Avg lead days, Avg promised days, Reviews, Avg review, % negative). Thẻ % negative từng ra 1398,9% [__] (cần Nhi xác nhận số). | Thêm nhánh ISCROSSFILTERED và TREATAS qua order_id, lọc cả tử lẫn mẫu; khi không có bộ lọc đó, kết quả bằng bản gốc. | Lập bảng "dim nào lọc được fact nào" từ powerbi/model.md trước khi viết measure; thử từng measure với từng slicer. |

- Nguồn số: PBIP file tổng (_Measures.tmdl); powerbi/measures.md mục 9.3. Số 1398,9% lấy từ mô tả của Nhi, chưa có file lưu lại.
- Người liên quan: Người 3, Người 2

### C3. Bảng mart rời không nhận slicer: thẻ tooltip ra 3,08 thay vì 4,09

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| v_review_vs_delay, v_seller_scorecard, v_seller_by_channel không nối với dim nào: không nhận slicer, không drill-through được. Thẻ tooltip lấy trung bình đơn giản của 5 nhóm. | 3,08 = (4,29 + 4,03 + 3,29 + 2,10 + 1,70) / 5 so với 4,09 đúng; biểu đồ cũ lệch 4,3 / 3,8 / 3,3 / 2,2 / 1,8 so với kho 4,29 / 4,03 / 3,29 / 2,10 / 1,70. | Vẽ lại từ fact_review[Delay bucket] với measure Avg review; ở DB4 drill-through dùng dim_seller và fact_seller_monthly, bảng v_seller_scorecard chỉ để hiển thị. | Dựng visual từ fact và dim; bảng mart dùng để xuất, kiểm và hiển thị phụ. |

- Nguồn số: slides-pptx/nop/Nguoi-4/03-DB2.md mục 5; huong-dan/dashboards/DB4.md mục 5; truy vấn mart_cx.v_review_vs_delay. Thẻ tooltip vẫn chưa sửa tới 28/11.
- Người liên quan: Người 2, Người 4

### C4. Thuộc tính chỉ có ở một phần dữ liệu: lọc ngành, chốt ra 100%

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| business_segment chỉ có ở deal đã chốt; lọc theo ngành thì mọi MQL còn lại đều là deal đã chốt. | 842 trên 8.000 MQL có business_segment, đúng bằng số deal chốt; khi lọc ngành, tỷ lệ chốt MQL là 100%. | Tắt tương tác của slicer business_segment với 4 visual tính trên MQL (thẻ tỷ lệ chốt, thanh theo kênh, phễu, đường MQL). | Trước khi dùng một thuộc tính làm slicer, đếm tỷ lệ có giá trị theo từng nhóm (MQL, deal). |

- Nguồn số: truy vấn dw.fact_lead_funnel nối dw.dim_lead_profile (8.000 / 842 / 842); cài đặt tương tác trang DB4 trong PBIP file tổng (4 visual NoFilter).
- Người liên quan: Người 4

### C5. Power BI Desktop tự lưu đè 64 file dự án; 7 file .pbix nặng 42 MB

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Mở dự án PBIP bằng Power BI Desktop thì ứng dụng ghi đè nhiều file mô hình; diff chỉ là lineageTag, định dạng và đường dẫn tham số. File .pbix nặng, không hợp với Git. | 64 file powerbi/olist_base/ bị ghi đè và phải restore; 7 file .pbix cỡ 41,8–42,6 MB nằm trong powerbi/. | Thêm *.pbix và thư mục tạm vào .gitignore; chỉ commit khi diff có thay đổi thật, còn lại restore. | Mỗi người làm trên bản sao; duyệt thay đổi bằng git diff trước khi commit; không để Desktop mở thư mục đã commit. |

- Nguồn số: handoff/2026-11-27-chuyen-session.md (64 file); kích thước ls -l powerbi/*.pbix ngày 28/11/2026; .gitignore.
- Người liên quan: Phú, Nhi

## Phụ lục: bài nhỏ (không tính vào tổng)

### S1. Sao chép visual không mang theo cài đặt trang

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Trang drill-through mất trường drill-through; định dạng có điều kiện (fx) gắn trên từng visual bị mất. | 3 thẻ Tỷ lệ giao trễ (trang chính, Chi tiết bang, tooltip) phải gắn lại Color Late rate; 2 trang drill-through phải đặt lại trường lọc. | Đặt lại trường drill-through và gắn lại fx theo bảng 3 bước. | Sau khi chép, mở lại Page information và Format của từng visual theo danh sách kiểm. |

- Nguồn số: powerbi/SUA-DB3-FILE-TONG.md mục 3; số trang drill-through đếm từ PBIP file tổng.
- Người liên quan: Người 3, Người 4

### S2. Display units: thẻ GMV của một seller luôn hiện 0

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Thẻ đặt đơn vị hiển thị là triệu cho một seller có GMV nhỏ. | GMV seller 7d13fca1… là 113.629 BRL; chia triệu ra 0,1, hiển thị 0 [__] (cần Nhi hoặc Người 4 xác nhận; PBIP file tổng hiện không còn thấy lỗi này). | Đổi đơn vị sang nghìn hoặc để tự động. | Chọn đơn vị hiển thị theo cỡ nhỏ nhất của dữ liệu trên thẻ. |

- Nguồn số: Mô tả của Nhi trong yêu cầu P14; truy vấn mart_acquisition.v_seller_scorecard (113.628,97 BRL).
- Người liên quan: Người 4

### S3. Tenant trường tắt Publish to web; Key Influencers không hiện khi publish

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Tài khoản trường tắt mục Publish to web; visual Key Influencers không hiển thị ở bản công khai. | 1 visual (Key Influencers) phải thay bằng biểu đồ thanh ở bản publish; link và QR: [__] (Phú). | Publish qua tenant khác và publish đè (Replace) để giữ link và QR; slide dùng ảnh chụp Key Influencers từ Desktop. | Thử Publish to web sớm, không để đến cuối; ghi sẵn phương án ảnh chụp. |

- Nguồn số: file hướng dẫn gốc của repo (mục Trạng thái hiện tại); slides-pptx/nop/Nguoi-4/gia-tri-doc-tay.md; slides-pptx/nop/Nguoi-4/08-publish-checklist.md.
- Người liên quan: Phú, Nhi

### S4. Overleaf nhận tối đa 180 file mỗi lần tải

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Bộ slide và báo cáo có quá nhiều file hình nên không tải lên Overleaf được. | Slide 213 file và báo cáo 189 file; sau khi lọc hình thật sự dùng: 113 và 147 file. | Viết lại script tạo zip chỉ lấy hình được dùng; tách zip theo từng người. | Giới hạn file của công cụ cộng tác biết từ đầu và gom hình theo phần ngay khi tạo. |

- Nguồn số: handoff/2026-11-25-P12g-zip.md.
- Người liên quan: Phú

### S5. Cơ sở dữ liệu nằm trên một máy: mọi thứ phải xuất ra file

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Chỉ một máy chạy kho; các bạn khác dựng dashboard, báo cáo và slide từ file. | 45 file CSV cho Power BI (exports/powerbi); hơn 50 file trong handoff/ (51 file ngày 28/11/2026). | Mỗi phase kết thúc bằng handoff có số liệu truy vấn thật và file xuất; cả nhóm làm từ các file đó. | Ghi trong handoff cả cách kiểm số (truy vấn) để người khác tự đối chiếu được. |

- Nguồn số: file hướng dẫn gốc của repo (mục Ai làm gì); đếm file exports/powerbi/*.csv và handoff/ ngày 28/11/2026.
- Người liên quan: Phú

### S6. Tương quan cao do định nghĩa, không phải do quan hệ thật

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Hai cặp biến trong ma trận tương quan có hệ số cao vì cùng một công thức. | Tiền hàng và tổng thanh toán ρ = 0,99 (thanh toán = tiền hàng + phí vận chuyển); ngày vận chuyển và lead time ρ = 0,89. | Bỏ tổng thanh toán khỏi hình slide, đánh dấu cặp còn lại. | Loại biến suy ra từ nhau trước khi tính tương quan. |

- Nguồn số: handoff/2026-11-25-P12c-tuong-quan.md.
- Người liên quan: Người 2

### S7. Mô hình sao không tự nhanh: tốc độ đến từ chỉ mục và materialized view

| Vấn đề | Con số | Cách xử lý | Lần sau |
| --- | --- | --- | --- |
| Trên dữ liệu vài trăm nghìn dòng, truy vấn tổng hợp trên mô hình sao gần bằng trên mô hình chuẩn hoá. | dw nhanh hơn oltp 1,0–1,6 lần ở truy vấn tổng hợp, 7,8 lần ở tra cứu một seller; bỏ chỉ mục khoá ngoại chậm 9,0 lần ở tra cứu; materialized view nhanh hơn view thường 13.709 lần (Q1). | Giữ mô hình sao cho tính nhất quán; thêm chỉ mục khoá ngoại và materialized view cho mart. | Đo trước khi hứa tốc độ; nêu lý do dùng mô hình sao là nhất quán. |

- Nguồn số: handoff/benchmark.md.
- Người liên quan: Người 3, Phú

## Việc cần người xác nhận

- C2: số 1398,9% của thẻ % negative (Nhi): chưa có file lưu lại.
- S2: Display units của thẻ GMV seller (Nhi hoặc Người 4): PBIP file tổng hiện không còn thấy lỗi.
- S3: link Publish to web và ảnh QR (Phú).
- C3: thẻ tooltip 3,08 vẫn chưa sửa trong file tổng (Người 2).
- Nhóm làm việc nhóm: chưa có bài từ Người 1, Người 2, Phú; Người 3 đã gửi bài về kho và ETL (đã đưa vào B2, B4, B5, B6, C1, C2).
