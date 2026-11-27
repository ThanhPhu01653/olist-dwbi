# 01 – Tổng quan bộ dashboard, nguyên tắc thiết kế, mô hình Power BI

Nội dung cho P13 dựng slide chương Dashboard (phần Người 4). Ngày lập: 28/11/2026.

**Quy ước nguồn** (ghi cạnh mỗi số):
- `[PBI]` đọc từ file tổng dạng PBIP `powerbi/_file_tong_pbip/DB_nhom_19_semi_final.pbip` (TMDL và PBIR; thư mục không commit). P13a đọc bản `half_done.pbix` (tên cũ); P13a2 đọc lại bản `semi_final`: số trang, visual, slicer không đổi.
- `[SQL]` truy vấn kho `olist_dw` ngày 28/11/2026.
- `[DBx §n]` mục n của `huong-dan/dashboards/DBx.md`.
- `[MEAS]` `powerbi/measures.md` hoặc `_Measures.tmdl`.
- `[GUI4]` `attach/Nguoi 3/.../GUI-NGUOI-4.md`.
- `[TV1]` `attach/Nguoi 1/TV1.docx`.

## Slide đề xuất

| # | Tiêu đề (≤ 65 ký tự) | Cách | Hình | Nguồn số |
| ---: | --- | --- | --- | --- |
| 1 | Dashboard: bốn dashboard cho bốn loại phân tích | Nói kỹ | bản đồ bộ dashboard (P13 vẽ bằng shape, mục B) | [PBI], [DBx §9] |
| 2 | Thống kê bộ dashboard: 11 trang, 82 visual dữ liệu, 17 slicer | Vừa | bảng thống kê (mục A) | [PBI] |
| 3 | Mô hình Power BI: một mô hình sao dùng chung cho 4 dashboard | Vừa | ảnh Model view `4_mo_hinh_power_bi.png` + thẻ số (mục D) | [PBI], `powerbi/olist_base/README.md` |
| 4 | Nguyên tắc thiết kế: một khuôn trang cho mọi dashboard | Vừa | sơ đồ khuôn trang vẽ bằng shape (mục C1) | [PBI] |
| 5 | Nguyên tắc thiết kế: màu, định dạng số, bộ lọc thời gian | Vừa | thẻ số + ba mẫu màu (mục C2–C4) | [PBI], [MEAS] |
| 6 | Mô hình Power BI: ngày giao, ngày chốt dùng USERELATIONSHIP | Lướt | hộp DAX (mục D) | [MEAS] |

Tổng: 1 Nói kỹ, 4 Vừa, 1 Lướt.

---

## A. Bảng thống kê bộ dashboard theo loại (đếm từ file tổng)

Cách đếm: đọc `Report/definition/pages/*/page.json` và `visuals/*/visual.json` của bản sao file tổng. **Visual dữ liệu** gồm thẻ, biểu đồ, bảng, ma trận, bản đồ, Key Influencers; không gồm slicer, nút, hình, khối nền, hộp chữ. Cột *Trang phụ* ghi trang drill-through và trang tooltip đi kèm. [PBI]

| DB | Loại | Trang chính | Drill-through | Tooltip | Visual dữ liệu (chính + drill-through) | Slicer | Loại biểu đồ |
| --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| DB1 Tổng quan và doanh thu | Dòng thời gian, có dự báo | 2 (Tổng quan; Sản phẩm) | 0 | 2 (`Tooltip_Thang`, `Tooltip_Nganh`) | 17 (9 + 8) | 6 (3 + 3) | đường có Forecast, combo cột + đường (2), donut, gauge, waterfall, cột chồng 100%, phân tán, thẻ KPI |
| DB2 Giao hàng và trải nghiệm khách | Vận hành + thống kê (Key Influencers) | 1 | 0 | 1 (`Tooltip_Muc_tre`) | 10 | 4 | combo cột + đường, cột, thanh ngang, donut, Key Influencers, thẻ KPI |
| DB3 Địa lý và phí vận chuyển | OLAP | 1 | 1 (`DB3 Chi tiết bang`) | 1 (`Tooltip_Bang`) | 20 (11 + 9) | 4 | bản đồ Azure Maps, thanh ngang (2), cột, phân tán, ma trận Vùng → Bang → Thành phố, đường, bảng, thẻ KPI |
| DB4 Thu hút và hiệu quả seller | Vận hành, funnel | 1 | 1 (`DB4 Chi tiết seller`) | 0 (chỉ tooltip theo trường) | 19 (11 + 8) | 3 | phễu (funnel), thanh ngang, cột (3), đường (2), bảng (2), thẻ KPI |
| **Cộng DB1–DB4** | | **5** | **2** | **4** | **66** (+ 16 thẻ trong 4 trang tooltip = 82) | **17** | |

