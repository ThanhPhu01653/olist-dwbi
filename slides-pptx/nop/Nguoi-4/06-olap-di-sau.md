# 06 – Thao tác OLAP và phân tích đi sâu (trên DB3)

Nguồn số: `attach/Nguoi 3/goi-cho-Phu-nguoi3/noi-dung/GUI-NGUOI-4.md` `[GUI4]` (nhận xét `4_DB3_drill_down.png`), **truy vấn kho ngày 28/11/2026 `[SQL]` (khớp mọi số của GUI4)**, `handoff/geo-distance.md` `[GEO]`, file tổng `[PBI]`. Thao tác thực hiện trên ma trận và bản đồ của DB3 (phân cấp `dim_geography`: Vùng → Bang → Thành phố → Zip).

**Phạm vi số:** cửa sổ 01/2017–08/2018, không gồm đơn huỷ hoặc không khả dụng; "phí" luôn là phí vận chuyển / giá hàng.

## Slide đề xuất

| # | Tiêu đề (≤ 65 ký tự) | Cách | Hình | Nguồn số |
| ---: | --- | --- | --- | --- |
| 1 | OLAP – Roll-up và drill-down: Vùng → Bang → Thành phố | Nói kỹ | `4_OLAP_roll_up.png`, `4_OLAP_drill_down.png` | [GUI4], [SQL] |
| 2 | OLAP – Slice và dice: cắt theo vùng, rồi theo vùng và cỡ hàng | Vừa | `4_OLAP_slice.png`, `4_OLAP_dice.png` | [SQL] |
| 3 | Đi sâu (1/4) – Phát hiện bất thường: MA phí 26,2% giá hàng | Vừa | ảnh cắt thanh "Tỷ lệ phí vận chuyển theo Bang" (từ `4_DB3_ca_trang.png`) | [GUI4], [SQL] |
| 4 | Đi sâu (2/4) – Lọc bằng slicer về vùng Nordeste | Lướt | `4_OLAP_slice.png` | [SQL] |
| 5 | Đi sâu (3/4) – Drill-through vào MA, thiết lập 3 bước | Lướt | `4_DB3_chi_tiet_bang.png` + 3 ô nối mũi tên (shape) | [GUI4], [SQL] |
| 6 | Đi sâu (4/4) – Phát hiện, nguyên nhân, hành động cho MA | Vừa | bảng 3 cột | [SQL], [GEO] |

Tổng: 1 Nói kỹ, 3 Vừa, 2 Lướt. Khuôn: 4 bước của phần phân tích đi sâu (dò → slicer → drill-through → nguyên nhân và hành động).

---

## A. Thao tác OLAP (slide 1 và 2)

Mỗi ảnh một câu có số. Ảnh chụp từ file tổng, trang *DB3 Địa lý và phí vận chuyển*. Thao tác: roll-up / drill-down bằng mũi tên *Drill* trên ma trận "Phí vận chuyển theo vùng → bang → thành phố" (hoặc *Expand to next level* trên bản đồ); slice / dice bằng slicer Vùng, Cỡ hàng, Nhóm ngành, Năm. [PBI]

| Thao tác | Tên file | Ảnh cần có | Một câu có số |
| --- | --- | --- | --- |
| **Roll-up** (gộp lên cấp Vùng) | `4_OLAP_roll_up.png` | ma trận thu gọn ở cấp Vùng, 5 dòng | Ở cấp vùng, **Norte 22,7%** và **Nordeste 21,7%** giá hàng, trong khi Sudeste chỉ **15,2%** [SQL; GUI4 xác nhận hai số đầu] |
| **Drill-down** (xuống Bang → Thành phố) | `4_OLAP_drill_down.png` | ba khung liền nhau: Vùng (Nordeste) → Bang (MA) → Thành phố của MA | Từ Nordeste xuống bang, **MA cao nhất trong 9 bang (26,2%)**; xuống MA, **82/121 thành phố có phí trên 25%** giá hàng: ba lần bấm đến thủ phạm [GUI4; SQL] |
| **Slice** (cắt một chiều) | `4_OLAP_slice.png` | slicer Vùng = Nordeste, toàn bộ visual lọc theo | Chỉ vùng **Nordeste**: GMV **1,53 triệu BRL** (11,4% sàn), phí **21,7%** [SQL] |
| **Dice** (cắt nhiều chiều) | `4_OLAP_dice.png` | slicer Vùng = Nordeste **và** Cỡ hàng = S | Nordeste với hàng cỡ S: **27,0%** giá hàng (391.455 BRL GMV, 3.852 đơn), so với 13,3% của Sudeste với hàng cỡ L (2,37 triệu BRL GMV) [SQL] |

