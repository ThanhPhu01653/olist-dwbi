# Lời nói phần Hiền (slide 130–168)

Lấy từ ghi chú người nói trong `Olist_Nhom19_final_sua_Phu.pptx`. Số slide theo bản 198 slide của file đó; sau khi Phúc ghép, số sẽ đổi. Thời lượng ước tính ở tốc độ khoảng 200 từ (âm tiết) mỗi phút.

**Tổng: 39 slide, khoảng 13 phút 8 giây.**

## Slide 130 – PHẦN 3 – Xây dựng hệ thống
*Số cũ trong bản 203: 137 · khoảng 7 giây*

Phần thứ ba là xây dựng hệ thống: bốn dashboard chính và DB5 mở rộng, DAX cảnh báo, phân tích đi sâu và publish.

## Slide 131 – Tổng quan bộ dashboard
*Số cũ trong bản 203: 138 · khoảng 29 giây*

Nhóm có bốn dashboard chính và một dashboard mở rộng. DB1 cho ban điều hành, trả lời doanh thu tăng hay giảm. DB2 cho vận hành và chăm sóc khách, xem giao hàng và đánh giá. DB3 xem phí vận chuyển theo địa lý. DB4 cho đội sales, theo dõi hành trình thu hút seller. DB5 dùng dữ liệu thu thập thêm qua API, để biết còn bang nào có thể mở rộng. Tất cả dùng chung một mô hình và cùng định nghĩa chỉ số. Màu của mỗi thẻ cũng là màu của dashboard đó.

## Slide 132 – Thống kê bộ dashboard
*Số cũ trong bản 203: 139 · khoảng 8 giây*

Bốn dashboard chính có tổng cộng 11 trang, 82 visual dữ liệu và 17 slicer, kể cả trang drill-through và trang tooltip. Con số này chưa tính DB5.

## Slide 133 – Mô hình Power BI
*Số cũ trong bản 203: 140 · khoảng 12 giây*

Tất cả dashboard dùng chung một mô hình sao trong Power BI: 47 bảng, 35 quan hệ và 99 measure có công thức. Nhờ vậy cùng một chỉ số luôn cho cùng một kết quả ở mọi trang.

## Slide 134 – Nguyên tắc thiết kế
*Số cũ trong bản 203: 141 · khoảng 12 giây*

Mọi dashboard theo cùng một khuôn: thanh tiêu đề có nút chuyển từ DB1 đến DB5, cột slicer bên trái, hàng thẻ chỉ số, rồi hai hàng biểu đồ. Người dùng quen một trang là dùng được các trang còn lại.

## Slide 135 – Màu và định dạng số
*Số cũ trong bản 203: 142 · khoảng 9 giây*

Về màu, đỏ chỉ dùng để cảnh báo khi vượt ngưỡng. Số được rút gọn cho dễ đọc, và cả bộ dashboard cùng lọc theo giai đoạn 01/2017 đến 08/2018.

## Slide 136 – Quan hệ ngày trong mô hình
*Số cũ trong bản 203: 143 · khoảng 12 giây*

Mỗi fact chỉ có một quan hệ ngày hoạt động, thường là ngày mua. Các ngày khác như ngày giao, ngày chốt được bật bằng USERELATIONSHIP, để trả lời câu hỏi như: tháng này giao được bao nhiêu đơn.

## Slide 137 – DB1 – Tổng quan doanh thu
*Số cũ trong bản 203: 144 · khoảng 25 giây*

Đây là DB1, tổng quan doanh thu. Hàng thẻ phía trên là số của tháng gần nhất, tháng 8 năm 2018: 849 nghìn BRL từ 6.421 đơn. Tính cả giai đoạn thì GMV là 13,45 triệu BRL từ 97.905 đơn. Doanh thu đạt đỉnh khoảng 1 triệu BRL vào tháng 11 năm 2017, tháng có Black Friday. Cũng tháng đó, tỷ lệ giao đúng hạn xuống 88%, thấp hơn mục tiêu 95%. Phần dự báo ba tháng tới em sẽ nói ở slide sau.

## Slide 138 – DB1 – Câu chuyện
*Số cũ trong bản 203: 145 · khoảng 28 giây*

