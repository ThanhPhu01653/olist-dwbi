# 08 – Publish, mã QR và checklist 4 dashboard

Nguồn: `powerbi/model.md` mục 9 `[model §9]`, `huong-dan/dashboards/README.md` (ma trận checklist), mục 7 và 10 của `DB1.md`…`DB4.md`, file tổng `powerbi/DB_nhom_19_half_done.pbix` `[PBI]` (đọc cấu hình trong bản sao giải nén; **không bấm thử trong Power BI Desktop**).

## Slide đề xuất

| # | Tiêu đề (≤ 65 ký tự) | Cách | Hình | Nguồn số |
| ---: | --- | --- | --- | --- |
| 1 | Publish to web: bốn bước đưa dashboard lên một liên kết công khai | Lướt | 4 ô đánh số (shape) | [model §9] |
| 2 | Publish và QR: quét để xem 4 dashboard công khai | Vừa | khung chờ link `[__]` + `figures/4_qr_dashboard.png` | chưa có |
| 3 | Checklist dashboard: đủ dự báo, Key Influencers, drill-through | Lướt | bảng rút gọn 12 dòng × 4 cột, chọn từ 18 dòng của mục B (bỏ Số lượng, Thanh tiêu đề, Theme, Bộ lọc InWindow, Tiêu đề đồ thị, Menu) | [PBI] |

Tổng: 1 Vừa, 2 Lướt.

---

## A. Publish và QR

### A1. Bốn bước (slide 1)

| Bước | Việc làm | Ghi chú |
| ---: | --- | --- |
| 1 | Hoàn thiện báo cáo, *File → Save*; kiểm tra mọi trang không còn cảnh báo lỗi, giá trị khớp `measures.md` | Dùng đúng file tổng đã gộp 4 dashboard |
| 2 | *Home → Publish* → đăng nhập tài khoản Power BI → chọn *My workspace* | Dataset dạng **Import** (ảnh chụp dữ liệu lúc nạp), không cần gateway |
| 3 | Mở app.powerbi.com → báo cáo vừa publish → *File → Embed report → Publish to web (public)* → xác nhận cảnh báo → *Create embed code* → sao chép link | Một link chứa mọi trang; người xem chuyển trang bằng nút điều hướng |
| 4 | Tạo mã QR: mở link trong Microsoft Edge → menu ⋯ → *Share* → *Create QR code for this page*; lưu `figures/4_qr_dashboard.png` | Đặt vào slide và báo cáo |

### A2. Slide link và QR (slide 2, khung chờ)
- Link công khai: `[__]` (chờ Phú; publish qua tenant khác vì tenant HUST chặn *Publish to web*).
- Mã QR: khung chờ, ảnh `figures/4_qr_dashboard.png` (chưa có).
- Dòng chú thích gợi ý: "Dữ liệu Olist là dữ liệu công khai; không đưa dữ liệu của người khác lên".
- Phương án dự phòng nếu mất mạng hoặc link bị chặn: ảnh chụp các trang (danh sách ở `danh-sach-anh-can-chup.md`) hoặc xuất PDF/PowerPoint từ Power BI (*File → Export*). [model §9; Q-D5]

Trạng thái: **chưa publish**. Slide giữ khung chờ cho tới khi có link và QR.

## B. Bảng checklist 4 dashboard (slide 3 và bản đầy đủ)

Cách đọc: **✓** = đọc được trong file tổng; **◐** = có một phần; **☐** = chưa thấy hoặc **cần bấm thử**; **–** = không áp dụng (dashboard khác đáp ứng). Đọc từ cấu hình `visual.json`, `page.json`, `report.json`, `olist_theme.json` của bản sao file tổng. Cột *Bằng chứng / ghi chú* nêu điều đã đọc được.