Ghi chú nói cho slide 1: roll-up và drill-down là hai chiều đi trên cùng một phân cấp (Vùng → Bang → Thành phố → Zip); bài học thiết kế là phân cấp phải **mang theo cấp trên**: có 303 tên thành phố xuất hiện ở từ hai bang trở lên (ví dụ "bom jesus" ở 6 bang), nên drill-down theo tên thành phố đơn thuần sẽ cộng nhầm hai nơi khác nhau [GUI4 bài học 2].

Ghi chú nói cho slide 2: slice giữ một chiều cố định, dice giữ nhiều chiều; cùng tương ứng `WHERE` đơn và `WHERE … AND …` trong ROLAP ở `sql/60_olap_examples/030_slice.sql`, `040_dice.sql` (`handoff/olap-examples.md`).

## B. Phân tích đi sâu 4 bước: phí vận chuyển Nordeste 21,7% → MA 26,2% → São Luís

### Slide 3 – Bước 1: Phát hiện bất thường
- Trên biểu đồ "Tỷ lệ phí vận chuyển theo Bang" (cột ngang, màu theo `Color Freight ratio`), **MA** nổi bật với **26,2%**, vượt ngưỡng 25% nên tô đỏ; toàn sàn 16,6%. [GUI4; SQL]
- Trong 10 bang phí cao nhất, cả 10 thuộc Norte hoặc Nordeste; RR 27,8% (mẫu rất nhỏ: 43 đơn, 7.627 BRL), MA 26,2% (732 đơn, 118.587 BRL). Chọn MA vì vừa phí cao vừa có đủ đơn. [SQL]

### Slide 4 – Bước 2: Lọc bằng slicer
- Slicer Vùng = Nordeste: còn 9 bang; MA 26,2%, PI 24,4%, SE 24,0%, … thấp nhất BA 19,7%. [SQL]
- Có thể lọc thêm Cỡ hàng = S: Nordeste cỡ S 27,0% so với 21,7% cả vùng (xem dice ở mục A). [SQL]

### Slide 5 – Bước 3: Drill-through vào bang MA
Ảnh `4_DB3_chi_tiet_bang.png`. Số của MA: GMV **118,6 nghìn BRL**, **732 đơn**, phí **26,2%**, giao TB **21,5 ngày**, trễ **17,5%**; São Luís lớn nhất (**50.343 BRL**, phí 24,1%); **77/121** thành phố phí trên 27%; giao lâu nhất ở **11/2017 (30,4 ngày)** và **02/2018 (29,3 ngày)**. [GUI4; SQL]

**Cách thiết lập (bảng 3 bước, ô nối mũi tên)**:

| Bước | Việc làm trong Power BI | Kết quả |
| ---: | --- | --- |
| 1 | Tạo trang mới *DB3 Chi tiết bang*; *Page information → Type = Drillthrough*; kéo `dim_geography[state_code]` vào ô *Drill through* (bật *Keep all filters*) | Trang chỉ hiện khi người xem chọn một bang |
| 2 | Đặt visual chi tiết: 5 thẻ (GMV, đơn, phí, giao TB, trễ), bảng "Doanh số theo thành phố", cột "GMV của bang theo tháng", đường "Thời gian giao của bang theo tháng"; thêm nút *Quay lại* (*Insert → Buttons → Back*) | Mọi visual tự lọc theo bang đã chọn |
| 3 | Kiểm tra: chuột phải một cột / bong bóng / dòng ma trận của MA → *Drill through* → *Chi tiết theo bang* | Sang trang chi tiết MA, mọi bộ lọc giữ nguyên |