Câu chuyện bắt đầu từ tháng gần nhất: tháng 8 năm 2018 đạt 849 nghìn BRL, giảm nhẹ 3,3% so với tháng trước. Nhìn lại cả giai đoạn, đỉnh doanh thu là tháng 11 năm 2017 với 1 triệu BRL, tăng 52%. Mức tăng này đến từ số đơn, từ khoảng 4.500 lên 7.400 đơn, còn giá trị trung bình mỗi đơn lại giảm nhẹ. Nhưng cũng trong tháng đó, tỷ lệ giao đúng hạn chỉ còn 88%. Vậy khi giao chậm thì khách phản ứng thế nào? DB2 trả lời câu hỏi này.

## Slide 139 – DB1 – Trang Sản phẩm
*Số cũ trong bản 203: 146 · khoảng 19 giây*

Trang Sản phẩm của DB1 cho thấy doanh số tập trung: 18 trên 74 danh mục, tức khoảng một phần tư, tạo 80% GMV. Biểu đồ Pareto giúp quản lý danh mục biết nên ưu tiên ngành nào. Trang này cũng so sánh tỷ lệ phí vận chuyển giữa các ngành, để thấy ngành giá thấp mà phí chiếm tỷ lệ cao.

## Slide 140 – DB1 – Phát hiện và khuyến nghị
*Số cũ trong bản 203: 147 · khoảng 21 giây*

Từ DB1, nhóm rút ra bốn điều: doanh thu đạt đỉnh vào Black Friday, tập trung ở Sudeste, tháng cao điểm đi kèm giao chậm, và khoảng một phần tư danh mục tạo 80% doanh số. Vì Olist không giữ kho, khuyến nghị là chuẩn bị seller và đơn vị vận chuyển trước mùa cao điểm, và ưu tiên khuyến mãi, thu hút seller ở 18 danh mục chính.

## Slide 141 – DB1 – DAX chính
*Số cũ trong bản 203: 148 · khoảng 11 giây*

Ba measure chính của DB1. GMV cho biết sàn bán được bao nhiêu. GMV MoM cho biết tháng này tăng hay giảm. Còn measure màu cho biết ngay tỷ lệ đúng hạn có đạt mục tiêu không.

## Slide 142 – DB1 – Xu thế, mùa vụ và dự báo
*Số cũ trong bản 203: slide mới · khoảng 43 giây*

Slide này nói về xu thế, mùa vụ và dự báo. Về xu thế, GMV tăng mạnh trong năm 2017, rồi dao động trong khoảng 0,84 đến 1 triệu BRL mỗi tháng trong năm 2018. Về mùa vụ, dữ liệu chỉ có một nhịp rõ là theo tuần: Thứ Hai cao nhất, Thứ Bảy thấp nhất. Tháng 11 là đỉnh do Black Friday, nhưng chỉ có một lần quan sát nên chưa gọi là mùa vụ được. Về dự báo, nhóm dùng chức năng Forecast của Power BI, phương pháp san bằng mũ, cho ba tháng tiếp theo: khoảng 0,84 đến 0,85 triệu BRL mỗi tháng. Vùng tin cậy 95% khá rộng, từ khoảng 0,6 đến gần 1,1 triệu, vì chỉ có 20 tháng dữ liệu. Vì vậy dự báo dùng để chuẩn bị nguồn lực, chưa đủ để đặt chỉ tiêu.

## Slide 143 – DB2 – Giao hàng và trải nghiệm
*Số cũ trong bản 203: 149 · khoảng 19 giây*

DB2 trả lời câu hỏi giao hàng ảnh hưởng tới khách thế nào. Olist hứa giao trung bình 24,3 ngày nhưng thực tế chỉ 12,5 ngày, nên tỷ lệ đúng hạn 93% khá dễ đạt và không nói hết trải nghiệm. Khi đơn trễ, điểm đánh giá thấp hơn hẳn: từ 4,29 khi giao sớm xuống còn 1,70 khi trễ trên bảy ngày.

## Slide 144 – DB2 – Câu chuyện
*Số cũ trong bản 203: 150 · khoảng 29 giây*

DB1 cho thấy tháng cao điểm giao chậm, nên ta sang DB2. Tỷ lệ đúng hạn 93% nghe có vẻ ổn. Nhưng con số này đẹp vì Olist hứa rất rộng: hứa 24 ngày trong khi giao chỉ 12 ngày rưỡi. Dù vậy, tháng 11 năm 2017 chỉ còn 88% và tháng 3 năm 2018 còn 81%. Khi đơn trễ, khách đánh giá thấp hẳn: từ 4,29 điểm xuống 1,70 điểm nếu trễ trên bảy ngày. Và nơi trễ nhiều nhất là Nordeste, 13%, gấp đôi Sudeste. Vì sao lại là Nordeste? DB3 sẽ trả lời.

