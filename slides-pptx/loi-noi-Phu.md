# Lời nói phần Phú (slide 169–198)

Lấy từ ghi chú người nói trong `Olist_Nhom19_final_sua_Phu.pptx`. Số slide theo bản 198 slide của file đó; sau khi Phúc ghép, số sẽ đổi. Thời lượng ước tính ở tốc độ khoảng 200 từ (âm tiết) mỗi phút.

**Tổng: 30 slide, khoảng 7 phút 29 giây.**

## Slide 169 – PHẦN 4 – Chủ đề mở rộng
*Số cũ trong bản 203: 175 · khoảng 10 giây*

Em xin trình bày phần thứ tư, chủ đề mở rộng, gồm hai hướng: data lakehouse và thu thập dữ liệu qua API. Kết quả của hướng thứ hai là dashboard DB5.

## Slide 170 – Từ kho dữ liệu đến lakehouse
*Số cũ trong bản 203: 176 · khoảng 22 giây*

Vì sao cần lakehouse? Kho hiện tại còn thiếu hai thứ: dữ liệu chỉ cập nhật theo lô mỗi ngày, và khi sửa nhầm thì khó quay lại bản cũ. Lakehouse giải quyết cả hai: dữ liệu mới tới sau khoảng 23 giây, và đọc lại được phiên bản cũ. Về bản chất, lakehouse kết hợp chỗ lưu rẻ, linh hoạt của data lake với độ tin cậy của kho dữ liệu.

## Slide 171 – Parquet, Iceberg và Medallion
*Số cũ trong bản 203: 177 · khoảng 5 giây*

Lakehouse của nhóm lưu bảng dạng Iceberg trên file Parquet, chia ba tầng Bronze, Silver, Gold.

## Slide 172 – So sánh kho và lakehouse
*Số cũ trong bản 203: 178 · khoảng 11 giây*

So với kho PostgreSQL, lakehouse cập nhật gần thời gian thực nhưng cần nhiều dịch vụ hơn. Với 1,56 triệu dòng thì kho PostgreSQL vẫn là đủ; lakehouse là hướng mở rộng khi dữ liệu lớn hơn.

## Slide 173 – Kiến trúc lakehouse
*Số cũ trong bản 203: 179 · khoảng 28 giây*

Kiến trúc này đọc từ trái sang phải. Nguồn vẫn là PostgreSQL. Debezium bắt từng thay đổi từ nhật ký của database và đưa vào Kafka, giống như một hàng đợi. Spark đưa dữ liệu vào tầng Bronze để giữ nguyên bản thô, rồi làm sạch ở tầng Silver. dbt dựng mô hình sao ở tầng Gold. Cuối cùng Trino để truy vấn và Superset để vẽ dashboard. Cả ba tầng lưu file ở MinIO theo định dạng Iceberg. Nhóm lấy tầng Gold đối soát với kho PostgreSQL và khớp 16 trên 16 bảng.

## Slide 174 – Hạ tầng lakehouse
*Số cũ trong bản 203: 180 · khoảng 4 giây*

Bảy dịch vụ chạy gọn trong 4 GB RAM, vận hành bằng script.

## Slide 175 – CDC bằng Debezium
*Số cũ trong bản 203: 181 · khoảng 6 giây*

Debezium chụp snapshot 11 bảng nguồn, sau đó phát lại dữ liệu năm 2018 như dữ liệu đến sau.

## Slide 176 – Tầng Silver
*Số cũ trong bản 203: 182 · khoảng 5 giây*

Tầng Silver khớp với nguồn ở cả 10 bảng, cùng số dòng và cùng checksum.

## Slide 177 – Tầng Gold bằng dbt
*Số cũ trong bản 203: 183 · khoảng 8 giây*

Tầng Gold được dựng bằng dbt: 20 model gồm 10 dimension, 6 fact và 4 mart, mất khoảng 70 giây, 71 phép kiểm thử đều đạt.

## Slide 178 – Đối soát Gold với kho
*Số cũ trong bản 203: 184 · khoảng 12 giây*

Nhóm chạy cùng một câu SQL trên kho và trên lakehouse: 16 trên 16 bảng khớp, GMV bằng nhau ở cả hai phía. Chỉ có 2 mã bưu chính lệch tên thành phố và đã có giải thích.

## Slide 179 – Bài học Silver thiếu đơn
*Số cũ trong bản 203: 185 · khoảng 12 giây*

Một bài học: Silver từng thiếu hơn 21 nghìn đơn mà log không báo lỗi, chỉ đối soát với nguồn mới phát hiện ra. Nguyên nhân là Spark tính lại dữ liệu đã cache, nhóm sửa bằng localCheckpoint.

## Slide 180 – Time travel và rollback
*Số cũ trong bản 203: 186 · khoảng 5 giây*

