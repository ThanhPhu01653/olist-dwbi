# 04 – 61 câu giảng viên có thể hỏi (kèm trả lời có số liệu)

*Số liệu từ `olist_dw` ở trạng thái cuối (99.441 đơn, GMV 13.494.400,74 BRL). Mỗi câu trả lời 2–4 câu để nói được trong 30–60 giây; phần "Xem thêm" chỉ nơi có bằng chứng.*

## A. Thiết kế mô hình (10 câu)
**1. Vì sao chọn chủ đề Order Management và ghép thêm Marketing Funnel?**
Order Management theo Kimball có đủ giao dịch đơn, chu trình xử lý đơn, thanh toán và đánh giá. Ghép thêm Marketing Funnel (8.000 MQL, 842 deal) cho **hai hệ thống nguồn** và một quy trình thứ hai (thu hút seller), nối qua `seller_id`, nên trả lời được câu hỏi xuyên quy trình: seller đến từ kênh nào thì bán tốt. *Xem thêm: `docs/DW_DESIGN.md` mục 1.*

**2. Grain của từng bảng fact là gì và vì sao chọn như vậy?**
`fact_order_item` = 1 dòng hàng của 1 đơn (112.650 dòng) vì giá và phí vận chuyển nằm ở mức dòng hàng; `fact_order_fulfillment` = 1 đơn (99.441); `fact_payment` = 1 lần thanh toán (103.886); `fact_review` = 1 review (99.224); `fact_lead_funnel` = 1 MQL (8.000); `fact_seller_monthly` = 1 seller × 1 tháng (36.583). Grain mịn nhất cho phép cộng lên mọi cấp.

**3. Vì sao `fact_order_fulfillment` là accumulating snapshot?**
Một đơn đi qua nhiều mốc (mua → duyệt → bàn giao → giao, kèm ngày dự kiến) và ta muốn đo thời gian giữa các mốc trên **một dòng** (`approval_hours` 10,3 giờ, `handling_days` 2,9 ngày, `transit_days` 9,3 ngày). Dòng được cập nhật (upsert theo `order_id`) khi đơn sang mốc mới; mốc chưa xảy ra có khoá ngày −1. Nếu dùng transaction fact thì phải tự ghép nhiều dòng để tính khoảng thời gian.

**4. Vì sao có thêm `fact_seller_monthly` kiểu periodic snapshot và vì sao lưu dày đặc?**
Để theo dõi hiệu suất seller theo tháng mà không phải tính lại từ 112 nghìn dòng hàng (scorecard nhanh gấp đôi). Dày đặc (36.583 dòng thay vì 16.441 dòng thưa) để **thấy được seller ngừng bán** (tháng `orders = 0`), điều mà bảng thưa che mất.

**5. `dim_seller` là conformed dimension nghĩa là gì?**
Cùng một bảng chiều được cả hai quy trình dùng: `fact_order_item` (bán hàng) và `fact_lead_funnel`/`fact_seller_monthly` (thu hút seller). Nhờ đó nối được "kênh thu hút → GMV": kênh Paid có 204 seller, 103 seller có đơn, GMV 153.720 BRL. Seller chỉ có trong CRM (462 deal chưa bán) vẫn có dòng với địa chỉ Unknown.

**6. SCD2 hoạt động thế nào trên dữ liệu này?**
Mỗi `customer_id` trong nguồn sinh ra cho từng đơn, nên khách thật (`customer_unique_id`) có thể đổi mã bưu chính qua các đơn. Kho sắp đơn theo thời gian; mỗi lần zip đổi thì mở **phiên bản mới** (`effective_from` = ngày mua, bản cũ `effective_to` = ngày trước). Kết quả: 96.096 khách → 96.338 phiên bản (96.339 dòng kể cả dòng Unknown `-1`); 236 khách có ≥ 2 phiên bản (nhiều nhất 4). Fact tra `customer_key` theo phiên bản có hiệu lực **tại ngày mua** nên báo cáo địa lý theo lịch sử vẫn đúng. *Xem thêm: `01-pipeline-bang-loi.md` mục 2.*

**7. Vì sao chọn SCD2 cho khách khi chỉ 0,26% khách đổi zip?**
Vì chi phí thấp (thêm 242 dòng so với 96.096 khách, +0,25%) mà có ví dụ SCD2 thật trên dữ liệu thật để minh hoạ cho báo cáo. Quyết định ghi trong nhật ký của `DW_DESIGN.md`.

**8. Role-playing dimension là gì, dự án dùng ở đâu?**
Một bảng chiều đóng nhiều vai. `dim_date` có 5 vai trong `fact_order_fulfillment` (mua, duyệt, bàn giao, giao, dự kiến) và 3 vai trong `fact_lead_funnel`; `dim_geography` có vai khách và vai seller; `dim_sales_rep` có vai SDR/SR. Trong SQL: join nhiều lần; trong Power BI: một quan hệ Active + các quan hệ Inactive gọi bằng `USERELATIONSHIP`.

