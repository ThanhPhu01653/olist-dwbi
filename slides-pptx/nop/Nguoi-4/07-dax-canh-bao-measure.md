# 07 – DAX cảnh báo và thư viện measure

Nguồn: `powerbi/olist_base/olist_base.SemanticModel/definition/tables/_Measures.tmdl` `[TMDL]` (76 measure của mô hình gốc), `powerbi/measures.md`, file tổng `[PBI]` (đọc tham chiếu measure trong từng visual), `powerbi/SUA-DB3-FILE-TONG.md` `[SUA-DB3]` (ngưỡng `Color Late rate`).

## Slide đề xuất

| # | Tiêu đề (≤ 65 ký tự) | Cách | Hình | Nguồn số |
| ---: | --- | --- | --- | --- |
| 1 | DAX cảnh báo: 7 measure màu, đỏ chỉ khi vượt ngưỡng | Lướt | bảng ngưỡng (mục A) + hộp code `Color Freight ratio` | [TMDL], [PBI], [SUA-DB3] |
| 2 | DAX cảnh báo: gắn màu vào visual bằng fx trong 4 bước | Lướt | 4 ô nối mũi tên (shape) | [SUA-DB3], `huong-dan/dashboards/README.md` |
| 3 | Thư viện measure: 99 measure, 7 nhóm chủ đề | Lướt | bảng thư mục (mục B) | [PBIP `semi_final`] |

Tổng: 3 Lướt.

---

## A. DAX cảnh báo (định dạng có điều kiện bằng measure `Color …`)

Cơ chế: measure trả về **mã màu** (chuỗi hex). Visual gắn vào *Conditional formatting → Field value*, nên đổi màu theo dữ liệu và theo bộ lọc hiện tại. Bốn màu dùng chung: đỏ `#D64545` (xấu, vượt ngưỡng), vàng `#E0A100` (chú ý), xanh `#2E9E6B` (tốt), xám `#8A94A6` (thiếu dữ liệu). Bảng màu dữ liệu của theme không có đỏ, nên đỏ luôn có nghĩa là xấu. [TMDL; PBI]

### A1. Bảng ngưỡng và nơi gắn trong file tổng

| Measure | Điều kiện đỏ | Điều kiện vàng | Gắn vào (file tổng) [PBI] | Có trong repo |
| --- | --- | --- | --- | --- |
| `Color On-time rate` | On-time rate < 90% | < 95% | DB1: gauge "Mục tiêu giao hàng đúng hạn 95%" | có |
| `Color Cancel rate` | Cancel rate > 2% | > 1% | DB1: thẻ "Tỷ lệ hủy" | có |
| `Color Avg review` | Avg review < 3,8 | < 4,2 | DB1: thẻ "Điểm đánh giá TB" | có |
| `Color Freight ratio` | Freight ratio > 25% | > 18% | DB1 Sản phẩm (thẻ, phân tán); DB3 (6 visual trang chính, 2 ở Chi tiết bang, 1 ở tooltip) | có |
| `Color Late rate` | Late rate > 10% | > 5% | DB3: thẻ trang chính, thẻ Chi tiết bang, thẻ tooltip | **không** (chỉ file tổng); công thức ở `powerbi/measures.md` §9.2, ngưỡng khớp [SUA-DB3] |
| `Color MQL to won rate` | MQL to won rate < 5% | không có mức vàng; còn lại màu cam `#C8742A` | DB4: thanh "Tỷ lệ chốt MQL theo kênh (%)" | **không** (chỉ file tổng); công thức ở `powerbi/measures.md` §9.2 |
| `Color Seller late rate` | Seller late rate > 10% | > 5% | DB4 Chi tiết seller: thẻ tỷ lệ trễ | **không** (chỉ file tổng); công thức ở `powerbi/measures.md` §9.2 |

Trong repo còn 3 measure màu **chưa gắn vào visual nào của file tổng**: `Color % negative` (đỏ trên 20%, vàng trên 12%), `Color growth` (đỏ khi GMV MoM âm, xanh khi dương), `Color promised vs actual` (đỏ khi giao chậm hơn lời hứa, vàng khi sớm dưới 5 ngày, xanh từ 5 ngày); và `Alert text` (gom cảnh báo thành một dòng chữ). Trang DB2 dùng định dạng có điều kiện theo thang giá trị của `Late rate` thay vì measure `Color …`; ba thẻ KPI của DB1 dùng nhóm measure `KPI … color`. [PBI]

Quy tắc đỏ: đỏ chỉ xuất hiện khi giá trị vượt ngưỡng; một số màu đỏ gán tay trên DB2 cần kiểm (xem `01-tong-quan-dashboard.md` mục C2).

### A2. Hộp code cho slide 1 (chép từ `_Measures.tmdl`)

```dax
Color Freight ratio =
SWITCH ( TRUE (),
    ISBLANK ( [Freight ratio] ), "#8A94A6",
    [Freight ratio] > 0.25, "#D64545",
    [Freight ratio] > 0.18, "#E0A100",
    "#2E9E6B" )
```