Iceberg cho phép đọc lại phiên bản cũ của bảng và rollback chỉ bằng đổi con trỏ metadata.

## Slide 181 – DB1 trên Superset
*Số cũ trong bản 203: 187 · khoảng 6 giây*

Dashboard DB1 dựng lại trên Superset, đọc từ tầng Gold, cho cùng GMV 13,49 triệu BRL với kho PostgreSQL.

## Slide 182 – Tổng kết lakehouse
*Số cũ trong bản 203: 188 · khoảng 13 giây*

Tóm lại phần lakehouse: hơn 1,7 triệu sự kiện đi qua Kafka, dữ liệu từ nguồn tới Silver trễ khoảng 23 giây, và hai đường cho cùng một số liệu. Hạn chế là vận hành bằng script, chưa có công cụ lập lịch.

## Slide 183 – Thu thập dữ liệu qua API
*Số cũ trong bản 203: 189 · khoảng 28 giây*

Phần thứ hai của mở rộng là thu thập dữ liệu công khai qua API. Nhóm gọi bốn nguồn của Brazil: IBGE cho dân số và đô thị, Banco Central cho lạm phát và tỷ giá, BrasilAPI cho ngày lễ, Open-Meteo cho lượng mưa. Phản hồi JSON được lưu nguyên ở landing zone, nên khi dựng lại kho không cần gọi API lần nữa. Sau đó dữ liệu vào staging, được chép rồi làm sạch và ghép với đô thị, như dữ liệu nguồn. Cuối cùng vào kho và lên dashboard DB5.

## Slide 184 – Câu hỏi cần dữ liệu ngoài
*Số cũ trong bản 203: 190 · khoảng 28 giây*

Dữ liệu Olist chỉ có thông tin nội bộ, nên có những câu hỏi phải cần dữ liệu ngoài. Ví dụ, theo đầu người thì Rio de Janeiro mua nhiều nhất, hơn cả São Paulo. Trừ lạm phát thì tăng trưởng là 131% thay vì 138%, còn tính bằng USD là 117%. Ngày lễ rơi vào ngày thường có ít đơn hơn khoảng 28%. Ngày mưa từ 20 milimét, tỷ lệ giao trễ là 9,6% so với 5,5% khi không mưa. Đây là liên hệ thống kê, chưa phải nhân quả.

## Slide 185 – Ghép đô thị bốn tầng
*Số cũ trong bản 203: 191 · khoảng 7 giây*

Để ghép dữ liệu đô thị, nhóm dùng bốn tầng so khớp; hai tầng đầu đã gán được 96% mã bưu chính.

## Slide 186 – Làm giàu kho bằng API
*Số cũ trong bản 203: 192 · khoảng 7 giây*

Dữ liệu API làm giàu kho: thêm 7 cột cho chiều địa lý, 4 cột cho chiều ngày và một fact bang theo năm.

## Slide 187 – GMV theo dân số của bang
*Số cũ trong bản 203: 193 · khoảng 14 giây*

Tính GMV trên 1.000 dân, Rio de Janeiro dẫn đầu với 53,9 BRL. Distrito Federal đứng thứ 9 theo tổng GMV nhưng lên hạng 3 khi tính theo dân số. Ngược lại, Maranhão từ hạng 15 xuống hạng 24: đông dân nhưng còn mua ít.

## Slide 188 – GMV danh nghĩa, thực và USD
*Số cũ trong bản 203: 194 · khoảng 20 giây*

Cùng một mức tăng trưởng nhưng có ba cách tính. So tám tháng đầu năm 2018 với cùng kỳ 2017, GMV danh nghĩa tăng 138%. Trừ lạm phát thì còn 131%. Quy ra USD thì còn 117%, vì đồng real mất giá, trước đây 3,17 BRL đổi được 1 USD, sau đó cần 3,84. Dù tính cách nào thì sàn vẫn tăng hơn gấp đôi.

## Slide 189 – DB5 – Thị trường Brazil
*Số cũ trong bản 203: 195 · khoảng 33 giây*

DB5 trả lời câu hỏi nên mở rộng ở đâu. Một, sàn tăng trưởng thật: trừ lạm phát vẫn tăng 131%. Hai, tính theo dân số thì Rio de Janeiro đứng đầu, trên cả São Paulo. Ba, vùng Nordeste có 57 triệu dân nhưng mỗi 1.000 dân chỉ mua 12,7 BRL, chưa bằng một nửa mức cả nước. Bốn, quy ra USD thì mức tăng thấp hơn vì đồng real mất giá. Như vậy Nordeste là nơi còn nhiều dư địa, nhưng DB3 đã cho thấy phí vận chuyển ở đây cao, nên cần thu hút seller tại chỗ trước. DB5 dùng chung mô hình với bốn dashboard chính.