**9. Junk dimension dùng để làm gì ở đây?**
Deal có 7 thuộc tính nhỏ (phân khúc, loại lead, hồ sơ hành vi, loại hình, có công ty, có GTIN, tồn kho). Gom thành `dim_lead_profile` (503 tổ hợp) thay vì rải 7 cột vào fact giúp fact gọn, và nhóm/lọc bằng một khoá.

**10. Vì sao dùng khoá thay thế thay vì dùng mã nguồn?**
Mã nguồn là chuỗi 32 ký tự và có thể thay đổi/không duy nhất giữa hệ thống; khoá số nguyên nhỏ, join nhanh, và **bắt buộc** cho SCD2 (một khách nhiều dòng). Mỗi chiều có dòng Unknown `-1` để fact không bao giờ có khoá rỗng.

## B. ETL và nạp dữ liệu (8 câu)
**11. Kiến trúc các lớp và vai trò từng lớp?**
Nguồn (`oltp`, `crm`) → staging (bản sao thô + mã lô) → ODS (làm sạch, cờ lỗi) → dw (hình sao) → mart (tổng hợp) → Power BI. Tách lớp để chỗ nào hỏng biết ngay, có thể đối soát số dòng từng lớp: staging 1.559.764 = ODS + dòng bị loại. *Xem thêm: `01-pipeline-bang-loi.md`.*

**12. Nạp tăng dần được mô phỏng và thực hiện thế nào?**
Dữ liệu Kaggle là ảnh tĩnh, nên nạp ban đầu đến 31/12/2017 (45.430 đơn) rồi `simulate_increment` đổ thêm **11 đợt hằng tháng** (01–11/2018, tổng 286.144 bản ghi). Mỗi đợt `extract` chỉ lấy dòng chưa có ở staging (đơn theo watermark thời gian), dimension cập nhật theo SCD, fact giao dịch thêm dòng, snapshot được upsert/tính lại. Mỗi đợt mất khoảng 20 giây gồm cả test.

**13. Làm sao biết kết quả nạp tăng dần đúng?**
Nạp full toàn bộ nguồn vào một database riêng rồi so với database sau 11 đợt bằng checksum nội dung trên khoá tự nhiên: **16/16 bảng dim/fact khớp** số dòng, tổng tiền và nội dung. Ngoài ra chạy lại một đợt đã chạy cho 0 dòng chèn, 0 cập nhật (idempotent).

**14. Watermark là gì và dự án dùng thế nào?**
Là mốc "đã nạp đến đâu" (`etl_log.watermark`). Đơn hàng dùng mốc `order_purchase_timestamp` + loại trừ dòng đã có. Riêng `mql` và `closed_deals` **không** dùng watermark ngày vì CRM có thể ghi deal trước ngày liên hệ đầu của lead (deal `b91cf88…`: chốt 06/03, liên hệ 08/03), watermark ngày sẽ bỏ sót.

**15. Dòng mồ côi (orphan) được xử lý ra sao?**
Dòng con thiếu dòng cha bị loại kèm lý do `orphan:…` ở `rejected_rows`, nhưng **được thử lại** ở các đợt sau khi cha đã tới và biến mất khỏi danh sách loại. Thành thật: cơ chế này **mới được chứng minh bằng kịch bản test** (`etl.test_orphan_retry`, 3/3 đạt); trong 11 đợt thật không có dòng mồ côi nào vì nguồn luôn nạp cha trước.

**16. Pipeline xử lý lỗi và ghi nhận thế nào?**
Mỗi job ghi `etl_log.job_run` (thời gian, đọc/chèn/cập nhật/loại, trạng thái) bằng một kết nối riêng tự commit, nên dòng `failed` vẫn còn sau khi dữ liệu bị rollback. Lỗi đầu tiên dừng cả lần chạy: job lỗi và dòng `pipeline.<mode>` ghi `failed` kèm thông báo, tiến trình thoát mã 1. Về transaction, theo code (`etl/procs.py`, `etl/load_dw.py`, `etl/extract.py`, `etl/run_pipeline.py`): **transaction bao theo từng lớp, không bao cả lần chạy**. Bước extract (mọi bảng staging) là một transaction; mỗi lớp ODS (11 thủ tục), nhóm dimension (9 thủ tục) và nhóm fact (7 thủ tục) được gọi qua `call_procedures` trên một kết nối và chỉ `commit` sau thủ tục cuối, nên một thủ tục lỗi thì cả lớp đó rollback; bước làm mới materialized view là một transaction riêng. Các bước phụ (nạp seed, dựng `dim_date`, `ods.truncate_data()` và `dw.reset_dims()` ở chế độ full) tự commit riêng. Hệ quả: lỗi ở lớp fact không làm mất ODS và dimension đã commit, nhưng lớp fact không bị nạp nửa chừng; chạy lại pipeline sẽ nạp lại từ đầu lớp đó. Lưu ý khi đọc `job_run` sau một lần lỗi: các dòng `success` của thủ tục chạy trước thủ tục lỗi trong cùng lớp vẫn còn (vì ghi bằng kết nối riêng) dù dữ liệu của chúng đã bị rollback; dòng `failed` cho biết lớp nào hỏng.