Cách đọc con số trên slide 2: "11 trang" = 5 chính + 2 drill-through + 4 tooltip; "82 visual dữ liệu" = 66 + 16 thẻ ở trang tooltip.

Các nhận xét đi kèm bảng (đưa vào ghi chú người nói, không cần lên slide):
- Số thiết kế ban đầu là 10 trang chính, 4 tooltip, 68 visual, 23 slicer, 56 measure (`report/tables/p8b_dashboard_stats.tex`). File tổng gọn hơn thiết kế: mỗi DB gộp về một trang chính (riêng DB1 hai trang).
- DB1 trang *Sản phẩm* đặt ở chế độ ẩn trên thanh trang (`HiddenInViewMode`), vào bằng nút "Chi tiết sản phẩm" ở trang Tổng quan. Các trang drill-through và tooltip cũng ẩn.
- File tổng còn trang `DB5 Thị trường` (10 visual dữ liệu, 3 slicer, 1 tooltip `toolstip_GMV_Bang`): đây là **D8 Thị trường Brazil, thuộc chương 5 (Phú)**, không tính vào bảng trên. Trên nút điều hướng trang này đang tên "D5": khi vào slide nên gọi là D8 để khớp tài liệu.
- Mỗi trang có 5–6 nút điều hướng `PageNavigation`, một nút *Đặt lại bộ lọc* (`ClearAllSlicers`).

## B. Nội dung "bản đồ bộ dashboard" (P13 vẽ bằng shape)

Bố cục gợi ý: 4 khối ngang (mỗi khối một màu phụ: xanh dương, cam, xanh lá, tím; **không dùng đỏ cho khối**), một thanh *Mô hình Power BI dùng chung* nằm dưới 4 khối, một dải *Menu điều hướng* nằm trên 4 khối.

| Khối | Tên | Loại phân tích | Câu hỏi chính | KPI chính (số cửa sổ 01/2017–08/2018) | Người dùng | Số trang | Điểm checklist nổi bật |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DB1 (xanh dương) | Tổng quan và doanh thu | Theo dòng thời gian | Doanh thu tăng hay giảm; vùng và nhóm ngành nào đóng góp? | GMV **13,45 triệu BRL**; 97.905 đơn; AOV 137,37 BRL [DB1 §9] | Ban điều hành; quản lý kinh doanh và danh mục | 2 chính + 2 tooltip | **Dự báo** 3 điểm, tin cậy 95% |
| DB2 (cam) | Giao hàng và trải nghiệm khách | Vận hành + thống kê | Hứa so với thực tế chênh bao nhiêu; giao trễ kéo điểm review ra sao? | Đúng hạn **93,2%**; giao TB 12,5 ngày; review 4,09 [DB2 §9] | Vận hành và logistics; chăm sóc khách hàng | 1 chính + 1 tooltip | **Key Influencers** trên review tiêu cực |
| DB3 (xanh lá) | Địa lý và phí vận chuyển | OLAP | Phí vận chuyển nặng ở đâu; seller và khách xa nhau bao nhiêu? | Phí / giá hàng **16,6%**; GMV 13,45 triệu BRL; trễ 6,8% [DB3 §9] | Vận hành và logistics; quản lý kinh doanh | 1 chính + 1 drill-through + 1 tooltip | **Drill-down** Vùng → Bang → Thành phố; **drill-through** chi tiết bang |
| DB4 (tím) | Thu hút và hiệu quả seller | Vận hành, funnel | Kênh nào chuyển đổi tốt; seller từ funnel bán ra sao? | MQL → chốt **10,5%**; 8.000 → 842 → 379 [DB4 §9] | Quản lý seller và đội sales | 1 chính + 1 drill-through | **Drill-through** chi tiết seller |

Liên kết vẽ trên sơ đồ:
- Mũi tên đứt nét **drill-through** (chuột phải một điểm): DB3 trang chính → *DB3 Chi tiết bang* (trường `dim_geography[state_code]`); DB4 trang chính → *DB4 Chi tiết seller* (trường `dim_seller[seller_id]`; trang DB4 còn có nút "Chi tiết theo Seller"). [PBI]
- Biểu tượng **tooltip** (di chuột): DB1 → `Tooltip_Thang`, `Tooltip_Nganh`; DB2 → `Tooltip_Muc_tre`; DB3 → `Tooltip_Bang`. DB4 chưa có trang tooltip. [PBI]
- Mũi tên hai chiều **điều hướng** giữa D1–D4 (nút `PageNavigation` trên thanh tiêu đề), thêm nút sang D8 (chương 5).
- Mũi tên từ thanh mô hình dùng chung lên cả 4 khối: "một mô hình, cùng một định nghĩa KPI".