| Mục checklist | DB1 | DB2 | DB3 | DB4 | Bằng chứng / ghi chú |
| --- | :-: | :-: | :-: | :-: | --- |
| Số lượng dashboard (4) | ✓ | ✓ | ✓ | ✓ | file có 4 dashboard (DB1 hai trang) và thêm trang D8 |
| Thanh tiêu đề | ✓ | ✓ | ✓ | ✓ | tiêu đề "D1 – Phân tích tổng quan doanh thu", "D2 – …", "D3 – …", "D4 – …" |
| Icon minh hoạ | ✓ | ✓ | ✓ | ✓ | DB1, DB2, DB3, DB4 mỗi trang chính 6 hình (logo + icon thẻ KPI); DB4 đã bổ sung icon ở bản `semi_final` (bản `half_done` chỉ có logo) |
| Menu điều hướng giữa các trang | ✓ | ✓ | ✓ | ✓ | nút `PageNavigation` D1–D4 (và D8) mỗi trang, thêm nút *Đặt lại bộ lọc* |
| Tiêu đề mỗi đồ thị | ✓ | ✓ | ✓ | ✓ | mọi biểu đồ có tiêu đề cụm danh từ kèm đơn vị; DB1: ba thẻ KPI cùng mang tiêu đề "GMV (R$)" cần sửa |
| Định dạng số có nghĩa (13,5M; 98,2K; 93,2%) | ◐ | ◐ | ◐ | ◐ | có thiết lập *Display units* (DB1 5+5 visual, DB2 1, DB3 3+3, DB4 1+5); **cần bấm thử** xem hiển thị |
| Màu đỏ chỉ để cảnh báo | ✓ | ◐ | ✓ | ◐ | theme không có đỏ trong màu dữ liệu; DB2 có 6 màu đỏ gán tay và DB4 1 màu `#D64545` cố định: **cần bấm thử** xem là cảnh báo có điều kiện hay đỏ cố định |
| Định dạng có điều kiện bằng DAX (`Color …`) | ✓ | ◐ | ✓ | ✓ | DB1: 4 measure màu + 3 `KPI … color`; DB2: thang màu theo `Late rate`, chưa dùng measure `Color …`; DB3: `Color Freight ratio`, `Color Late rate`; DB4: `Color MQL to won rate`, `Color Seller late rate` |
| Slicer phân cấp | ✓ | ✓ | ✓ | ✓ | DB1 Năm → Quý → Tháng; DB2 thời gian và Vùng → Bang; DB3 Vùng → Bang; DB4 Nhóm kênh → Origin |
| OLAP drill-down / roll-up | ✓ | ✓ | ✓ | ☐ | DB1 donut Vùng → Bang, waterfall theo phân cấp Product; DB2 thanh địa lý 4 cấp; DB3 bản đồ và ma trận 4 cấp; **DB4 biểu đồ chỉ dùng cột `origin`, chưa có phân cấp để drill** (chỉ slicer phân cấp) |
| Drill-through | – | – | ✓ | ✓ | DB3 trang *Chi tiết bang* (`state_code`, Keep filters, nút Back); DB4 trang *Chi tiết seller* (`seller_id`, nút "Chi tiết theo Seller") |
| Tooltip | ✓ | ✓ | ✓ | ◐ | DB1 `Tooltip_Thang` và `Tooltip_Nganh` gán cho 5 visual; DB2 `Tooltip_Muc_tre` gán cho 2 visual; DB3 `Tooltip_Bang` gán cho 3; **DB4 chưa có trang tooltip** (`Tooltip_Kenh`), chỉ tooltip theo trường ở cột GMV/seller |
| Chuỗi thời gian có dự báo | ✓ | – | – | – | DB1 đường "Doanh số theo tháng (BRL)": Forecast, độ dài 3, tin cậy 95% |
| Key Influencers | – | ✓ | – | – | DB2: phân tích `Review type` = *Tiêu cực*, 10 yếu tố giải thích |
| Bộ lọc InWindow 01/2017–08/2018 | ✓ | ✓ | ✓ | ✓ | bộ lọc mức báo cáo `dim_date[InWindow]` |
| Theme chung `Olist DW BI` | ✓ | ✓ | ✓ | ✓ | `olist_theme.json` đã gắn vào file tổng |
| Số liệu khớp bảng giá trị kỳ vọng (mục 9) | ☐ | ☐ | ☐ | ☐ | **cần bấm thử** từng thẻ so với `DBx.md` §9; xem các lệch đã phát hiện ở mục C |
| Publish web và mã QR | ☐ | ☐ | ☐ | ☐ | chưa publish (xem mục A) |