**17. Vì sao biến đổi bằng SQL procedure thay vì pandas?**
Dữ liệu nằm sẵn trong PostgreSQL, xử lý theo tập hợp (window function, upsert) nhanh và ngắn hơn; Python chỉ điều phối và COPY. Nạp full toàn bộ 1,56 triệu dòng nguồn vào kho mất khoảng 1,5 phút.

**18. Dựng lại toàn bộ dự án mất bao lâu và có tái lập không?**
Một lệnh `python scripts/rebuild_all.py --drop` xoá hai database và dựng lại từ CSV: **443 giây (7,4 phút)**; kết quả giống hệt trước khi xoá (16/16 bảng khớp checksum), 130/130 test đạt khi dựng (133 sau khi thêm test địa lý).

## C. Chất lượng dữ liệu (6 câu)
**19. Dữ liệu nguồn có những lỗi gì và xử lý ra sao?**
EDA đo được 45 loại lỗi. Ví dụ: 1.411 đơn (1,4%) có ít nhất một cờ lỗi (1.359 đơn bàn giao trước khi duyệt, 166 bàn giao trước ngày mua, 23 giao trước bàn giao); các khoảng thời gian âm được đặt trống và đếm lại, **không xoá đơn**. Cột phân loại trống thành `unknown`. Toàn bộ nằm ở `etl_log` (`rejected_rows`, `fact_load_issue`).

**20. Xử lý bảng geolocation 1 triệu dòng như thế nào?**
1.000.163 dòng nhưng chỉ 19.015 mã bưu chính (93,5% zip có nhiều toạ độ khác nhau, 26,2% dòng trùng hoàn toàn, tên thành phố lệch dấu). ODS lọc điểm trong khung Brazil (loại 42 điểm ngoài khung, ghi `rejected_rows`), gom theo zip lấy **trung vị** vĩ/kinh độ và **mode** thành phố/bang đã chuẩn hoá (`lower(unaccent(trim()))`). Mọi zip vẫn có dòng trong `dim_geography`, kể cả zip không có toạ độ (vĩ/kinh độ để trống). Có hai con số cần phân biệt: **5 zip** có trong geolocation nhưng mọi điểm đều nằm ngoài khung Brazil, và **167 zip** không có toạ độ nói chung, gồm 5 zip trên cộng 162 zip có ở customers/sellers nhưng không có trong geolocation (157 zip khách + 7 zip seller, 2 zip trùng). Tính cả dòng Unknown `-1` thì có 168 dòng `dim_geography` với toạ độ trống.

**21. Review bị lặp `review_id` xử lý thế nào?**
Có 789 `review_id` xuất hiện ở nhiều đơn nên không dùng làm khoá chính; khoá là cặp (`review_id`, `order_id`) (99.224 dòng), và ODS khử trùng giữ bản có `review_answer_timestamp` mới nhất nếu có trùng cặp.

**22. Bạn kiểm tra chất lượng kho bằng cách nào?**
136 phép kiểm thử chạy sau mỗi lần pipeline và lưu ở `etl_log.dq_check`: đối soát số dòng nguồn → ODS → kho (chênh = dòng bị loại), tổng tiền (Σ price kho = 13.591.643,70 = file CSV), khoá ngoại hợp lệ, grain không trùng, SCD2 không chồng thời gian, mart khớp fact. Thêm 6 phép đối chiếu với EDA (chỉ báo cáo) như 380 seller có đơn và GMV 13,49 triệu.

**23. GMV khác tổng giá hàng thế nào?**
GMV = Σ `price` của đơn **không** thuộc nhóm Failed (canceled, unavailable) = 13.494.400,74; tổng giá hàng mọi đơn = 13.591.643,70; chênh 97.242,96 là hàng của 1.234 đơn Failed. Dùng GMV làm KPI vì đơn hủy không tạo doanh thu.

**24. Vì sao 463 deal đã chốt lại không có đơn?**
Trong 842 deal, chỉ 380 seller (45,1%) có đơn trong hệ thống bán hàng (mọi trạng thái đơn); nếu chỉ tính đơn không thuộc nhóm Failed (huỷ / không có sẵn) thì còn 379 seller (45,0%) có đơn bán được, là số `Sellers with first sale` trên dashboard. Số deal chốt chưa bán là 842 − 379 = 463; tài liệu cũ ghi 462 vì tính theo 380 seller (có tính đơn Failed). Đây là một **kết quả phân tích**, không phải lỗi: các seller này vẫn có dòng trong `dim_seller` (địa chỉ Unknown, `is_from_funnel = true`) và dashboard DB4 hiển thị như một kết quả.

## D. OLAP và mô hình phân tích (5 câu)
**25. Vì sao chọn ROLAP mà không dùng MOLAP?**
Dùng PostgreSQL (không có SSAS); dữ liệu vài trăm nghìn dòng fact nên SQL trả lời dưới 1 giây; kho luôn "tươi" sau mỗi lần nạp tăng dần mà không phải xử lý lại khối đa chiều; Power BI (Import + DAX) làm lớp ngữ nghĩa. MOLAP đổi lại tính sẵn tổng hợp (nhanh hơn) nhưng cần bước process và tốn dung lượng. *Xem: `handoff/olap-examples.md`.*

