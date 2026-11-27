# Danh sách ảnh cần chụp (phần Dashboard)

Gộp mọi ảnh mà các file `01`…`09` trỏ tới. Chụp từ **file tổng** `powerbi/DB_nhom_19_half_done.pbix` (sau khi nhóm góp ý xong).

**Nơi đặt ảnh:** `figures/human_takes/<tên file>` (P13 đọc ở đây; chưa có thì dùng khung chờ, thả ảnh đúng tên rồi chạy lại bước sinh pptx). Không commit ảnh lớn hơn 5 MB.

**Cách chụp chung:**
- Mở file ở chế độ xem (Reading view), *View → Fit to page*, bỏ chọn mọi slicer (nút *Đặt lại bộ lọc* trên thanh tiêu đề); độ phân giải màn hình từ 1920 × 1080; lưu PNG.
- Trang ẩn (DB1 Sản phẩm, Chi tiết bang, Chi tiết seller, các trang tooltip) không hiện trên thanh trang: vào bằng nút điều hướng hoặc bằng drill-through như ghi ở cột *Thao tác*.
- Ảnh tooltip: bật bộ hẹn giờ của công cụ chụp (3 giây), rê chuột rồi giữ yên cho tới khi chụp.
- Sau khi chụp, đối chiếu số trên ảnh với số ghi ở cột *Số cần thấy*; lệch thì báo người dựng trước khi đưa vào slide.
- Cột *Ai chụp* là đề xuất (chưa gán người; Phú quyết): người dựng dashboard đó chụp ảnh của dashboard mình, người giữ file tổng chụp phần chung.