Giải thích một dòng: `SWITCH ( TRUE (), … )` duyệt điều kiện từ trên xuống, trả mã màu đầu tiên đúng; trống thì xám, trên 25% đỏ, trên 18% vàng, còn lại xanh. Mẹo của Người 3: viết `r * 100 > 10` thay cho `r > 0.1` ở measure `Color Late rate` để máy cài định dạng số kiểu Việt Nam không đọc sai số thập phân. [SUA-DB3]

### A3. Các bước gắn fx (slide 2)

| Bước | Việc làm | Ví dụ (thẻ "Tỷ lệ giao trễ" ở DB3) |
| ---: | --- | --- |
| 1 | Viết measure trả mã màu trong bảng `_Measures` (thư mục *Cảnh báo màu*) | `Color Late rate` |
| 2 | Chọn visual → *Format visual* → ô màu cần đổi (*Callout value → Color*, màu cột, màu gauge…) → bấm **fx** | thẻ Tỷ lệ giao trễ |
| 3 | *Format style* = **Field value**; *What field should we base this on?* = measure `Color …` → OK | `Color Late rate` |
| 4 | Lặp lại cho mọi visual cùng chỉ số (trang chính, Chi tiết bang, tooltip) và kiểm bằng số thật | MA trễ 17,5% → đỏ; toàn sàn 6,8% → vàng |

[SUA-DB3 mục 3 và 4]. Kiểm thử mẫu của Người 3: không lọc gì 6,8% màu vàng; cỡ hàng XL 9,5% vàng; bang MA 17,5% đỏ.

## B. Thư viện measure (đếm theo thư mục hiển thị trong `_Measures.tmdl`)

Mô hình gốc có 76 measure; **file tổng có 100 measure (99 có công thức)** trong một bảng `_Measures`. Bảng dưới đếm theo thư mục hiển thị (display folder) của file tổng: 79 measure đã xếp thư mục, 21 chưa xếp (20 có công thức: nhóm `KPI …`, `Color …` mới, so sánh tháng, ngày lễ; và 1 measure rỗng nên xoá), danh sách ở `powerbi/measures.md` §9.1. [PBIP `semi_final`]

| Thư mục | Số measure | Ví dụ |
| --- | ---: | --- |
| DB1 Tổng quan và doanh thu \ Bán hàng | 8 | GMV, Orders, Items, AOV, Freight, Freight ratio |
| DB1 Tổng quan và doanh thu \ So sánh theo thời gian | 6 | GMV last month, GMV MoM %, GMV last year, GMV YoY %, GMV YTD |
| DB2 Giao hàng và trải nghiệm khách \ Xử lý đơn | 16 | On-time rate, Late rate, Avg lead days, Avg promised days, Promised vs actual (days) |
| DB2 Giao hàng và trải nghiệm khách \ Review và khách hàng | 8 | Avg review, % negative, Avg review - late delivery, Repeat customer rate |
| DB2 Giao hàng và trải nghiệm khách \ Thanh toán | 4 | Payment value, Payments, Avg installments, Payment share |
| DB3 Địa lý và phí vận chuyển | 3 | GMV by seller state, DB3 bang đang xem, Freight per order |
| DB4 Thu hút và hiệu quả seller \ Thu hút seller | 9 | MQLs, Won deals, MQL to won rate, Avg days to close, Sellers with first sale |
| DB4 Thu hút và hiệu quả seller \ Hiệu suất seller | 4 | Active sellers, Seller GMV (monthly), Seller late rate, Small sample warning |
| Cảnh báo màu | 9 | 8 measure `Color …` (thêm `Color Late rate`) và `Alert text` |
| D8 Thị trường Brazil | 11 | Population, GMV per 1000 pop, GMV USD, GMV real, GMV real YoY % |
| Giám sát ETL | 1 | Latest pass pct |
| Chưa xếp thư mục | 21 | 13 `KPI …` (thẻ KPI DB1), `Orders last month`, `AOV last month`, `GMV per normal day`, `Color holiday`, `Color Seller late rate`, `Color MQL to won rate`, `Seller orders`, `Measure` (rỗng) |
| **Cộng** | **100** (99 có công thức) | 14 (DB1) + 28 (DB2) + 3 (DB3) + 13 (DB4) + 9 (màu) + 11 (D8) + 1 (ETL) + 21 (chưa xếp) |

Cách nói gọn trên slide: "99 measure trong 7 nhóm chủ đề: DB1 14, DB2 28, DB3 3, DB4 13, cảnh báo màu 9, D8 11, giám sát ETL 1; 20 measure KPI và màu mới đang chờ xếp thư mục." (Nếu Nhi xếp xong thư mục thì cập nhật bảng.)

Ghi chú:
- Measure dùng chung giữa dashboard (ví dụ `GMV`, `Late rate`, `Avg lead days` dùng ở DB1, DB2, DB3) nằm ở thư mục của dashboard đầu tiên cần đến nó, nên DB3 chỉ có 1 measure riêng.
- Mỗi measure có giá trị kỳ vọng tính bằng SQL cho 4 phạm vi thời gian (toàn bộ, cửa sổ, năm 2017, tháng 11/2017) trong `powerbi/measures.md`; người dựng đối chiếu từng measure. [`huong-dan/04-cau-hoi-van-dap.md` Q37]
- File tổng có thêm 24 measure so với repo (số đã chốt 100 / 99 có công thức); công thức đã ghi ở `powerbi/measures.md` mục 9.