## Slide 190 – PHẦN 5 – Tổng kết
*Số cũ trong bản 203: 196 · khoảng 4 giây*

Phần cuối cùng là tổng kết.

## Slide 191 – Bài học 1 – Chỉ số
*Số cũ trong bản 203: 197 · khoảng 26 giây*

Bài học đầu tiên là về chỉ số. Nhóm từng có hai cách tính GMV, lệch nhau 0,7%, nên phải chọn một cách và dùng chung một công thức. Điểm đánh giá của đơn đúng hạn từng ra 4,21 vì tính lẫn cả đơn chưa giao, sửa lại là 4,29. Và tỷ lệ đúng hạn 93% trông đẹp, nhưng là vì Olist hứa rất rộng. Lần sau, nhóm sẽ thống nhất định nghĩa chỉ số trước khi vẽ, và luôn hỏi vì sao con số đẹp.

## Slide 192 – Bài học 2 – Dữ liệu và ETL
*Số cũ trong bản 203: 198 · khoảng 22 giây*

Bài học thứ hai là về dữ liệu. Có lần tầng Silver thiếu hơn 21 nghìn đơn mà chương trình không báo lỗi gì, chỉ khi so với nguồn mới phát hiện. Với dữ liệu lỗi, nhóm giữ lại và gắn cờ thay vì xoá. Và toàn bộ kho dựng lại được bằng một lệnh, trong khoảng 400 giây. Lần sau, việc so với nguồn sẽ chạy tự động sau mỗi lần nạp.

## Slide 193 – Bài học 3 – Công cụ
*Số cũ trong bản 203: 199 · khoảng 25 giây*

Bài học thứ ba là về công cụ và làm việc nhóm. Khi ghép bốn dashboard vào một file, công thức cũ vẫn chạy mà không báo gì, làm sai số của hàng cỡ XL. Bộ lọc theo hàng hoá cũng từng không tác động tới 7 measure về giao hàng. Còn khó nhất khi làm nhóm là khớp số giữa các thành viên, nên nhóm chốt một bảng số liệu chung. Lần sau nhóm sẽ chốt bảng này ngay từ đầu.

## Slide 194 – Bài học 4 – Phân tích và thiết kế
*Số cũ trong bản 203: slide mới · khoảng 26 giây*

Bài học thứ tư đến từ nhận xét của thầy. Trước đây nhóm gọi lớp làm sạch là ODS. Đúng ra ODS là hệ thống nguồn đang hoạt động, còn làm sạch thuộc vùng staging. Nhóm cũng từng lẫn chiều khái niệm với bảng dimension. Chiều khái niệm là góc nhìn của người dùng, ví dụ thời gian, địa lý, viết bằng tên nghiệp vụ. Bảng dimension là cách lưu trong kho. Lần sau, nhóm sẽ làm xong phần phân tích rồi mới bắt đầu thiết kế.

## Slide 195 – Kết quả đạt được
*Số cũ trong bản 203: 200 · khoảng 27 giây*

Kết quả đạt được: kho chạy từ đầu đến cuối với 1,56 triệu dòng từ hai hệ thống nguồn. Trong kho có 10 bảng chiều và 6 bảng fact, cùng 17 view ở bốn data mart. Trên đó là năm dashboard, gồm bốn dashboard chính và DB5, dùng chung một mô hình với 99 measure. Về hiệu năng, ở truy vấn GMV theo bang và tháng, materialized view nhanh hơn view thường hơn 13 nghìn lần. Còn mô hình sao tự nó chỉ nhanh hơn khoảng 1 đến 1,6 lần.

## Slide 196 – Kiến thức nền tảng
*Số cũ trong bản 203: 201 · khoảng 9 giây*

Qua bài tập, nhóm nắm được năm mảng kiến thức: thiết kế kho hình sao, ETL có kiểm thử, khám phá dữ liệu, BI và dashboard, và kiến trúc lakehouse.

## Slide 197 – Hạn chế và hướng phát triển
*Số cũ trong bản 203: 202 · khoảng 18 giây*

Cuối cùng là hạn chế. Dữ liệu năm 2016 thưa, không có chi phí marketing, và mỗi đơn chỉ giữ trạng thái mới nhất. Phần AI trong Power BI mới dừng ở Key Influencers. Hướng phát triển là lưu lịch sử trạng thái đơn, chạy kho theo lịch tự động, và thử thêm Copilot cùng phân cụm khách hàng.

## Slide 198 – Cảm ơn thầy và các bạn đã lắng nghe – Hỏi đáp
*Số cũ trong bản 203: 203 · khoảng 8 giây*

Phần trình bày của nhóm em đến đây là hết. Cảm ơn thầy và các bạn đã lắng nghe. Nhóm em xin nhận câu hỏi.