| # | Tên file | Trang / vị trí trong file tổng | Thao tác trước khi chụp | Số cần thấy (cửa sổ 01/2017–08/2018) | Có sẵn? | Ai chụp (đề xuất) | Dùng ở |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | `4_DB1_ca_trang.png` | *DB1 · Tổng quan* | bỏ chọn slicer | GMV 13,45 triệu BRL; 97.905 đơn; AOV 137,37 | chưa | Người 1 | `02-DB1.md` |
| 2 | `4_DB1_du_bao.png` | cùng trang; visual "Doanh số theo tháng (BRL)" | *Focus mode* (biểu tượng phóng to); kiểm đường dự báo và dải tin cậy đang hiện | đỉnh 1.003.862 BRL tháng 11/2017 | chưa | Người 1 | `02-DB1.md` |
| 3 | `4_DB1_san_pham.png` | *DB1 · Sản phẩm* | bấm nút "Chi tiết sản phẩm" ở trang Tổng quan | Pareto 18/74 danh mục | chưa | Người 1 | `02-DB1.md` |
| 4 | `4_DB1_tooltip.png` | tooltip `Tooltip_Thang` | rê chuột vào tháng 2017-11 trên đường doanh số | GMV 11/2017; GMV YoY trống (chưa có năm trước) | chưa | Người 1 | `02-DB1.md` |
| 5 | `4_DB2_ca_trang.png` | *DB2 Giao hàng và trải nghiệm khách* | bỏ chọn slicer | đúng hạn 93,2%; giao 12,5 ngày; review 4,09; tiêu cực 14,6%; quay lại 3,11% | chưa (ảnh #8 là bản của Người 2) | Người 2 | `03-DB2.md` |
| 6 | `4_DB2_key_influencers.png` | visual Key Influencers | *Focus mode*; chọn kết quả *Tiêu cực*; bấm yếu tố đứng đầu để hiện biểu đồ chi tiết | giao trễ đứng đầu (×5,56; bốn hạng đầu ở `gia-tri-doc-tay.md`) | chưa | Người 2 | `03-DB2.md` |
| 7 | `4_DB2_tooltips_muc_tre.png` | trang `Tooltip_Muc_tre` | – | **thẻ "Điểm trung bình" đang 3,08 (sai, phải 4,09)**: chỉ dùng sau khi Người 2 sửa | **có** `attach/Nguoi 2/ảnh/` | Người 2 (chụp lại sau sửa) | `03-DB2.md` |
| 8 | `4_DB2_khach_hang.png` | ảnh cả trang DB2 bản của Người 2 | – | có ma trận cohort và 2 thẻ không có trong file tổng; chỉ dùng tạm cho khung chờ | **có** `attach/Nguoi 2/ảnh/` | – | `03-DB2.md` |
| 9 | `4_DB3_ca_trang.png` | *DB3 Địa lý và phí vận chuyển* | bỏ chọn slicer | phí 16,6%; MA 26,2%; RR 27,8%; SP 13,8% | chưa (Người 3 đặt tên `4_DB3_trang1_dia_ly.png`, chưa nằm trong `attach/`) | Người 3 | `04-DB3.md` |
| 10 | `4_DB3_chi_tiet_bang.png` | *DB3 Chi tiết bang* | ở trang chính chuột phải thanh MA → *Drill through* → *Chi tiết theo bang* | MA: 118,6 nghìn BRL; 732 đơn; 26,2%; 21,5 ngày; 17,5% | chưa | Người 3 | `04-DB3.md`, `06-olap-di-sau.md` |
| 11 | `4_DB3_tooltip.png` | tooltip `Tooltip_Bang` | rê chuột vào MA trên "Tỷ lệ phí vận chuyển theo Bang" | 4 thẻ của MA, thẻ phí và thẻ trễ màu đỏ | chưa | Người 3 | `04-DB3.md` |
| 12 | `4_DB3_drill_down.png` (cũng dùng làm `4_OLAP_drill_down.png`) | ma trận "Phí vận chuyển theo vùng → bang → thành phố" | ghép 3 khung: mở rộng Nordeste → MA → thành phố của MA (*Expand to next level*) | Nordeste 21,7%; MA 26,2%; 82/121 thành phố trên 25% | chưa | Người 3 | `06-olap-di-sau.md` |
| 13 | `4_OLAP_roll_up.png` | cùng ma trận, thu gọn ở cấp Vùng | *Drill up* hết cỡ | Norte 22,7%; Nordeste 21,7%; Sudeste 15,2% | chưa | Người 3 | `06-olap-di-sau.md` |
| 14 | `4_OLAP_slice.png` | *DB3* chính | slicer Vùng = Nordeste | GMV 1,53 triệu BRL; phí 21,7% | chưa | Người 3 | `06-olap-di-sau.md` |
| 15 | `4_OLAP_dice.png` | *DB3* chính | slicer Vùng = Nordeste **và** Cỡ hàng = S | phí 27,0%; GMV 391.455 BRL | chưa (chỉ đúng nếu slicer cỡ hàng đã lọc cả hai measure Late rate và Avg lead days; xem `powerbi/SUA-DB3-FILE-TONG.md`) | Người 3 | `06-olap-di-sau.md` |
| 16 | `4_DB4_ca_trang.png` | *DB4 Thu hút và hiệu quả seller* | bỏ chọn slicer | 8.000 → 842 → 379; tỷ lệ chốt 10,5%; unknown 16,7%; email 3,0% | chưa | Người 4 (người giữ file tổng) | `05-DB4.md` |
| 17 | `4_DB4_chi_tiet_seller.png` | *DB4 Chi tiết seller* | ở bảng "Seller từ funnel…" chuột phải seller `7d13fca1…` (kênh Unknown, SP) → *Drill through*; hoặc dùng nút "Chi tiết theo Seller" | 565 đơn; GMV 113.629 BRL; trễ 11,47% | chưa | Người 4 | `05-DB4.md` |
| 18 | `4_DB4_tooltip.png` | tooltip theo trường ở "GMV mỗi seller có đơn theo kênh" | rê chuột vào cột Email | 6 seller có đơn; cờ mẫu nhỏ | chưa | Người 4 | `05-DB4.md` |
| 19 | `4_mo_hinh_power_bi.png` | *Model view* (khung nhìn mô hình) | sắp xếp bảng gọn: fact ở giữa, dim xung quanh; ẩn bảng `v_*` nếu rối | 47 bảng trong file tổng (46 + `DimState`) | chưa | người giữ file tổng | `01-tong-quan-dashboard.md` |
| 20 | `4_qr_dashboard.png` | – (`figures/4_qr_dashboard.png`) | sau khi publish: Edge → ⋯ → *Share* → *Create QR code for this page* | link công khai | chưa; chờ publish | Phú | `08-publish-checklist.md` |
| 21 | `4_D8_mot_trang.png` | trang "DB5 Thị trường" (D8, chương 5) | bỏ chọn slicer | – | chưa | Phú | ngoài phạm vi Người 4 (ghi để đủ danh sách) |

Ảnh không cần chụp mới:
- `4_DB3_thanh_phi_theo_bang.png`: cắt từ #9 (thanh "Tỷ lệ phí vận chuyển theo Bang") cho slide "Đi sâu (1/4)"; cắt bằng `scripts/cat_anh.py`, ghi thành file mới đuôi `_tc.png`.
- Bản đồ bộ dashboard và các sơ đồ khuôn trang, 3 bước thiết lập, 4 bước publish: P13 vẽ bằng shape, không cần ảnh.

Thống kê: 21 dòng. Có sẵn 2 (#7, #8), trong đó #7 phải chụp lại sau khi Người 2 sửa tooltip. Nhóm cần chụp mới 17 ảnh (#1–#6, #9–#19). Phú lo 2 ảnh (#20, #21).
