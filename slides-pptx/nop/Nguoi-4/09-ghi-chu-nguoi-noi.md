# 09 – Ghi chú người nói (phần Dashboard, khoảng 9 phút)

Lời nói cho 7 slide của Người 4, theo thứ tự ở mục 5 của `huong-dan/phan-viec/Nguoi-4.md`. Số lấy từ các file 01–08 (mỗi số đã có nguồn ở đó): số cửa sổ 01/2017–08/2018 khi nói về ảnh dashboard. Mỗi slide 2–4 câu; dòng *Demo* là gợi ý thao tác trực tiếp trên Power BI (hoặc ảnh chụp dự phòng).

| # | Slide | Thời gian gồm demo | File nguồn |
| ---: | --- | ---: | --- |
| 1 | Bản đồ bộ dashboard | 1 phút 15 giây | `01-tong-quan-dashboard.md` |
| 2 | DB1 – tổng quan doanh thu | 1 phút 30 giây | `02-DB1.md` |
| 3 | DB2 – giao hàng và trải nghiệm khách | 1 phút 30 giây | `03-DB2.md` (`chờ Người 2`) |
| 4 | DB3 – địa lý, OLAP, drill-through | 1 phút 45 giây | `04-DB3.md`, `06-olap-di-sau.md` |
| 5 | DB4 – thu hút và hiệu quả seller | 1 phút 30 giây | `05-DB4.md` |
| 6 | Checklist, publish và QR | 1 phút | `08-publish-checklist.md` |
| 7 | Bài học tổng kết | do P14 viết (`slides-pptx/nop/bai-hoc/`) | – |

Cộng 6 slide có lời ở đây: 8 phút 30 giây; slide 7 lấy phần thời lượng còn lại.

---

## Slide 1 – Bản đồ bộ dashboard

Nhóm có bốn dashboard, mỗi dashboard một loại phân tích mà môn học yêu cầu: DB1 theo dòng thời gian có dự báo, DB2 vận hành kèm thống kê bằng Key Influencers, DB3 OLAP, DB4 vận hành theo funnel. Cả bốn dùng chung một mô hình sao và cùng định nghĩa KPI: mô hình gốc có 46 bảng, 33 quan hệ, 76 measure. Mọi dashboard theo cùng một khuôn trang, có nút chuyển giữa D1 đến D4, và đều lọc cùng cửa sổ 01/2017 đến 08/2018. Hai chỗ đi sâu là drill-through: DB3 sang chi tiết bang, DB4 sang chi tiết seller.

*Demo:* mở trang DB1, bấm lần lượt nút D2, D3, D4 để thấy cùng một khuôn.

## Slide 2 – DB1: tổng quan doanh thu

Câu hỏi của ban điều hành là doanh thu tăng hay giảm. GMV cửa sổ là 13,45 triệu BRL từ 97.905 đơn, AOV 137,37 BRL. Doanh thu đạt đỉnh 1,0 triệu BRL ở tháng 11/2017, tăng 52,1% so với tháng 10, nhờ Black Friday ngày 24/11 một ngày bán 152.654 BRL. Cũng tháng đó, đúng hạn tụt từ 95,8% xuống 87,6%, thấp hơn mục tiêu 95%: cao điểm làm giao chậm. Đường dự báo ba điểm chỉ để thấy hướng đi vì dữ liệu mới có 20 tháng.

*Demo:* rê chuột vào tháng 11/2017 trên đường doanh số để hiện tooltip; bấm vùng Sudeste ở biểu đồ donut rồi drill xuống bang (Sudeste chiếm 65,4% GMV).

## Slide 3 – DB2: giao hàng và trải nghiệm khách (`chờ Người 2` bổ sung và xác nhận)

Olist hứa giao trung bình 24,3 ngày nhưng thực tế chỉ 12,5 ngày, nên chỉ số đúng hạn 93,2% dễ đạt và không nói hết trải nghiệm. Khi trễ thì điểm review rơi từ 4,29 xuống 3,29 nếu trễ một đến ba ngày, và 1,70 nếu trễ trên bảy ngày. Visual Key Influencers xếp giao trễ đứng đầu các yếu tố đi kèm review tiêu cực (khả năng tăng 5,38 lần theo ảnh của Người 2); đây là liên hệ thống kê, không chứng minh nhân quả.