**26. Minh hoạ roll-up và drill-down trên dữ liệu thật?**
Roll-up bằng `GROUP BY ROLLUP (year, year_quarter)`: GMV 2017 = 6.108.492,27, 2018 = 7.341.182,41. Drill-down: năm 2017 → quý 4 → tháng 11/2017 → ngày; ngày cao nhất là **24/11/2017 (Black Friday) 152.654 BRL**, gấp 5,2 lần GMV trung bình các ngày khác trong tháng.

**27. Slice và dice khác nhau thế nào? Ví dụ?**
Slice cố định **một** chiều: năm 2017 → vùng Sudeste chiếm 64,3% GMV. Dice giới hạn **nhiều** chiều: Sudeste × Home & Furniture × quý 4/2017 → SP 199.179, RJ 76.525, MG 54.125 BRL.

**28. Pivot làm thế nào khi PostgreSQL không có từ khoá PIVOT?**
Dùng tổng có điều kiện `sum(price) FILTER (WHERE d.year = 2017)` để mỗi năm thành một cột (GMV vùng × năm); có thể dùng `crosstab()` của extension `tablefunc` nhưng dự án không cài.

**29. Pareto 80/20 cho kết quả gì?**
18/74 danh mục (24,3%) tạo 80% GMV, đứng đầu `health_beauty` 9,31%. Với seller, 540/3.053 seller có đơn bán được (17,7%) tạo 80% GMV nhưng 5 seller lớn nhất chỉ chiếm 7,7%: doanh thu **phân tán**, không phụ thuộc vài seller.

## E. Hiệu năng (3 câu)
**30. Vì sao star schema chỉ nhanh hơn OLTP 1,0–1,6 lần mà vẫn đáng dùng?**
Dữ liệu còn nhỏ (112 nghìn dòng hàng) và các truy vấn quét gần hết bảng nên chi phí chủ yếu là gom nhóm, không phải join (GMV theo bang × tháng: 657 ms → 506 ms). Giá trị của star schema là **truy vấn đơn giản, nhất quán** (một định nghĩa KPI), tính sẵn (`lead_days`, `delay_days`) và tạo nền cho snapshot/mart; khi dữ liệu lớn hơn nhiều, khoảng cách mới rõ.

**31. Index khoá ngoại và materialized view cải thiện thế nào?**
Index khoá ngoại không đổi truy vấn quét toàn bộ nhưng làm tra cứu một seller **nhanh gấp 9 lần** (0,8 so với 7,3 ms). Materialized view đọc dưới 1 ms (0,04 ms) so với 150–750 ms khi view thường tính lại, đổi lại phải làm mới (≈ 2 giây mỗi lần pipeline).

**32. Vì sao scorecard seller trong dw không nhanh hơn oltp?**
Cả hai đều phải đếm distinct đơn và join review ở mức dòng hàng (≈ 380 ms). Chỉ khi dùng snapshot `fact_seller_monthly` (view scorecard) mới giảm còn ≈ 187 ms, và materialized view còn 0,28 ms: đây là lý do tồn tại của fact snapshot.

## F. Dashboard và Power BI (5 câu)
**33. Vì sao tỷ lệ đúng hạn cao (93,2%) mà review vẫn tệ ở đơn trễ?**
Trễ chỉ chiếm 6,8% đơn nhưng tác động rất mạnh: điểm review 4,29 (giao sớm) → 3,29 (trễ 1–3 ngày) → 2,10 (4–7 ngày) → 1,70 (trên 7 ngày) (số ở kho tính trên từng review: 1.756 review ở nhóm 4–7 ngày; bản EDA `handoff/correlations.md` tính mỗi đơn một lần, 1.748 đơn, nên ra 2,11; nhóm giao sớm 4,29 và nhóm trễ trên 7 ngày 1,70 giống nhau ở cả hai cách tính); 79,2% review tiêu cực ở nhóm trễ trên 7 ngày. Các đơn trễ chiếm 6,5% số review nhưng tạo ra 27,4% số review tiêu cực (4.000/14.575). Trung bình toàn sàn che mất nhóm nhỏ nhưng "đau".

**34. Ngày hứa giao so với thực tế cho thấy điều gì?**
Olist hứa trung bình 24,4 ngày nhưng giao thực tế 12,6 ngày: giao sớm hơn lời hứa 11,8 ngày; 91,9% đơn giao sớm hơn dự kiến. Ngày dự kiến quá rộng nên "đúng hạn" dễ đạt; vì vậy dashboard DB2 thêm KPI so sánh số ngày hứa với số ngày thực tế.

**35. Vì sao chọn cửa sổ thời gian 2017-01 → 2018-08?**
Dữ liệu 2016 chỉ 329 đơn và 09–10/2018 chỉ 20 đơn nên xu hướng và MoM/YoY bị méo; cửa sổ này chứa 99,6% số đơn. Cột `InWindow` trong `dim_date` làm bộ lọc trang cho DB1–DB4.

