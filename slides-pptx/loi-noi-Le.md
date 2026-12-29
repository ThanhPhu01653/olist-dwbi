# Lời nói phần Lê (slide 43–84)

Lấy từ ghi chú người nói trong `Olist_Nhom19_final_sua_Phu.pptx`. Số slide theo bản 198 slide của file đó; sau khi Phúc ghép, số sẽ đổi. Thời lượng ước tính ở tốc độ khoảng 200 từ (âm tiết) mỗi phút.

**Tổng: 42 slide, khoảng 10 phút 25 giây.**

## Slide 43 – Quy mô dữ liệu tổng quan
*Số cũ trong bản 203: 43 · khoảng 14 giây*

Em xin trình bày phần dữ liệu nguồn. Nhóm dùng hai bộ dữ liệu công khai của Olist: 9 bảng bán hàng và 2 bảng CRM thu hút seller, tổng khoảng 1,56 triệu dòng và 121 MB. Riêng bảng toạ độ đã chiếm 64% số dòng.

## Slide 44 – Quy mô chi tiết 11 bảng nguồn
*Số cũ trong bản 203: 44 · khoảng 13 giây*

Đây là quy mô từng bảng. Lớn nhất là bảng toạ độ với hơn một triệu dòng; nhóm bảng đơn hàng mỗi bảng khoảng một trăm nghìn dòng. Hai bảng CRM nhỏ hơn nhiều: tám nghìn lead và 842 deal đã chốt.

## Slide 45 – Data flow của hệ thống CNTT
*Số cũ trong bản 203: 46 · khoảng 21 giây*

Hình này là luồng dữ liệu giữa các hệ thống CNTT của Olist. Dữ liệu bán hàng phát sinh ở hệ thống OLTP: đơn, dòng hàng, thanh toán, đánh giá. Dữ liệu thu hút seller nằm ở CRM: lead và deal đã chốt. Hai hệ thống chạy độc lập, chỉ gặp nhau qua mã seller. Nhóm nhận dữ liệu dưới dạng file CSV rồi nạp vào kho theo lô.

## Slide 46 – Tần suất cập nhật dữ liệu
*Số cũ trong bản 203: 47 · khoảng 13 giây*

Trung bình mỗi ngày có 163 đơn, ngày cao nhất là Black Friday 2017 với 1.176 đơn. Khối lượng này nhỏ, nên nhóm chọn nạp theo lô mỗi ngày một lần, chỉ lấy phần dữ liệu mới, chưa cần xử lý tức thời.

## Slide 47 – Công nghệ đề xuất
*Số cũ trong bản 203: 48 · khoảng 10 giây*

Về công nghệ, nhóm dùng Python để khảo sát và làm sạch dữ liệu, PostgreSQL cho staging, kho và data mart, Excel để đối chiếu thống kê, và Power BI để làm dashboard.

## Slide 48 – Tần suất phát sinh theo bảng
*Số cũ trong bản 203: 49 · khoảng 5 giây*

Bảng này ước lượng tần suất phát sinh của từng bảng và cách nạp đề xuất.

## Slide 49 – Cây phân loại dữ liệu
*Số cũ trong bản 203: 56 · khoảng 22 giây*

Nhóm chia 11 bảng nguồn thành bốn nhóm theo vai trò. Dữ liệu chủ là khách, seller, sản phẩm. Dữ liệu giao dịch là đơn, dòng hàng, thanh toán. Dữ liệu tương tác là đánh giá và hành trình thu hút seller. Dữ liệu tham chiếu để tra cứu. Ở ngoài cùng là giá trị thật, ví dụ trạng thái đơn là delivered, hình thức thanh toán là credit_card, kênh là paid_search.

## Slide 50 – Nhánh giao dịch
*Số cũ trong bản 203: 57 · khoảng 7 giây*

Nhóm giao dịch gồm đơn, dòng hàng và thanh toán, tăng liên tục theo thời gian. Đây là nơi tạo ra các bảng fact.