Thanh dưới cùng: "Mô hình dùng chung: 47 bảng, 35 quan hệ, 99 measure" (số của file tổng; mô hình gốc `powerbi/olist_base` là 46 / 33 / 76, xem mục D).

Ghi chú vẽ: dạng sơ đồ cấu trúc (khối và liên kết), không vẽ thành luồng dữ liệu. Không có đường đỏ. Tên loại phân tích viết ngay trong khối vì thầy hay bắt lỗi "không nêu loại phân tích".

## C. Nguyên tắc thiết kế

### C1. Khuôn chung mỗi dashboard một trang (slide 4)
Mọi trang chính kích thước 1920 × 1080 (16:9), theo cùng một khuôn. Tỷ lệ vị trí đọc từ `visual.json`. [PBI]

| Vùng | Vị trí (% chiều rộng × chiều cao) | Nội dung |
| --- | --- | --- |
| Thanh tiêu đề | 0–100% × 0–7% | tên dashboard (ví dụ "D3 – Phân tích khía cạnh vận chuyển"), logo, 4 nút D1–D4 + nút D8, nút *Đặt lại bộ lọc* |
| Cột slicer trái | 0–15% × 8–97% | 3–4 slicer (thời gian, vùng / bang, nhóm ngành, cỡ hàng, kênh…) |
| Hàng thẻ KPI | 16–100% × 8–20% | 4–6 thẻ có icon |
| Hai hàng biểu đồ | 16–100% × 21–97% | khoảng 6 biểu đồ (2 hàng × 3) |
| Chân trang | 0–100% × 97–100% | "Dữ liệu 01/2017 – 08/2018" và "BRL: Real Brazil (R$). GMV không gồm đơn huỷ." |

Số thẻ và biểu đồ thực tế theo trang: DB1 Tổng quan 5 thẻ + 4 biểu đồ; DB1 Sản phẩm 4 thẻ + 4 biểu đồ; DB2 5 thẻ + 5 (gồm Key Influencers); DB3 5 thẻ + 6; DB4 5 thẻ + 6. [PBI]

### C2. Màu: đỏ chỉ để cảnh báo (slide 5)
- Theme `olist_theme.json` trong file tổng, bảng màu dữ liệu: `#1F6FB2` xanh dương, `#F28E2B` cam, `#2E9E6B` xanh lá, `#9B5DE5` tím, `#00A6A6` xanh ngọc, `#E0A100` vàng, `#8A94A6` xám, `#4A5568` xám đậm. **Không có đỏ trong màu dữ liệu.** [PBI]
- Đỏ `#D64545` chỉ xuất hiện qua định dạng có điều kiện (measure `Color …`) khi giá trị xấu hoặc vượt ngưỡng; xanh `#2E9E6B`, vàng `#E0A100`, xám `#8A94A6` khi thiếu dữ liệu. [MEAS]
- Quét mã màu cố định trong các `visual.json`: DB1, DB3, DB4 chi tiết không có màu đỏ gán tay; DB4 trang chính có `#D64545` một chỗ; **DB2 có 6 chỗ màu đỏ gán tay** (`#CB5151` ×2, `#BC4E4E`, `#E40000`, `#E23939`, `#D91C1C`) trên các thẻ, thanh, donut: cần mở xem đây là cảnh báo có điều kiện hay đỏ cố định (ghi vào mục checklist ở `08-publish-checklist.md`).

### C3. Định dạng số
- Measure đặt `#,0` (giá trị thật giữ đầy đủ); rút gọn làm ở visual bằng *Display units*: GMV `13,5 triệu` (M), số đơn `98,2K`, phần trăm một chữ số `93,2%`; luôn ghi đơn vị (BRL, ngày, %) ở tiêu đề hoặc nhãn trục. [`huong-dan/dashboards/README.md` §3]
- Trong file tổng, số visual có thiết lập Display units: DB1 Tổng quan 5, DB1 Sản phẩm 5, DB2 1, DB3 3 + 3 (chi tiết bang), DB4 1 + 5 (chi tiết seller). [PBI] (số này chỉ cho biết có thiết lập; chưa kiểm hiển thị, xem checklist.)
- Tiêu đề biểu đồ trong file tổng là **cụm danh từ có đơn vị** ("Doanh số theo tháng (BRL)", "Thời gian giao của bang theo tháng (ngày)"), không dùng dạng câu hỏi; khớp quy ước slide của P13.