**36. Role-playing date trong Power BI làm thế nào?**
Mỗi fact có một quan hệ ngày Active (ví dụ ngày mua) và các quan hệ Inactive; muốn tính theo ngày giao, dùng `CALCULATE([Delivered orders], USERELATIONSHIP(fact_order_fulfillment[delivered_date_key], dim_date[date_key]))`. Tránh ambiguous path và vẫn dùng một bảng ngày.

**37. Làm sao bảo đảm số trên dashboard đúng?**
Mọi measure có **giá trị kỳ vọng tính bằng SQL** trong `powerbi/measures.md` cho 4 phạm vi thời gian (ví dụ GMV toàn bộ 13.494.400,74; Orders 98.199; AOV 137,42). Người dựng đối chiếu từng measure; số lệch thì sửa measure hoặc quan hệ.

## G. Giới hạn và hướng phát triển (3 câu)
**38. Những giới hạn của dự án?**
(1) Nạp tăng dần chỉ mô phỏng bản ghi mới với trạng thái cuối, không có đơn đổi trạng thái giữa chừng; (2) cơ chế thử lại mồ côi mới chứng minh bằng test; (3) toạ độ theo mã bưu chính (không phải địa chỉ), haversine là đường chim bay (sai số ≤ 0,5%); (4) dữ liệu 2016 và cuối 2018 thưa; (5) chỉ 45,1% deal có đơn nên so sánh theo kênh nhỏ (kênh Email chỉ 6 seller có đơn, đánh dấu mẫu nhỏ); (6) benchmark gọn trên một laptop.

**39. Vì sao không dùng PostGIS và khoảng cách địa lý tính thế nào?**
Quyết định thiết kế ngày 05/11 (ghi trong nhật ký của `DW_DESIGN.md`): không dùng PostGIS, khoảng cách seller → khách tính bằng công thức haversine viết thành hàm SQL thuần `dw.haversine_km` trên cột `latitude`/`longitude`, và `dim_geography` không có cột `geometry`. Lý do: bài toán chỉ cần khoảng cách điểm–điểm cho 112 nghìn cặp seller–khách, hàm SQL thuần đủ và không thêm extension nào phải cài. Kết quả: khoảng cách TB 598 km, khoảng cách tăng từ < 100 km lên > 1.000 km thì phí vận chuyển 11,75 → 31,65 BRL và lead time 6,5 → 19,0 ngày (Spearman 0,63 và 0,54). PostGIS sẽ cần khi muốn truy vấn bán kính hoặc vùng đa giác (chỉ mục GiST).

**40. Nếu mở rộng, bạn sẽ làm gì tiếp?**
Thêm trạng thái trung gian của đơn (CDC thật) và lịch chạy tự động; chuyển toạ độ sang PostGIS khi cần truy vấn không gian; phân vùng `fact_order_item` theo năm khi dữ liệu lớn; thêm chiều khuyến mãi/sản phẩm theo thời gian (SCD cho giá); và đo hiệu năng nhiều người dùng đồng thời.

## H. Bổ sung theo barem (P8): 7 câu
*Số liệu từ `handoff/2026-11-14-P8-eda.md`, `handoff/2026-11-14-P8-dimensions.md`, `handoff/2026-11-14-P8-source.md`.*

**41. Ngoại lai được phát hiện thế nào và vì sao không loại?**
Nhóm dùng hai phương pháp: **IQR** (ngoại lai nếu ngoài [Q1 − 1,5·IQR, Q3 + 1,5·IQR]) và **Isolation Forest** (`contamination = 0,05`, `random_state = 42`, mô hình một chiều) trên 5 biến: giá, phí vận chuyển, cân nặng, lead time và số ngày trễ. Cộng 5 biến, IQR đánh dấu 45.568 giá trị, iForest 26.212 và 24.213 giá trị cả hai cùng đánh dấu. **Giữ** vì là ngoại lai hợp lệ: 12.134 dòng có phí cao có cân nặng trung vị 5.700 g (so với 700 g toàn bộ) và 76,9% đơn có lead time ngoại lai đều trễ so với ngày dự kiến. Chỉ 8 dòng hàng có cân nặng bằng 0 g là lỗi dữ liệu, được giữ dòng nhưng không dùng cân nặng. Xem thêm: báo cáo mục 3.1.

**42. Cramér's V và tỉ số tương quan η là gì, công thức ra sao?**
V đo liên hệ giữa **hai biến phân loại**: $V = \sqrt{\varphi^2 / \min(r-1, k-1)}$ với $\varphi^2 = \chi^2/n$; nhóm dùng hiệu chỉnh Bergsma ($\tilde\varphi^2 = \max(0, \varphi^2 - (k-1)(r-1)/(n-1))$, $\tilde r = r - (r-1)^2/(n-1)$, $\tilde k = k - (k-1)^2/(n-1)$, $\tilde V = \sqrt{\tilde\varphi^2/\min(\tilde k-1, \tilde r-1)}$) để không phóng đại khi bảng chéo lớn. η đo liên hệ giữa **biến phân loại và biến số**: $\eta = \sqrt{\sum_g n_g(\bar x_g - \bar x)^2 / \sum_i (x_i - \bar x)^2}$, và η² là tỉ lệ phương sai do nhóm giải thích. Thang đọc: < 0,1 không đáng kể; 0,1–0,3 yếu; 0,3–0,5 vừa; > 0,5 mạnh. Kết quả: V lớn nhất là 0,403 giữa cờ giao trễ và nhóm review; η của điểm review theo cờ trễ là 0,392 (η² = 0,154). Spearman chỉ dùng cho hai biến số hoặc thứ bậc.