## Slide 145 – DB2 – Key Influencers
*Số cũ trong bản 203: 151 · khoảng 22 giây*

Visual Key Influencers xếp giao trễ đứng đầu các yếu tố đi kèm đánh giá tiêu cực: đơn giao trễ có khả năng bị đánh giá tiêu cực cao gấp 5,56 lần đơn không trễ. Đây là liên hệ thống kê, không chứng minh nhân quả. Các yếu tố xếp sau chủ yếu là đặc điểm dữ liệu, ví dụ đơn không giao được, nên nhóm không nêu như phát hiện.

## Slide 146 – DB2 – Phát hiện và khuyến nghị
*Số cũ trong bản 203: 152 · khoảng 19 giây*

Từ DB2, nhóm thấy lời hứa giao quá rộng. Đơn trễ chỉ chiếm 6,5% số đánh giá nhưng chiếm tới 28% đánh giá tiêu cực. Chặng vận chuyển là chặng dài nhất, hơn 9 ngày. Khuyến nghị là đặt ngày hứa sát thực tế hơn, ưu tiên xử lý đơn có nguy cơ trễ, và tập trung vào tháng cao điểm và vùng Nordeste.

## Slide 147 – DB2 – DAX chính
*Số cũ trong bản 203: 153 · khoảng 11 giây*

Measure thứ nhất trả lời Olist hứa rộng hơn thực tế bao nhiêu ngày. Measure thứ hai tách điểm đánh giá theo giao trễ, cho thấy đơn trễ chỉ được 2,27 điểm so với 4,29.

## Slide 148 – DB2 – Tooltip
*Số cũ trong bản 203: 154 · khoảng 14 giây*

Khi rê chuột vào biểu đồ theo mức độ trễ, tooltip hiện số đánh giá tiêu cực theo tháng. Ba tháng cao nhất là tháng 3, tháng 2 năm 2018 và tháng 11 năm 2017. Đây cũng là ba tháng giao đúng hạn thấp nhất.

## Slide 149 – DB3 – Địa lý và phí vận chuyển
*Số cũ trong bản 203: 155 · khoảng 23 giây*

DB3 trả lời ba câu hỏi: khách ở đâu, seller ở đâu, và phí vận chuyển nặng ở vùng nào. Trang chính có năm thẻ chỉ số, bản đồ, biểu đồ phí theo bang, biểu đồ phân tán phí và thời gian giao, và ma trận Vùng – Bang – Thành phố có thể mở xuống từng cấp. Màu đỏ, vàng, xanh là cảnh báo theo tỷ lệ phí. Bốn slicer bên trái lọc toàn trang.

## Slide 150 – DB3 – Câu chuyện
*Số cũ trong bản 203: 156 · khoảng 36 giây*

DB2 cho thấy Nordeste trễ nhiều nhất, nên ở DB3 ta xem vì sao. Mười bang có tỷ lệ phí cao nhất đều ở Norte và Nordeste. Nổi bật là Maranhão, viết tắt MA, vừa phí cao, 26% giá hàng, vừa giao chậm, 21 ngày rưỡi. Mở ma trận từ vùng xuống bang, MA cao nhất vùng Nordeste. Roraima còn cao hơn nhưng chỉ có 41 đơn nên không chọn để phân tích. Nguyên nhân đi kèm là seller ở xa: khách Nordeste mua 1,5 triệu BRL nhưng seller trong vùng chỉ bán 0,47 triệu. Seller cách khách ở MA trung bình 2.100 km. Vậy có tuyển được seller mới ở các vùng này không? Ta sang DB4.

## Slide 151 – DB3 – Drill-through
*Số cũ trong bản 203: 157 · khoảng 18 giây*

Nhấp chuột phải vào một bang để drill-through sang trang chi tiết. Ví dụ MA: phí 26,2% giá hàng, giao 21,5 ngày, trễ 17,5%, hơn 2,5 lần mức trung bình. Bảng thành phố cho biết thành phố nào kéo tỷ lệ lên. Rê chuột lên bản đồ sẽ hiện tooltip với số tóm tắt của bang, không cần chuyển trang.

### Nếu bị hỏi (KHÔNG đọc khi quay)