## Slide 51 – Nhánh master
*Số cũ trong bản 203: 58 · khoảng 8 giây*

Nhóm dữ liệu chủ gồm khách, seller và sản phẩm. Các đối tượng này ít thay đổi và trở thành chiều phân tích trong kho.

## Slide 52 – Nhánh tham chiếu
*Số cũ trong bản 203: 59 · khoảng 10 giây*

Nhóm tham chiếu gồm bảng toạ độ và bảng dịch tên danh mục. Có thể thấy một mã bưu chính có nhiều toạ độ, nên khi nạp vào kho nhóm phải gộp lại.

## Slide 53 – Nhánh tương tác
*Số cũ trong bản 203: 60 · khoảng 7 giây*

Nhóm tương tác gồm đánh giá của khách sau khi nhận hàng, và hai bảng CRM ghi lại hành trình thu hút seller.

## Slide 54 – Data flow đề xuất
*Số cũ trong bản 203: 61 · khoảng 32 giây*

Đây là luồng dữ liệu nhóm đề xuất, theo năm lớp. ODS là hai hệ thống nguồn đang hoạt động: bán hàng và marketing. Dữ liệu vào staging qua hai khu: khu một chép nguyên trạng để luôn đối chiếu được với nguồn, khu hai làm sạch và gắn cờ lỗi. Trong mã nguồn, khu hai nằm ở schema tên là ods. Từ đó dữ liệu vào kho hình sao, rồi sang bốn data mart. Power BI đọc cả bảng của kho lẫn view của data mart, thông qua 45 file CSV. Nhật ký ETL ghi lại từng lần chạy và từng dòng bị loại.

## Slide 55 – ERD OLTP tổng thể
*Số cũ trong bản 203: 62 · khoảng 28 giây*

Đây là ERD tổng thể của nguồn, chỉ giữ tên bảng và quan hệ. Bảng đơn hàng nằm ở trung tâm: mỗi đơn có nhiều dòng hàng, nhiều lần thanh toán và có thể có nhiều đánh giá. Màu cho biết nhóm dữ liệu. Nét liền là khoá ngoại, nét đứt là quan hệ logic. Hai điểm cần chú ý: mã khách được sinh riêng cho từng đơn, nên phải dùng customer_unique_id mới nhận ra một khách thật; và hệ thống marketing chỉ nối với bán hàng qua mã seller, không có khoá ngoại.

## Slide 56 – Bảng quan hệ khoá
*Số cũ trong bản 203: 63 · khoảng 5 giây*

Bảng này liệt kê 7 quan hệ khoá ngoại và 4 quan hệ logic giữa các bảng nguồn.

## Slide 57 – ERD OLTP: trường đi sang kho
*Số cũ trong bản 203: 64 · khoảng 25 giây*

Slide này chỉ giữ các trường được đưa sang kho, có gạch chân. Nền xanh là trường tạo ra dimension, ví dụ trạng thái đơn, kênh thu hút, danh mục sản phẩm. Nền cam là trường tạo ra fact, ví dụ giá, phí vận chuyển, điểm đánh giá và các mốc thời gian của đơn. Gần như mọi trường nguồn đều được dùng, chỉ bỏ số thứ tự dòng của bảng toạ độ; mã khách theo từng đơn thì chỉ dùng để nối.

## Slide 58 – Nguồn nào tạo ra dimension và fact
*Số cũ trong bản 203: 65 · khoảng 36 giây*

Bảng này cho thấy mỗi bảng nguồn tạo ra dimension và fact nào, sau khi đi qua khu làm sạch của staging. Mỗi dòng là một bảng nguồn, chấm xanh là dimension, chấm cam là fact. Ví dụ bảng đơn hàng góp vào bốn fact, còn chiều seller lấy từ cả bán hàng lẫn CRM. Hai bảng không nằm trong ma trận vì không lấy thẳng từ nguồn: dim_date được sinh từ lịch, còn fact_seller_monthly được tổng hợp theo tháng từ fact_order_item, cộng thêm số đơn trễ và điểm đánh giá từ hai fact khác. Fact dân số theo bang và năm lấy từ API, trình bày ở phần mở rộng. Chi tiết từng cột ở phần ETL.