**43. STL là gì và độ mạnh xu hướng, mùa vụ tính thế nào? Có kết luận mùa vụ theo năm không?**
STL tách chuỗi thành xu hướng, mùa vụ và phần dư: $y_t = T_t + S_t + R_t$. Độ mạnh $F_T = \max(0, 1 - \mathrm{Var}(R)/\mathrm{Var}(T+R))$ và $F_S = \max(0, 1 - \mathrm{Var}(R)/\mathrm{Var}(S+R))$. Số đơn theo ngày (chu kỳ 7 ngày): $F_T = 0{,}734$, $F_S = 0{,}223$ (thứ Hai nhiều đơn nhất, thứ Bảy ít nhất). **Không kết luận mùa vụ theo năm**: dữ liệu dưới 2 năm (20 tháng đủ dữ liệu 2017-01 → 2018-08), STL chu kỳ 12 cho $F_S = 0{,}800$ nhưng mỗi tháng chỉ xuất hiện một hoặc hai lần nên không tách được khỏi xu hướng tăng; chỉ ghi nhận Black Friday 24/11/2017 (1.176 đơn, gấp 6,6 lần trung bình tháng 11).

**44. Hệ thống chiều khái niệm của nhóm gồm những gì và kiểm tra phân cấp đúng thế nào?**
Mỗi chiều có phân cấp: ngày (năm → quý → tháng → ngày), địa lý (vùng → bang → thành phố → zip), sản phẩm (nhóm ngành → danh mục → sản phẩm), seller, khách (SCD2), kênh (nhóm kênh → origin)… Đã kiểm tra bằng đếm trên kho: **tháng phải đi kèm năm** (12 số tháng nhưng 60 cặp năm-tháng), **thành phố phải đi kèm bang** (5.814 tên thành phố nhưng 6.190 cặp bang-thành phố; 303 tên xuất hiện ở từ 2 bang trở lên, nhiều nhất `bom jesus` và `sao domingos` ở 6 bang), mỗi danh mục thuộc đúng một nhóm ngành và mỗi origin thuộc đúng một nhóm kênh. Mười chiều chia thành chiều dùng chung (`dim_date`, `dim_customer`, `dim_seller`, `dim_geography`, `dim_order_status`), đóng vai (`dim_date`, `dim_sales_rep`), SCD2 (`dim_customer`), rác (`dim_lead_profile`) và danh mục nhỏ. Xem thêm: `DW_DESIGN.md` §5a.

**45. Data taxonomy của dữ liệu nguồn là gì?**
Cây phân loại 11 bảng thành 4 nhóm: **dữ liệu chủ** (customers, sellers, products), **dữ liệu giao dịch** (orders, order_items, order_payments), **dữ liệu tương tác** (order_reviews, mql, closed_deals) và **dữ liệu tham chiếu** (geolocation, product_category_name_translation); mỗi bảng có giá trị thật làm ví dụ và được phân loại thêm theo kiểu dữ liệu, độ nhạy cảm (định danh, vị trí) và tính biến động. Nhờ đó chọn được cách nạp: bảng biến động cao (orders) nạp tăng dần theo watermark, bảng tĩnh (geolocation, bản dịch) nạp lại toàn phần. Xem thêm: hình `figures/2-4_data_taxonomy.png`.

**46. Data flow giữa các hệ thống CNTT hiện trạng và đề xuất khác nhau thế nào?**
Hiện trạng: marketplace, hệ thống đơn hàng, thanh toán, vận chuyển, đánh giá và marketing funnel (SDR, SR) truyền cho nhau **thông tin** (thông tin đơn, trạng thái giao, thông tin thanh toán, điểm đánh giá, lead); hai hệ thống bán hàng và CRM tách rời, chỉ gặp nhau qua `seller_id`. Đề xuất: nguồn → staging → ODS → kho → mart → BI, có `etl_log` giám sát; mỗi lô full hoặc tăng dần. Với khối lượng trung bình 163 đơn/ngày (đỉnh 1.176 ngày Black Friday), lô hằng ngày bằng procedure PostgreSQL là đủ; nếu cần gần thời gian thực thì thêm CDC + Kafka (chương 5).