Vì sao slicer cỡ hàng lọc được tỷ lệ trễ? Tỷ lệ trễ ở grain đơn, còn dim_product chỉ nối fact_order_item, nên measure lọc tập đơn qua order_id bằng TREATAS. Một đơn có nhiều cỡ được tính ở mỗi cỡ, nên cộng các cỡ không ra số toàn sàn. Kimball gọi đây là fact ở cấp header (tr. 184–185).

## Slide 152 – DB3 – Phát hiện và khuyến nghị
*Số cũ trong bản 203: 158 · khoảng 16 giây*

Từ đó nhóm đề xuất ba việc. Ưu tiên đàm phán phí ở Norte và Nordeste, bắt đầu từ MA. Thu hút thêm seller gần các bang xa, vì seller Norte chỉ bán khoảng 6 nghìn BRL trong khi khách Norte mua 333 nghìn. Với hàng nhỏ, gom đơn để giảm tỷ lệ phí.

## Slide 153 – DB3 – DAX chính
*Số cũ trong bản 203: 159 · khoảng 12 giây*

GMV theo bang của seller cho biết seller ở đâu so với khách. Tỷ lệ trễ cho biết nơi nào giao chậm. Tỷ lệ phí trên giá hàng, kèm màu cảnh báo, cho biết nơi nào khách chịu phí nặng.

## Slide 154 – DB4 – Thu hút và hiệu quả seller
*Số cũ trong bản 203: 160 · khoảng 26 giây*

DB4 theo dõi hành trình thu hút seller. Từ 8.000 lead, tức người bán tiềm năng, đội sales chốt được 842 deal, khoảng 10,5%. Nhưng chỉ 379 seller bán được đơn, còn 463 deal đã chốt mà chưa bán. Kênh unknown chốt tốt nhất với 16,7%, email chỉ 3%. Khi so sánh kênh phải xem cỡ mẫu, vì có kênh chỉ vài seller. Riêng bộ lọc ngành seller chỉ có ở deal đã chốt, nên khi lọc theo ngành thì không đọc tỷ lệ chốt.

## Slide 155 – DB4 – Câu chuyện
*Số cũ trong bản 203: 161 · khoảng 37 giây*

DB3 cho thấy vùng xa thiếu seller, nên DB4 xem việc thu hút seller đang hiệu quả đến đâu. Từ 8.000 lead, đội sales chốt 842 deal, nhưng chỉ 379 seller bán được đơn. So theo kênh, unknown và paid search chốt tốt nhất, còn email chỉ 3% dù có gần 500 lead. Điểm nghẽn nằm ở sau khi chốt: chỉ 45% deal có đơn, và trung bình mất 52 ngày mới có đơn đầu. Hiện còn 463 deal chưa bán được gì. Ngược lại, có seller bán tốt nhất, 114 nghìn BRL, nhưng tỷ lệ trễ tới 11,5%. Vậy việc cần làm là hỗ trợ seller mới có đơn đầu, và theo dõi chất lượng giao hàng của seller lớn.

## Slide 156 – DB4 – Drill-through
*Số cũ trong bản 203: 162 · khoảng 23 giây*

Từ bảng seller, chuột phải một seller để drill-through sang trang chi tiết. Ví dụ seller lớn nhất trong funnel, ở bang São Paulo, bán 114 nghìn BRL từ 565 đơn, nhưng có 64 đơn trễ, tức 11,5%. Trang chi tiết cho thấy số đơn, số đơn trễ và GMV theo từng tháng: đơn trễ dồn vào tháng 3 và tháng 5. Nhờ vậy đội quản lý seller phát hiện sớm seller có vấn đề.

## Slide 157 – DB4 – Phát hiện và khuyến nghị
*Số cũ trong bản 203: 163 · khoảng 14 giây*

Từ DB4, seller từ funnel chỉ tạo khoảng 5% GMV và còn 463 deal chưa bán. Vì vậy cần hỗ trợ seller sau khi ký để có đơn đầu sớm hơn, đánh giá kênh kèm cỡ mẫu, và theo dõi seller lớn nhưng hay giao trễ.

## Slide 158 – DB4 – DAX chính
*Số cũ trong bản 203: 164 · khoảng 14 giây*

Tỷ lệ chốt cho biết kênh nào hiệu quả. Tỷ lệ trễ của seller cho biết seller nào cần nhắc nhở. Cảnh báo mẫu nhỏ nhắc người xem khi số seller dưới 30; measure này đã có trong mô hình nhưng chưa gắn lên trang.