## Slide 59 – PHẦN 2 – Phân tích và thiết kế – Khám phá dữ liệu, kiến trúc, ETL, OLTP → OLAP, chiều
*Số cũ trong bản 203: 66 · khoảng 5 giây*

Phần thứ hai là phân tích và thiết kế, bắt đầu với khám phá dữ liệu.

## Slide 60 – Nội dung khám phá dữ liệu
*Số cũ trong bản 203: 67 · khoảng 7 giây*

Phần khám phá dữ liệu gồm năm nội dung: chất lượng, phân bố, thống kê đặc trưng, tương quan và mùa vụ.

## Slide 61 – Giá trị thiếu theo cột
*Số cũ trong bản 203: 68 · khoảng 24 giây*

Biểu đồ xếp các cột theo tỷ lệ để trống. Dữ liệu thiếu không phải lúc nào cũng là lỗi: 88% đánh giá không có tiêu đề vì khách không viết. Bốn cột do seller tự khai báo khi chốt deal thì trống trên 91%, nên không đủ để phân tích. Ngược lại, chỉ 8 đơn đã giao mà thiếu ngày giao lại là lỗi thật. Vì vậy nhóm xử lý theo từng cột, không xoá đồng loạt.

## Slide 62 – Lỗi dữ liệu
*Số cũ trong bản 203: 69 · khoảng 13 giây*

Nhóm kiểm tra 45 loại lỗi, ví dụ toạ độ nằm ngoài Brazil hay tên thành phố viết lệch. Tất cả được xử lý ở khu làm sạch của staging, còn dòng bị loại và lý do được ghi vào nhật ký ETL.

## Slide 63 – Phân bố giá, phí và lead time
*Số cũ trong bản 203: 70 · khoảng 14 giây*

Giá, phí vận chuyển và thanh toán đều lệch phải: phần lớn đơn có giá trị nhỏ, một số ít rất lớn. Giá trung vị chỉ 75 BRL, thấp hơn nhiều so với trung bình. Vì vậy khi mô tả đơn điển hình, nhóm dùng trung vị.

## Slide 64 – Phân bố đơn hàng theo thời gian
*Số cũ trong bản 203: 71 · khoảng 11 giây*

99,6% số đơn nằm trong giai đoạn tháng 1 năm 2017 đến tháng 8 năm 2018. Các tháng nằm ngoài chỉ có vài trăm đơn hoặc ít hơn, nên dashboard chỉ dùng giai đoạn này.

## Slide 65 – Pareto GMV theo danh mục
*Số cũ trong bản 203: 72 · khoảng 19 giây*

Pareto theo danh mục cho thấy doanh số khá tập trung: 18 trên 74 danh mục, khoảng một phần tư, tạo ra 80% GMV. Năm danh mục đầu, tô màu cam, chiếm gần 40%. Tuy vậy danh mục lớn nhất là health_beauty chỉ chiếm 9,3%, nên sàn không lệ thuộc vào một ngành. Đây là lý do DB1 có biểu đồ Pareto theo ngành.

## Slide 66 – Pareto seller
*Số cũ trong bản 203: 73 · khoảng 12 giây*

Với seller, 18% seller tạo 80% GMV, nhưng năm seller lớn nhất cộng lại chỉ chiếm 7,7%. Doanh thu không phụ thuộc vào một seller nào. Vì vậy kho có riêng một fact theo dõi từng seller theo tháng.

## Slide 67 – Pareto bang của khách
*Số cũ trong bản 203: 74 · khoảng 12 giây*

Theo bang của khách, 7 bang tạo hơn 80% GMV, riêng São Paulo chiếm 38%. Vì chênh lệch quy mô lớn như vậy, khi so sánh các bang nhóm dùng tỷ lệ chứ không chỉ dùng tổng tiền.