**47. Vì sao hình kiến trúc vẽ theo lớp mà không vẽ thành luồng?**
Kiến trúc trả lời "hệ thống gồm những thành phần nào, công nghệ nào, bao nhiêu bảng" nên các khối xếp tầng (nguồn, staging, ODS, kho, mart, BI) và mỗi lớp liệt kê thành phần, logo công nghệ (PostgreSQL, Python, Power BI, GitHub), số bảng, số dòng và tần suất. Còn "dữ liệu đi từ đâu đến đâu" thể hiện ở hai hình khác: sơ đồ data flow và sơ đồ các job của pipeline (sinh từ `etl_log.job_run`). Tách hai hình giúp người xem nắm được từng thông tin mà không phải đọc một sơ đồ vừa có cấu trúc vừa có luồng.

## I. Mở rộng thu thập dữ liệu API (P9): 5 câu
*Số liệu từ `handoff/2026-11-18-P9-results.md` và `docs/THU_THAP_API.md`.*

**48. Vì sao chọn các API này?**
Mỗi API trả lời một câu hỏi mà Olist không tự trả lời được: IBGE cho dân số, PIB và phân cấp đô thị chính thức (bang nào mua nhiều theo đầu người); Banco Central cho tỷ giá USD/BRL và lạm phát IPCA (GMV quy USD và GMV thực); BrasilAPI cho ngày lễ chính thức (cờ ngày lễ hiện có thiếu 19 ngày); Open-Meteo (tuỳ chọn) cho mưa. Tất cả công khai, không cần khoá, có giấy phép dùng lại (IBGE và BCB dữ liệu mở, Open-Meteo CC BY 4.0). Mã bảng và mã chuỗi được đối chiếu với metadata của API; chuỗi 433 của BCB trùng biến IPCA của IBGE cả 60 tháng.

**49. Tên thành phố lệch được xử lý thế nào?**
Ghép (bang, thành phố) với đô thị IBGE qua bốn tầng và đếm tỉ lệ sau mỗi tầng: khớp đúng (54,0% GMV), sau `unaccent` và chuẩn hoá ký tự (luỹ kế 99,4% GMV, 96,1% zip), fuzzy bằng `rapidfuzz` (9 cặp), bảng ghép tay (8 cặp). Kết quả cuối: 96,3% số zip (18.458 zip, 5.473 đô thị) và 99,5% GMV. 715 cặp không khớp (0,5% GMV), phần lớn là quận hoặc khu dân cư không phải đô thị, được ghi `etl_log.rejected_rows` kèm lý do.

**50. Fuzzy có ghép sai không?**
Có thể, nên nhóm chỉ nhận khi điểm từ 95 trở lên và ứng viên thứ hai thấp hơn ít nhất 10 điểm, chỉ trong cùng bang. Ngưỡng chọn bằng cách đọc ứng viên: mọi cặp từ 95 là biến thể chính tả đúng; ở 90–94 đã có ghép sai (ví dụ *boa vista de minas* thành *Bela Vista de Minas*, điểm 92), nên bị loại. Vì vậy tầng fuzzy chỉ gán 9 cặp; thêm 8 cặp ở tầng bảng ghép tay đã kiểm từng dòng.

**51. API lỗi thì sao?**
Collector thử lại tối đa 5 lần với thời gian chờ tăng dần (1,5 đến 12 giây) khi lỗi mạng hoặc HTTP 429, 5xx; lỗi 404 không thử lại. Mọi lời gọi (kể cả lỗi) ghi vào `etl_log.api_call`; một nguồn lỗi không chặn nguồn khác và không làm hỏng pipeline chính, các cột mới của kho giữ NULL nên DB1–DB4 vẫn đúng số cũ. Dữ liệu đã thu nằm trong landing zone nên dựng lại kho không cần mạng.

**52. Tần suất cập nhật dữ liệu API là bao nhiêu và chạy lại có nhân đôi dữ liệu không?**
Đề xuất: tỷ giá hằng ngày, IPCA hằng tháng, dân số và PIB hằng năm, ngày lễ hằng năm, danh mục đô thị khi IBGE cập nhật. Không nhân đôi: cùng ngày ghi đè cùng tệp JSON, staging nạp bằng `TRUNCATE + COPY` hoặc upsert theo khoá tự nhiên, chuỗi Banco Central chỉ xin phần sau watermark; có test chạy lại không tăng số dòng.

## J. Data lakehouse (P10): 9 câu
*Số liệu từ `docs/LAKEHOUSE.md`, `handoff/2026-11-19-P10-*.md`; đối soát và kiểm thử ở `lakehouse/tests`.*

**53. Lakehouse khác kho dữ liệu PostgreSQL của chương 3 ở điểm nào, và vì sao làm thêm?**
Kho chương 3 nạp theo lô từ CSV rồi chạy procedure SQL; lakehouse nhận từng thay đổi của hệ thống nguồn (CDC) qua Kafka, giữ nguyên văn ở Bronze, làm sạch ở Silver, dựng đúng mô hình hình sao ở Gold, trên object storage ở dạng bảng Iceberg. Làm thêm để có dòng sự kiện gần thời gian thực (trễ nguồn đến Silver trung bình 22,6 giây) và đọc được lịch sử (time travel), còn số liệu vẫn phải khớp kho: 16/16 bảng Gold khớp.