## Slide 159 – OLAP – Roll-up và drill-down
*Số cũ trong bản 203: 165 · khoảng 21 giây*

Đây là các thao tác OLAP trên DB3. Khi roll-up lên cấp vùng, phí vận chuyển ở Norte chiếm 22,7% và Nordeste 21,7% giá hàng, trong khi Sudeste chỉ 15,2%. Drill-down từ Nordeste xuống bang thì MA cao nhất với 26,2%, xuống tiếp thành phố thì 82 trên 121 thành phố của MA có phí trên 25%. Chỉ ba lần bấm là tìm ra nơi phí cao nhất.

## Slide 160 – OLAP – Slice và dice
*Số cũ trong bản 203: 166 · khoảng 6 giây*

Slice chỉ vùng Nordeste cho GMV 1,53 triệu BRL; dice thêm hàng cỡ nhỏ thì phí lên tới 27% giá hàng.

## Slide 161 – Đi sâu – Phát hiện bất thường
*Số cũ trong bản 203: 167 · khoảng 23 giây*

Các vùng khoanh đỏ là dấu hiệu bất thường. Một, MA nằm trong hai bang có tỷ lệ phí cao nhất, tô đỏ. Hai, trên biểu đồ phân tán, MA tách khỏi nhóm chung: phí cao và giao chậm. Ba, trong ma trận, MA là dòng đỏ duy nhất của Nordeste. Bốn, Nordeste và Norte có khách mua nhưng rất ít seller. Bốn dấu hiệu cùng chỉ về một hướng: vùng xa thiếu seller tại chỗ.

## Slide 162 – Đi sâu – Lọc bằng slicer
*Số cũ trong bản 203: 168 · khoảng 5 giây*

Người dùng có thể lọc theo vùng, ngành và cỡ hàng bằng slicer để đi sâu.

## Slide 163 – Đi sâu – Drill-through
*Số cũ trong bản 203: 169 · khoảng 6 giây*

Drill-through được làm theo ba bước: tạo trang chi tiết bang, đặt các visual, rồi chuột phải để mở.

## Slide 164 – Đi sâu – Nguyên nhân và hành động
*Số cũ trong bản 203: 170 · khoảng 12 giây*

Từ phát hiện ở MA, nguyên nhân đi kèm là seller ở xa, trung bình hơn 2.100 km so với 248 km ở São Paulo. Hành động đề xuất là làm việc với hãng vận chuyển theo tuyến đến MA.

## Slide 165 – DAX cảnh báo
*Số cũ trong bản 203: 171 · khoảng 10 giây*

DAX cảnh báo dùng SWITCH để trả về mã màu theo ngưỡng, rồi gắn vào visual bằng Field value. Ví dụ tỷ lệ phí trên 25% thì tô đỏ, trên 18% thì tô vàng.

## Slide 166 – Thư viện measure
*Số cũ trong bản 203: 172 · khoảng 7 giây*

Thư viện có 100 measure, chia theo từng dashboard để dễ tìm. Trong đó 99 measure có công thức, một measure còn để trống.

## Slide 167 – Publish dashboard lên web
*Số cũ trong bản 203: 173 · khoảng 9 giây*

Cả năm dashboard đã được publish lên web trong cùng một link. Thầy và các bạn có thể quét mã QR này để xem trực tiếp trên trình duyệt.

## Slide 168 – Demo
*Số cũ trong bản 203: 174 · khoảng 120 giây*

Bây giờ em xin demo trực tiếp. Ở DB1, em drill từ vùng xuống bang. Ở DB2, em chọn kết quả tiêu cực trên Key Influencers. Ở DB3, em chuột phải bang MA để drill-through sang trang chi tiết. Ở DB4, em lọc theo kênh rồi drill-through vào một seller. Phần chủ đề mở rộng và tổng kết em xin mời bạn Phú.

### Lưu ý khi demo (KHÔNG đọc)

Không bấm slicer “Ngành seller” ở DB4. Ngành chỉ có ở 842 deal đã chốt, nên lọc theo ngành thì tỷ lệ chốt luôn ra 100%. Ở DB2, nếu tooltip mức trễ hiện lên thì nói rõ 96K review và 12K review tiêu cực là số của toàn giai đoạn, không phải của riêng cột đang rê.