## Slide 68 – Thống kê đặc trưng (Python)
*Số cũ trong bản 203: 75 · khoảng 6 giây*

Các biến tiền và thời gian lệch phải mạnh, còn điểm review lệch trái với trung vị là 5.

## Slide 69 – Thống kê bằng Excel ToolPak
*Số cũ trong bản 203: 76 · khoảng 5 giây*

Nhóm đối chiếu thống kê bằng Excel ToolPak trên mẫu 5.000 đơn, kết quả khớp với Python.

## Slide 70 – Giá trị ngoại lai
*Số cũ trong bản 203: 77 · khoảng 7 giây*

Ngoại lai chủ yếu là đơn giao chậm hoặc hàng nặng thật, nên nhóm giữ lại, chỉ gắn cờ lỗi vật lý.

## Slide 71 – Chọn phương pháp tương quan
*Số cũ trong bản 203: 78 · khoảng 11 giây*

Vì dữ liệu lệch phải và có nhiều ngoại lai, nhóm dùng Spearman thay cho Pearson với cặp biến số. Với biến phân loại dùng Cramér's V, còn cặp phân loại với số dùng tỷ số η.

## Slide 72 – Giá và phí vận chuyển
*Số cũ trong bản 203: 79 · khoảng 19 giây*

Giá và phí vận chuyển có liên hệ mức vừa, hệ số Spearman 0,43. Đường màu cam là phí trung vị theo mức giá: hàng khoảng 14 BRL trả phí 14 BRL, còn hàng 570 BRL chỉ trả khoảng 28 BRL. Nghĩa là hàng rẻ chịu phí nặng hơn nhiều so với giá. Vì vậy nhóm dùng chỉ số phí trên giá hàng.

## Slide 73 – Liên hệ giữa bảy biến phân loại (Cramér's V)
*Số cũ trong bản 203: 80 · khoảng 15 giây*

Cramér's V đo mức liên hệ giữa hai biến phân loại, từ 0 đến 1. Cặp mạnh nhất là giao trễ với nhóm đánh giá, bằng 0,40. Hầu hết các cặp còn lại gần 0, nghĩa là chúng gần như độc lập và có thể dùng làm chiều phân tích riêng.

## Slide 74 – Biến phân loại và biến số (tỷ số η)
*Số cũ trong bản 203: 81 · khoảng 17 giây*

Tỷ số êta cho biết một biến phân loại gắn với bao nhiêu biến động của một biến số. Giao trễ gắn với khoảng 15% biến động của điểm đánh giá, trong khi nhóm ngành gần như không liên quan. Vì vậy DB2 lấy mức độ trễ làm trục chính, còn DB3 lấy vùng và bang.

## Slide 75 – Khoảng cách, phí và thời gian giao
*Số cũ trong bản 203: 82 · khoảng 20 giây*

Khoảng cách từ seller đến khách càng xa thì phí và thời gian giao càng cao. Từ dưới 100 km lên trên 1.000 km, phí trung bình đi từ khoảng 12 lên 32 BRL, còn thời gian giao từ 6,5 lên 19 ngày. Đây là liên hệ thống kê, chưa phải nhân quả. Từ đó DB3 đặt vị trí khách và vị trí seller cạnh nhau.

## Slide 76 – Mức độ trễ và điểm review
*Số cũ trong bản 203: 83 · khoảng 16 giây*

Điểm đánh giá giảm mạnh theo mức độ trễ: giao sớm được 4,29 điểm, trễ trên bảy ngày chỉ còn 1,70. Tỷ lệ đánh giá tiêu cực đi từ 9% lên 79%. Giao trễ đi kèm với việc khách không hài lòng, nên DB2 lấy mức độ trễ làm trục phân tích chính.

## Slide 77 – Tỷ lệ giao trễ theo bang
*Số cũ trong bản 203: 84 · khoảng 17 giây*