**54. Iceberg đảm bảo ACID như thế nào?**
Mỗi lần ghi tạo một snapshot mới gồm tệp Parquet mới và tệp metadata mới; bản ghi được công nhận khi catalog (ở đây là REST catalog lưu trên PostgreSQL) đổi con trỏ sang metadata mới trong một thao tác nguyên tử. Người đọc luôn thấy một snapshot nguyên vẹn, không thấy nửa chừng. `silver.orders` có 31 snapshot; đọc lại bản cũ bằng `FOR VERSION AS OF` mất 0,11 đến 0,16 giây, rollback một thao tác sửa nhầm mất 0,09 giây vì chỉ đổi con trỏ.

**55. Debezium giao ít nhất một lần thì sự kiện trùng hoặc sai thứ tự xử lý ra sao?**
Silver ghi bằng `MERGE` theo khoá chính và chỉ thay dòng có sẵn khi `ts_ms` của sự kiện không cũ hơn dòng đó, nên sự kiện giao lại hoặc đến muộn không làm hỏng dữ liệu. Dòng mồ côi (đơn đến trước khách hàng) vào bảng `*_rejected` với mã `orphan`, được thử lại ở mọi lô và rời đi khi cha đến; cuối lần chạy còn 0.

**56. SCD2 ở Silver khác snapshot của kho thế nào?**
`silver.customer_address_scd2` giữ mọi phiên bản địa chỉ của khách (96.338 phiên bản, khớp `dim_customer` của kho); `silver.order_status_history` giữ mọi trạng thái của đơn với `valid_from`/`valid_to`, trả lời "đơn này ở trạng thái nào lúc T". Fact snapshot tích luỹ của kho chỉ giữ trạng thái và mốc thời gian mới nhất của mỗi đơn.

**57. Vì sao không dùng SQLite hoặc DuckDB thay cho Kafka, Spark và Iceberg cho gọn?**
Hai engine đó chạy trong một tiến trình, không có CDC, hàng đợi hay catalog; làm vậy chỉ mô phỏng bảng chứ không chứng minh được luồng sự kiện, MERGE trên bảng Iceberg và time travel. Nhóm chọn đúng các thành phần của kiến trúc lakehouse và thu gọn xuống profile lite (7 container, 4 GB RAM của WSL, đỉnh đo được khoảng 3,6 GB).

**58. Làm sao biết lakehouse không mất hay sai dữ liệu?**
Ba lớp kiểm tra: (1) Bronze bằng tổng offset Kafka (1.720.555 sự kiện) và Silver bằng bảng nguồn ở 10 bảng (số dòng và md5 khoá), 18 phép pytest; (2) 71 phép kiểm thử dbt ở Gold; (3) đối soát Gold với kho chương 3 bằng cùng một câu SQL ở hai bên: số dòng, tổng, md5 khoá và md5 nội dung từng dòng, 16/16 bảng khớp, ngoại lệ duy nhất là cột `city` của 2 zip do quy tắc chọn khi hoà điểm. Đối soát đã bắt được hai lỗi mà log không thấy: Silver thiếu một nửa số đơn (Spark tính lại cache sau khi xoá orphan) và `trim()` của Trino khác PostgreSQL.

**59. Độ trễ bao nhiêu, có đúng "gần thời gian thực" không?**
Đo 6 lần: từ COMMIT ở nguồn đến khi Silver ghi xong trung bình 22,6 giây (10,9 đến 37,8), đến khi đọc được qua Trino trung bình 29,9 giây. Phần lớn là chờ chu kỳ micro-batch 30 giây; Debezium chỉ mất dưới 1 giây. Giảm chu kỳ trigger thì giảm độ trễ nhưng tăng số lô nhỏ. Cần phân biệt nhịp phát của nguồn (468,5 sự kiện/giây khi phát lại) với năng lực xử lý (khoảng 2.100 sự kiện/giây khi nạp bù; 241 sự kiện/giây khi toàn bộ là UPDATE phải MERGE).

**60. Vì sao lineage của `fact_order_item` trong dbt không có `dim_date`, trong khi bảng có khoá ngày?**
Model tính `purchase_date_key` thẳng từ mốc thời gian (giống ETL của kho), không join sang `dim_date`, nên dbt không có `ref('dim_date')` để vẽ cạnh; quan hệ chỉ nằm trong phép kiểm thử `relationships`, mà lineage không vẽ test. Nhóm thêm chú thích `-- depends_on: {{ ref('dim_date') }}` cho 4 fact để lineage đúng với thực tế và dbt dựng `dim_date` trước.

**61. Time travel dùng vào việc gì trong dự án?**
Ba việc: đọc lại bảng ở một thời điểm cũ để kiểm tra (ví dụ `silver.orders` tại snapshot đầu có 307 đơn, snapshot cuối 99.441); hoàn tác một thao tác sửa nhầm (thử trên bản sao: `UPDATE` nhầm 97.103 đơn thành `canceled`, rollback trong 0,09 giây, khác bảng gốc 0 dòng); và dựng lại một số liệu báo cáo đã công bố. Thêm hoặc bớt cột không viết lại Parquet vì Iceberg theo dõi cột bằng ID.