Tóm tắt (đếm từ bảng): 18 dòng, mỗi dashboard có 16 dòng áp dụng (2 dòng "–").
- ✓ đáp ứng trong file tổng, trên 16 dòng áp dụng: DB1 13 (◐ 1, ☐ 2), DB2 11 (◐ 3, ☐ 2), DB3 13 (◐ 1, ☐ 2), DB4 10 (◐ 3, ☐ 3). Hai ô ☐ chung của mỗi dashboard là "số liệu khớp kỳ vọng" (cần bấm thử) và "publish và QR" (chưa làm).
- Mục mỗi checklist có ít nhất một dashboard đáp ứng: dự báo (DB1), Key Influencers (DB2), drill-down (DB1–DB3), drill-through (DB3, DB4), tooltip (DB1–DB3): **đủ**.
- Mục còn thiếu hoặc cần sửa theo thứ tự ưu tiên: (1) DB4 drill-down, trang tooltip và thẻ `Small sample warning` (Nhi); (2) DB2 màu đỏ gán tay và hai lỗi số ở mục C; (3) định dạng số và số liệu kỳ vọng của cả 4: **cần bấm thử**; (4) đổi tên trang và nút D8; (5) publish và QR.

## C. Các chỗ lệch phát hiện khi đối chiếu (báo người dựng)

| # | Dashboard | Điều thấy | Cần làm |
| ---: | --- | --- | --- |
| 1 | DB1 | ba thẻ `KPI GMV`, `KPI Orders`, `KPI AOV` cùng tiêu đề "GMV (R$)" | Người 1 đặt lại tiêu đề từng thẻ |
| 2 | DB2 | cột "Điểm đánh giá trung bình theo mức độ giao trễ" (ảnh Người 2) đọc được khoảng 4,3 / 3,8 / 3,3 / 2,2 / 1,8; kho cho 4,29 / 4,03 / 3,29 / 2,10 / 1,70 (nguyên nhân theo Nhi: trung bình của trung bình tháng trên `v_review_vs_delay`) | Vẽ từ `fact_review[Delay bucket]` với measure `Avg review`; PBIP `semi_final` đã làm vậy ở biểu đồ chính: chụp lại và kiểm 5 số (Người 2, Nhi) |
| 3 | DB2 | thẻ "Điểm trung bình" ở `Tooltip_Muc_tre` = 3,08 (trung bình đơn giản 5 nhóm), điểm review đúng là 4,09 | Người 2 đổi sang measure `Avg review` |
| 3b | DB2 | 6 màu đỏ gán tay (5 nằm trong rule có điều kiện, 1 `#E23939` ở biểu đồ combo là màu cố định) | đổi sang màu thường; đỏ chỉ qua rule cảnh báo (Người 2, Nhi) |
| 4 | DB2 | ảnh Người 2 có ma trận cohort và hai thẻ 2,27 / 4,29 mà trang DB2 trong file tổng chưa có | Người 2 bổ sung hoặc bỏ khỏi ảnh |
| 5 | DB4 | chưa có trang `Tooltip_Kenh`; biểu đồ thanh theo `origin` chưa có drill-down Nhóm kênh → Kênh; chưa có thẻ `Small sample warning` ở trang chi tiết | Nhi sẽ làm (xem `05-DB4.md` mục 7) |
| 6 | DB4 | thẻ "chốt chưa bán": kho 463 (842 − 379), tài liệu cũ ghi 462 (842 − 380) | **đã thống nhất 463** và sửa tài liệu cũ (P13a2) |
| 7 | Chung | trang D8 trong file tổng mang tên "DB5 Thị trường", tiêu đề trang "D5 - Thị trường Brazil: …" và nút "D5" trên thanh điều hướng của 5 trang (DB1 Tổng quan, DB1 Sản phẩm, DB2, DB3, DB4) | **cần đổi tên trang và nút thành D8** cho khớp slide và báo cáo (Nhi hoặc Phú) |
| 8 | Chung | file tổng khác mô hình gốc: 47 bảng, 35 quan hệ, 100 measure (99 có công thức; 1 measure rỗng tên `Measure` nên xoá) | đã đếm từ PBIP; xoá measure rỗng (Nhi); xem `powerbi/measures.md` mục 9 |

## Việc còn mở
- `[__]` link Publish to web và ảnh QR: **Phú**.
- Bấm thử trong Power BI Desktop để chuyển các ô ☐ và ◐ "cần bấm thử" thành ✓ hoặc ghi lỗi.