Đây là 14 bang có tỷ lệ giao trễ cao nhất. Phần lớn thuộc vùng Nordeste, cao nhất là Alagoas 21% và Maranhão 17%, trong khi toàn quốc chỉ 6,8%. Nhưng Rio de Janeiro và Espírito Santo ở Sudeste cũng cao hơn mức chung, nên dashboard phải cho xem đến từng bang, không dừng ở vùng.

## Slide 78 – Tương quan funnel và bán hàng
*Số cũ trong bản 203: 85 · khoảng 16 giây*

Từ 8.000 lead, có 842 deal được chốt và 379 seller có đơn, tức khoảng 45% số deal. Hình ghi 380 vì tính cả một seller có dòng hàng nhưng không có đơn hợp lệ. Phần còn lại không phải lỗi dữ liệu, nên DB4 hiển thị cả nhóm đã chốt mà chưa bán.

## Slide 79 – Số đơn và GMV theo tháng
*Số cũ trong bản 203: 86 · khoảng 15 giây*

Số đơn và GMV tăng gần như liên tục trong năm 2017, đạt đỉnh tháng 11 với hơn 7.400 đơn và 1 triệu BRL, cao hơn tháng trước 52%. Sang năm 2018 thì dao động ở mức cao. Vì vậy DB1 đặt hai chỉ số này cạnh nhau theo tháng.

## Slide 80 – Số đơn theo thứ trong tuần và giờ
*Số cũ trong bản 203: 87 · khoảng 16 giây*

Mỗi ô là số đơn theo thứ và giờ. Đơn dồn vào khoảng 10 đến 16 giờ các ngày trong tuần, buổi tối vẫn cao, còn cuối tuần thấp hơn. Từ nửa đêm đến 6 giờ sáng chỉ có chưa đến 5% số đơn, nên đó là lúc phù hợp để chạy ETL.

## Slide 81 – Phân rã số đơn theo ngày (STL)
*Số cũ trong bản 203: 88 · khoảng 18 giây*

Nhóm dùng STL để tách số đơn mỗi ngày thành xu hướng, mùa vụ trong tuần và phần dư. Xu hướng mạnh hơn mùa vụ: 0,73 so với 0,22. Nhịp tuần cao nhất vào Thứ Hai và thấp nhất vào Thứ Bảy. Phần dư lớn nhất rơi đúng ngày Black Friday, nên chiều ngày có riêng một cờ cho ngày này.

## Slide 82 – Phân rã số đơn theo tháng (STL)
*Số cũ trong bản 203: 89 · khoảng 17 giây*

Theo tháng, xu hướng tăng rất rõ, độ mạnh 0,95. Con số mùa vụ theo năm là 0,80, nhưng dữ liệu chỉ có 20 tháng, chưa đủ hai chu kỳ, nên nhóm không kết luận về mùa vụ theo năm. Vì vậy dự báo trên dashboard chỉ làm cho ba tháng và luôn kèm vùng tin cậy.

## Slide 83 – Black Friday 2017
*Số cũ trong bản 203: 90 · khoảng 16 giây*

Ngày Black Friday 24 tháng 11 năm 2017 có 1.176 đơn, gấp 6,6 lần trung bình 23 ngày trước đó. Sau ngày này số đơn không về mức cũ ngay mà vẫn giữ khoảng 292 đơn mỗi ngày. Đây là giai đoạn mà phần dashboard sẽ quay lại, vì giao hàng cũng chậm đi.

## Slide 84 – Kết luận khám phá dữ liệu
*Số cũ trong bản 203: 91 · khoảng 21 giây*

Tóm lại, mỗi phát hiện khi khám phá dữ liệu dẫn tới một quyết định thiết kế. Toạ độ nhiều điểm trên một mã bưu chính thì gom lấy trung vị. Ngày hứa giao rộng hơn thực tế thì thêm KPI so sánh hứa và thực. Ngoại lai hợp lệ thì giữ lại, dữ liệu thiếu có nghĩa thì không xoá. Phần thiết kế kho em xin mời bạn Phúc.