*Demo:* trên visual Key Influencers chọn kết quả Tiêu cực, chỉ vào yếu tố đứng đầu; rê chuột vào cột điểm review của nhóm trễ để hiện tooltip.

## Slide 4 – DB3: địa lý, drill-down và drill-through

Phí vận chuyển chiếm 16,6% giá hàng toàn sàn, nhưng nặng ở vùng xa: Norte 22,7%, Nordeste 21,7%, trong khi Sudeste 15,2%. Cả mười bang phí cao nhất đều thuộc hai vùng này. Từ Nordeste, drill xuống thì bang MA cao nhất với 26,2%; xuống tiếp, 82 trên 121 thành phố của MA có phí trên 25%. Chuột phải MA để drill-through sang trang chi tiết: 732 đơn, giao trung bình 21,5 ngày, trễ 17,5%, khoảng cách seller đến khách trung bình 2.106 km so với 248 km ở São Paulo.

*Demo:* ma trận Vùng → Bang → Thành phố: bấm mũi tên drill-down hai lần; sau đó chuột phải MA ở biểu đồ phí → Drill through → Chi tiết theo bang; rê chuột vào MA để hiện tooltip.

## Slide 5 – DB4: thu hút và hiệu quả seller

Funnel có 8.000 khách tiềm năng, chốt được 842 deal, tức 10,5%, và chỉ 379 seller bán được đơn; còn 463 deal đã chốt nhưng chưa bán. Kênh unknown chốt tốt nhất với 16,7%, kênh email chỉ 3,0% trên 493 khách. Seller từ funnel chỉ tạo khoảng 5% GMV của sàn. Vì vậy so sánh kênh phải kèm cỡ mẫu: email chỉ có 6 seller có đơn, other chỉ có 2. Drill-through vào một seller cho thấy seller lớn nhất funnel bán 113.629 BRL nhưng trễ 11,5%.

*Demo:* bấm một kênh ở slicer Nhóm kênh; ở bảng seller chuột phải dòng đầu → Drill through → Chi tiết seller; rê chuột vào cột Email để thấy cờ mẫu nhỏ.

## Slide 6 – Checklist, publish và QR

Cả bốn dashboard đủ các mục thầy yêu cầu: dự báo ở DB1, Key Influencers ở DB2, drill-down ở DB3, drill-through ở DB3 và DB4, tooltip ở DB1, DB2, DB3. Màu đỏ chỉ xuất hiện qua định dạng có điều kiện bằng DAX khi giá trị vượt ngưỡng, ví dụ phí trên 25% hay đúng hạn dưới 90%. Còn hai việc: DB4 cần thêm drill-down và tooltip, và publish lên web. Quét mã QR để xem cả bốn dashboard.

*Demo:* mở slide QR; nếu mất mạng thì chuyển sang ảnh chụp dự phòng (`danh-sach-anh-can-chup.md`). Câu trên về hai việc còn lại chỉ nói nếu đến ngày nói vẫn chưa xong; sửa câu cho khớp tình trạng lúc đó.

## Slide 7 – Bài học tổng kết

Nội dung do P14 viết ở `slides-pptx/nop/bai-hoc/`; lời nói sẽ ghép vào đây sau khi nhóm góp ý. Gợi ý nối từ slide 6: "Điều nhóm học được nhiều nhất không nằm ở biểu đồ mà ở định nghĩa số": hai cách đo GMV (13,49 và 13,59 triệu BRL) và điểm review đúng hạn sửa từ 4,21 thành 4,29 (`huong-dan/phan-viec/Nguoi-4.md` mục 3).

---

## Câu hỏi có thể bị hỏi (tham chiếu nhanh)
- Drill-down, drill-through và tooltip khác nhau thế nào: Q-D2.
- Dự báo có đáng tin không: Q-D3. Màu đỏ dùng khi nào: Q-D4. Publish to web có an toàn không: Q-D5. Vì sao DB4 ghi cỡ mẫu: Q-D6.
- Vì sao review vẫn tệ ở đơn trễ khi đúng hạn 93,2%: Q33. Role-playing date: Q36. Làm sao bảo đảm số đúng: Q37.
(Nguồn: `huong-dan/04-cau-hoi-van-dap.md`.)