### C4. Bộ lọc InWindow cho mọi trang
- File tổng có **bộ lọc mức báo cáo** `dim_date[InWindow]` (áp cho mọi trang, kể cả trang drill-through và tooltip): chỉ giữ 01/2017 → 08/2018 (20 tháng). [PBI]
- Lý do: dữ liệu 2016 và cuối 2018 rất thưa, nên dashboard bỏ phần thưa để số so sánh được và dự báo không bị méo. Toàn bộ dữ liệu: GMV 13.494.400,74 BRL; cửa sổ: 13.449.529,68 BRL. [DB1 §9]
- Hệ quả khi nói: slide có ảnh dashboard dùng số cửa sổ; slide tổng quan kho dùng số toàn bộ. Trang chọn số "toàn giai đoạn" (bảng mart `v_seller_by_channel` của DB4) phải ghi rõ trên tiêu đề.

## D. Mô hình Power BI

| Thành phần | Mô hình gốc (`powerbi/olist_base`, trong repo) | File tổng (PBIP `semi_final`) | Nguồn |
| --- | ---: | ---: | --- |
| Bảng | **46** (1 bảng measure `_Measures`, dim, fact, bảng `v_*` từ mart) | **47**: thêm `DimState` (bảng tính toán từ `fact_state_year`; dùng ở D8 và thẻ bang của DB4 chi tiết seller) | `definition/tables/*.tmdl` |
| Quan hệ | **33** (23 hoạt động, 10 không hoạt động) | **35** (25 hoạt động, 10 không hoạt động): thêm 2 quan hệ tới `DimState` | `relationships.tmdl` |
| Measure | **76** | **100**, trong đó 99 có công thức (24 measure thêm, 1 trong số đó là measure rỗng tên `Measure` nên xoá) | `_Measures.tmdl` |

24 measure thêm ở file tổng (công thức ghi ở `powerbi/measures.md` mục 9): 13 measure cho ba thẻ KPI của DB1 (`KPI GMV`, `KPI Orders`, `KPI AOV`, mỗi thẻ kèm `prev`, `delta`, `color`, riêng Orders có thêm `KPI Orders n` là số thô), `Orders last month`, `AOV last month`, `GMV per normal day`, `Color holiday`, `Color Late rate`, `Color Seller late rate`, `Color MQL to won rate`, `DB3 bang đang xem`, `Freight per order`, `Seller orders` và `Measure` (rỗng). Bảy measure cũ (`On-time rate`, `Late rate`, `Avg lead days`, `Avg promised days`, `Reviews`, `Avg review`, `% negative`) được sửa để slicer sản phẩm và vùng lọc đúng (nhánh `TREATAS`); giá trị khi không lọc không đổi.

Số cho slide 3 (đếm từ PBIP ngày 28/11/2026): **47 bảng, 35 quan hệ, 99 measure có công thức**. Chú thích nhỏ: "mô hình gốc 46 bảng, 33 quan hệ, 76 measure; file tổng thêm bảng `DimState` và các measure KPI, màu".

Role-playing date (slide 6, Lướt): mỗi fact có một quan hệ ngày **hoạt động** (ngày mua) và các quan hệ **không hoạt động** (ngày giao, ngày chốt, hạn giao…); muốn tính theo ngày khác thì gọi `USERELATIONSHIP` trong `CALCULATE`, vẫn chỉ một bảng `dim_date`. [MEAS]

```dax
Delivered orders by delivery date =
CALCULATE ( [Delivered orders],
    USERELATIONSHIP ( fact_order_fulfillment[delivered_date_key], dim_date[date_key] ) )

Won deals by won date =
CALCULATE ( [Won deals],
    USERELATIONSHIP ( fact_lead_funnel[won_date_key], dim_date[date_key] ) )
```

Ghi chú nói: 10 quan hệ không hoạt động chính là các "ngày thứ hai" này; nhờ vậy không có đường đi mơ hồ (ambiguous path). [`huong-dan/04-cau-hoi-van-dap.md` Q36]

## Việc còn mở của file này
- Số bảng, quan hệ, measure của file tổng đã chốt theo PBIP `semi_final` (47 / 35 / 99); đếm lại nếu nhóm sửa tiếp.
- Ảnh `4_mo_hinh_power_bi.png` (Model view) chưa có: xem `danh-sach-anh-can-chup.md`.
- DB4 chưa có trang tooltip `Tooltip_Kenh` (hướng dẫn `DB4.md` có): nếu nhóm bổ sung thì cập nhật cột Tooltip của bảng A (DB4: 1, cộng 5).