Cấu hình trong file tổng khớp ba bước này: trang loại *Drillthrough*, trường `dim_geography[state_code]`, nút `Back` "Quay lại". [PBI]

### Slide 6 – Bước 4: Phát hiện, nguyên nhân, hành động

| Phát hiện | Nguyên nhân (yếu tố đi kèm) | Hành động |
| --- | --- | --- |
| MA phí **26,2%** giá hàng (toàn sàn 16,6%), giao **21,5 ngày** (toàn sàn 12,5), trễ **17,5%** (toàn sàn 6,8%) [GUI4; SQL] | Seller ở xa: khoảng cách seller → khách TB ở MA **2.106 km** so với **248 km** ở SP; chỉ **1,8%** dòng hàng MA có seller cùng bang, SP là 75,8% [SQL: `v_shipping_distance`, toàn bộ dữ liệu có toạ độ, không gồm đơn Failed] | Làm việc với hãng vận chuyển theo tuyến đến MA, bắt đầu từ São Luís (50.343 BRL) |
| Hai đỉnh giao chậm: **30,4 ngày (11/2017)** và **29,3 ngày (02/2018)** [GUI4; SQL] | Hãng vận chuyển chậm: 26,4 và 25,1 ngày (thường khoảng 16); seller vẫn khoảng 4 ngày. Cả sàn cùng chậm (Black Friday 11/2017). Mẫu nhỏ: 53 và 55 đơn [CSV gốc Olist, đơn delivered, theo tháng mua] | Báo trước hãng vận chuyển, nới ngày hứa giao cho Norte, Nordeste vào tháng 11 và tháng 2 |
| **77/121** thành phố của MA phí trên 27% [SQL] | Phần lớn là thành phố nhỏ, ít đơn (São Luís chiếm 42% GMV của MA) | Xem xét seller hoặc điểm nhận hàng gần hơn cho cụm thành phố nhỏ |

Lưu ý khi nói: các nguyên nhân là yếu tố **đi kèm** quan sát được, không phải kết luận nhân quả (`handoff/geo-distance.md`: tương quan không chứng minh nhân quả). Quan hệ chung giữa khoảng cách, phí và lead time toàn sàn: dưới 100 km → trên 1.000 km, phí TB 11,75 → 31,65 BRL và lead time 6,5 → 19,0 ngày [GEO].

## C. Bài học thiết kế đi kèm (đưa vào ghi chú, nếu còn thời gian)
- **Phân cấp mang theo cấp trên:** 303 tên thành phố trùng ở ≥ 2 bang (ví dụ "bom jesus" ở 6 bang). [GUI4]
- **Measure trên nhiều fact phải kiểm bộ lọc:** slicer cỡ hàng ban đầu không lọc ngày giao và tỷ lệ trễ; sau khi sửa bằng `TREATAS`, cỡ XL cho 15,2 ngày và 9,5% trễ thay vì 12,5 ngày và 6,8%. [GUI4; `powerbi/SUA-DB3-FILE-TONG.md`] (Phần bài học này thuộc P14; nhắc ở đây để khớp câu chuyện.)

## Việc còn mở
- Bốn ảnh OLAP và ảnh cắt thanh phí: cần chụp từ file tổng (xem `danh-sach-anh-can-chup.md`). `4_DB3_drill_down.png` của Người 3 có thể dùng lại làm `4_OLAP_drill_down.png` nếu cùng số.
- Nguyên nhân hai đỉnh giao chậm ở MA: đã kiểm từ CSV gốc (29/11/2026). Seller → hãng 3,98 và 4,13 ngày (bình thường khoảng 3–4,6); hãng → khách 26,42 và 25,14 ngày (bình thường 13,4–17,8). Cả sàn: giao TB 15,16 (11/2017) và 16,95 ngày (02/2018), trễ 12% và 14%; đơn delivered 10/2017 → 11/2017: 4.478 → 7.288.
