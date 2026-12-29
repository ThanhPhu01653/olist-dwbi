# Thay đổi phần Lê, Hiền, Phú và việc cần làm khi ghép

- Ngày: 29/12/2026. Bản gốc để so: `Olist_Nhom19_final.pptx` (203 slide).
- File nộp: `Olist_Nhom19_final_sua_Phu.pptx`, `Olist_Nhom19_final_phuluc_sua_Phu.pptx`, `loi-noi-Le.md`, `loi-noi-Hien.md`, `loi-noi-Phu.md`, hình mới ở `figures/p15/` và `slides-pptx/DB takes/moi/`, ảnh ghép ở `slides-pptx/anh-ghep-P15a/`.
- Cách ghi số: **số cũ** = bản 203 slide; **bản 207** = bản Phúc đang sửa; **số mới** = file `_sua_Phu` (198 slide).

## 1. Tóm tắt

| Việc | Số lượng |
| --- | --- |
| Slide có nội dung thay đổi | 78 (Lê 30, Hiền 31, Phú 17) |
| Slide chỉ sửa ghi chú | 6 (số cũ 85, 149, 155, 160, 171, 203) |
| Slide thêm mới | 2: "DB1 – Xu thế, mùa vụ và dự báo" (số mới 142), "Bài học 4 – Phân tích và thiết kế" (số mới 194) |
| Slide bỏ | 1: số cũ 45, đã gộp vào 44 |
| Slide chuyển sang phụ lục | 6: số cũ 50–55 (từng cột của bảng nguồn), vì trùng 7 slide mapping mức cột của Phúc |
| Slide chính | 203 → **198**. Ghép với bản 207 của Phúc và 41 slide mới của Phương Anh: **201** |
| Phụ lục | 65 → **71** |

Phần mới của Phương Anh có **41 slide**, thay cho slide 1–42 cũ (trong đó slide 4 cũ bị ẩn). Tổng sau khi ghép: 198 − 42 + 41 + 4 (Phúc thêm 4 slide) = **201**.

Slide số cũ 1–42 và 92–136 giữ nguyên như bản gốc (đã so từng slide: hình, chữ, ghi chú, bố cục). Vì vậy **số trang in trên các slide đó vẫn là "… / 203"**; cần đánh lại khi ghép. Số giây trong ghi chú của phần Lê, Hiền, Phú được tính lại theo độ dài lời nói.

## 2. Bảng đổi số slide

| Số cũ (203) | Bản 207 của Phúc | Số mới (198) | Vị trí sau khi ghép (201, dự kiến) |
| --- | --- | --- | --- |
| 1–42 | 1–42 | 1–42 (không sửa) | 1–41 (bản mới của Phương Anh) |
| 43–44 | 43–44 | 43–44 | 42–43 |
| 45 | 45 | bỏ, gộp vào 44 | – |
| 46–49 | 46–49 | 45–48 | 44–47 |
| 50–55 | 50–55 | phụ lục 66–71 | phụ lục 66–71 |
| 56–91 | 56–91 | 49–84 | 48–83 |
| 92–108 | 92–108 | 85–101 (không sửa) | 84–100 |
| 109–136 | 109–140 (Phúc đã đổi) | 102–129 (không sửa) | 101–132 (bản của Phúc) |
| 137–148 | 141–152 | 130–141 | 133–144 |
| mới | – | 142 | 145 |
| 149–199 | 153–203 | 143–193 | 146–196 |
| mới | – | 194 | 197 |
| 200–203 | 204–207 | 195–198 | 198–201 |

Từ số cũ 137 trở đi: vị trí sau khi ghép = số mới + 3. Số mới 43–84: vị trí sau khi ghép = số mới − 1.

## 3. Đã sửa gì

### Phần Lê

| Cũ → mới | Trước | Sau | Nhận xét liên quan |
| --- | --- | --- | --- |
| 44, 45 → 44 | Quy mô bảng nguồn chia hai slide | Một bảng 11 dòng, có dòng tổng | Bớt lộn xộn |
| 47 → 46 | Chỉ có biểu đồ | Vẽ lại, thêm ba ý: thấy gì, vì sao đáng chú ý, quyết định | Bình luận biểu đồ |
| 50–55 → phụ lục 66–71 | Sáu slide từng cột | Chuyển nguyên nội dung sang phụ lục | Bớt lộn xộn |
| 56 → 49 | Cây phân loại dạng ảnh, chữ nhỏ | Vẽ lại bằng shape, bốn màu, lá có giá trị thật | Cây phân loại có ví dụ, đẹp hơn |
| 57–60 → 50–53 | Bảng mẫu nhiều cột, chữ nhỏ | Mỗi bảng 3–5 cột chính, thêm vai trò trong kho | Như trên |
| 61 → 54 | nguồn → staging → ODS → kho | ODS (oltp, crm) → Staging hai khu → Kho → Data mart → Power BI; Power BI nối với cả kho và mart | Kiến trúc chưa hợp lý |
| 62 → 55 | ERD đầy đủ cột | Chỉ tên bảng và quan hệ, bốn màu theo nhóm | ERD nhiều thông tin, màu chưa nổi |
| 64 → 57 | Ảnh ERD đầy đủ, gạch chân mờ | Chỉ các trường đi sang kho; xanh = tạo dimension, cam = tạo fact | Như trên |
| 65 → 58 | Khung ghi "ODS", hình tràn lề | "ODS (nguồn)", "Staging – khu làm sạch (schema ods)"; vẽ lại thành ma trận; thêm chú thích nguồn của `dim_date` và `fact_seller_monthly` | Thống nhất ODS |
| 68 → 61 | Bản đồ nhiệt, không bình luận | Biểu đồ cột tỷ lệ thiếu, ba ý bình luận | Bình luận biểu đồ |
| 69 → 62 | "xử lý và ghi nhận tại ODS"; tiêu đề font Times | "xử lý tại khu làm sạch của staging, ghi nhận vào etl_log"; Arial | Thống nhất ODS |
| 70–74 → 63–67 | Ít hoặc không bình luận; "cửa sổ" | Vẽ lại 71, 72, 73; thêm bình luận; "giai đoạn"; số làm tròn | Bình luận biểu đồ; con số có nghĩa |
| 79–81 → 72–74 | Chữ trong hình nhỏ, đoạn văn dài | Vẽ lại, rút còn ba ý | Bình luận, đẹp hơn |
| 82 → 75 | Nhãn trục dính, ảnh bị kéo giãn | Vẽ lại hai biểu đồ cột theo nhóm khoảng cách | Như trên |
| 83 → 76 | "tác động trực tiếp" | "đi kèm"; vẽ lại, thêm % tiêu cực | Không viết nhân quả |
| 84 → 77 | "tập trung ở Nordeste và Norte" | "phần lớn thuộc Nordeste; RJ và ES cũng cao hơn mức chung"; có đường toàn quốc 6,8% | Kết luận khớp hình |
| 86, 87 → 79, 80 | Chữ nhỏ, đoạn văn dài | Vẽ lại, ba ý | Bình luận biểu đồ |
| 88, 89 → 81, 82 | Hai slide dùng cùng một khối chữ | 81 nói về ngày và tuần; 82 nói về tháng và giới hạn 20 tháng | Bình luận biểu đồ |
| 90, 91 → 83, 84 | Chữ căn giữa; câu khó hiểu | Vẽ lại Black Friday; sửa câu về dự báo | Đẹp hơn |

### Phần Hiền

| Cũ → mới | Trước | Sau | Nhận xét liên quan |
| --- | --- | --- | --- |
| 137 → 130 | "Bốn dashboard" | "Bốn dashboard chính và DB5 mở rộng" | Tên dashboard |
| 138 → 131 | Bốn ô, thiếu DB5, màu khác thật | Năm dòng: icon, người dùng, câu hỏi, một con số; màu thật của từng trang | Tổng quan dashboard |
| 139–142 → 132–135 | Thiếu ghi chú phạm vi; 100 và 99 measure không giải thích | Ghi rõ "chưa tính DB5"; 100 measure, 99 có công thức; định dạng số thống nhất | Con số có nghĩa |
| 143, 148, 153, 159, 164 → 136, 141, 147, 153, 158 | Chỉ mô tả DAX | Thêm dòng "Giúp trả lời: …" cho từng measure | DAX dễ hiểu |
| 144 → 137 | GMV ghi số lẻ; không khớp thẻ trên ảnh | Kết luận ghi "Cả giai đoạn"; 13,45 triệu; 137 BRL | Con số có nghĩa |
| 145 → 138 | Danh sách bốn số | Tháng 08/2018 → đỉnh 11/2017 → do số đơn → đúng hạn còn 88% → DB2 | Story telling |
| 146 → 139 | "18/74 danh mục" | Thêm tỷ lệ 24% | Con số có nghĩa |
| 147 → 140 | "tồn kho" | "seller và vận chuyển"; "khuyến mãi và thu hút seller" | Khớp nghiệp vụ của sàn |
| mới → 142 | Chưa có | Xu thế, mùa vụ trong tuần, Black Friday, dự báo ba tháng có vùng tin cậy 95%, hạn chế 20 tháng | Phân tích theo thời gian |
| 150 → 144 | Danh sách số | Đúng hạn 93% → hứa rất rộng → đơn trễ 1,70 điểm → Nordeste 13% → DB3 | Story telling |
| 151 → 145 | "làm khả năng… tăng ×5,56" | "có khả năng bị đánh giá tiêu cực cao gấp 5,56 lần" | Không viết nhân quả |
| 152 → 146 | Trộn toàn bộ dữ liệu và giai đoạn | Tính lại cùng giai đoạn: 6,5% số review, 28% review tiêu cực (3.998 / 14.479); seller bàn giao 2,8 ngày | Con số cùng phạm vi |
| 154 → 148 | Ảnh tooltip có điểm 3,08 | Cắt còn biểu đồ review tiêu cực theo tháng, thêm ba ý | Số sai |
| 156 → 150 | Danh sách số | Norte, Nordeste phí cao → MA → mở ma trận → seller cách 2.106 km → DB4 | Story telling |
| 157 → 151 | Ảnh giao diện cũ | Ảnh mới trang chi tiết và tooltip của MA (118,6 nghìn BRL, 732 đơn) | Ảnh khớp số |
| 158 → 152 | Nhiều số lẻ | Làm tròn, ghi phạm vi | Con số có nghĩa |
| 161 → 155 | Danh sách số | 8.000 lead → 842 deal → 379 seller có đơn → 463 deal chưa bán | Story telling |
| 162 → 156 | Thẻ bang hiện Acre (đúng là SP) | Ảnh mới chụp sau khi sửa `.pbix`: đủ hàng thẻ, bang SP | Số sai |
| 163 → 157 | "380 seller" không giải thích | "380 seller (có đơn ở mọi trạng thái)" | Con số có nghĩa |
| 165 → 159 | Từ "thủ phạm" | "đến nơi phí cao nhất"; chữ 16 pt | Từ ngữ |
| 167 → 161 | Chỉ có ảnh | Khoanh bốn chỗ bất thường: MA, Norte, Nordeste | Phân tích sâu |
| 169, 174 → 163, 168 | Ảnh toàn sàn | Ảnh trang chi tiết đã chọn MA | Ảnh khớp nội dung |
| 172, 173 → 166, 167 | Tổng measure không khớp; "bốn dashboard" | Tổng 100, 99 có công thức; "cả năm dashboard trong cùng một link" | Thống nhất |

### Phần Phú

| Cũ → mới | Trước | Sau | Nhận xét liên quan |
| --- | --- | --- | --- |
| 175 → 169 | "dashboard D5" | "dashboard DB5" | Tên dashboard |
| 176 → 170 | Vào thẳng bảng so sánh | Thêm hai thẻ: kho hiện tại còn thiếu gì, lakehouse giải quyết gì | Dễ hiểu |
| 179 → 173 | Ảnh nhiều chữ, mũi tên đỏ chéo | Vẽ lại bằng shape, có logo chín công cụ, mỗi khối một dòng dễ hiểu, "Kho PostgreSQL" | Kiến trúc, logo |
| 187, 192 → 181, 186 | 13.494.400,74 BRL | 13,49 triệu BRL | Con số có nghĩa |
| 188 → 182 | Thẻ "190 / 270" | "16/16" | Số sai |
| 189 → 183 | Bảng khái niệm; "staging, ODS" | Sơ đồ API → landing zone → staging → kho → DB5 | Thống nhất ODS |
| 190 → 184 | Chưa có kết quả | Thêm cột "Kết quả" cho sáu câu hỏi | Mở rộng có kết quả |
| 193, 194 → 187, 188 | Hình 194 không có USD | Vẽ lại: BRL, USD và mức tăng theo ba cách tính | Hình khớp kết luận |
| 195 → 189 | Chỉ có ảnh; ghi chú nhắc ngày lễ | Bốn vòng số và bốn phát hiện; bỏ câu ngày lễ | DB5 |
| 197–199 → 191–193 | Ba thẻ chữ, nhiều thuật ngữ | Bảng: vấn đề, con số, cách xử lý, lần sau | Bài học |
| mới → 194 | Chưa có | Đúng nghĩa ODS; tách chiều khái niệm với bảng dimension | Bài học; dimension |
| 200 → 195 | "4 · 99"; 13.709× không rõ phạm vi | 5 dashboard, 99 measure; "ở truy vấn GMV theo bang và tháng" | Con số có nghĩa |
| 201 → 196 | "làm sạch ở ODS" | "làm sạch ở vùng staging" | Thống nhất ODS |
| 202 → 197 | "chưa dùng AI trong Power BI" | "mới dừng ở Key Influencers"; hướng: Copilot, phân cụm khách hàng | Mâu thuẫn với slide Key Influencers |

## 4. Mục trong `Phuc.md` và `PhuongAnh.md`

| Nguồn | Mục | Trạng thái |
| --- | --- | --- |
| Phuc.md | 61: slide và ghi chú | Đã sửa (số mới 54) |
| Phuc.md | 65: tiêu đề khung | Đã sửa (58) |
| Phuc.md | 69 | Đã sửa (62) |
| Phuc.md | 189, 201 | Đã sửa (183, 196) |
| Phuc.md | Mục 3: nguồn của Power BI | Chọn lựa chọn 2: sửa sơ đồ theo code |
| Phuc.md | 199 "45 CSV" | Giữ, vì vẫn xuất CSV (193) |
| Phuc.md | 140: kiểm số bảng | Đã đếm lại trong file tổng: 47 bảng, 35 quan hệ, 100 measure (99 có công thức) |
| PhuongAnh.md | 4.1 mục 1–3 (DB1) | Đã sửa (137, 138, 140) |
| PhuongAnh.md | 4.1 mục 4 (OLAP roll-up) | Chuyển Phúc: slide thuộc phần Phúc |
| PhuongAnh.md | 4.2 mục 5 "cửa sổ" | Đã sửa trong phần Lê, Hiền, Phú |
| PhuongAnh.md | 4.2 mục 6 AOV và màu | Đã sửa (131), dùng màu thật của từng trang |
| PhuongAnh.md | 4.2 mục 7 bộ lọc ngành seller | Đã xác minh bằng truy vấn: ngành chỉ có ở 842 deal đã chốt, 7.158 lead còn lại không có. Lọc theo ngành thì tỷ lệ chốt luôn ra 100%. Đã thêm lưu ý vào ghi chú slide 154; chưa sửa trong Power BI |
| PhuongAnh.md | 4.3: 380 và 379 | Đã ghi rõ phạm vi (157) |

## 5. Quyết định dùng chung

| Việc | Quyết định |
| --- | --- |
| ODS | Hệ thống nguồn đang hoạt động (`oltp`, `crm`). Luồng: ODS → Staging (khu 1 chép nguyên trạng; khu 2 làm sạch, schema `ods`) → Kho → Data mart → BI |
| Nguồn của Power BI | Đọc fact, dim của kho và view của data mart qua 45 file CSV. Không viết "chỉ đọc từ data mart" |
| Tên dashboard | DB1–DB4 và DB5; "bốn dashboard chính và DB5 mở rộng" |
| Phạm vi thời gian | "giai đoạn 01/2017–08/2018", không dùng "cửa sổ" |
| Làm tròn | 13,45 triệu BRL; AOV 137 BRL; % từ 10% làm tròn số nguyên, dưới 10% giữ một số lẻ; giữ số lẻ khi cần so sánh và ở bảng đối soát |
| Câu kết luận | Chữ đậm, căn trái |
| Màu | DB1 xanh dương, DB2 vàng nâu, DB3 xanh lá, DB4 đỏ đô, DB5 tím |
| Từ ngữ | "đi kèm", "cao gấp"; không viết nhân quả khi chỉ có tương quan |

## 6. Việc cho Phúc

Số slide dưới đây là số cũ (bản 203), trừ khi ghi khác.

- [ ] Sửa 92, 93, 95, 98, 101 và hai slide data mart theo lựa chọn 2: ghi fact, dim "dùng chung từ kho", chỉ view nằm trong mart, Power BI đọc cả hai.
- [ ] Slide 133 (OLAP roll-up): tổng phải là 97.905 đơn và 13.449.529,68 BRL. Bản hiện tại lẫn một đơn 145 BRL ngày 03/09/2018 (đã kiểm trên dữ liệu nguồn); quý 3/2018 và năm 2018 cũng giảm 1 đơn, 145 BRL.
- [ ] Hình kiến trúc ghi "46 bảng, 33 quan hệ, 76 measure"; file tổng hiện có 47 bảng, 35 quan hệ, 99 measure có công thức.
- [ ] Thêm DB5 và icon từng dashboard vào hình kiến trúc.
- [ ] Hệ thống chiều khái niệm chỉ dùng tên nghiệp vụ, tách khỏi bảng `dim_*`; mỗi dim thuộc đúng một nhóm.
- [ ] Data model tổng quan: nhìn là phân biệt được fact và dim.
- [ ] Phụ lục, slide 5, 14, 32: còn cách viết nhân quả hoặc dùng ODS theo nghĩa cũ (ví dụ slide 14 "ETL qua tầng ODS").

## 7. Việc cho Phương Anh

- [ ] Slide 3 còn "Đối chiếu yêu cầu" (phần 5 không có mục này) và còn "D5".
- [ ] Slide 4 của bản cũ bị **ẩn** trong PowerPoint; bản mới 41 slide đã thay toàn bộ 1–42. Kiểm lại để không còn slide ẩn khi ghép.
- [ ] Cây phân tích DB2: chọn cách B, ghi rõ nhánh nào đã có trên dashboard, nhánh nào mới tính trong kho.
- [ ] Sơ đồ hệ thống mới (slide 15) theo luồng ODS ở mục 5.
- [ ] Câu kết luận chữ đậm, căn trái.

## 8. Khi ghép

1. Đặt 41 slide mới của Phương Anh ở đầu, rồi lấy từ `_sua_Phu`: số mới 43–84 và 130–198. Không lấy 1–42 và 85–129, vì đó là bản cũ.
2. Dán bằng **Keep Source Formatting**.
3. Đánh lại số trang toàn bộ (dự kiến "N / 201"); ô số trang là chữ thường, không tự nhảy.
4. Kiểm mục lục và mọi chỗ nhắc số slide. Slide số mới 58 ghi "Mapping từng cột ở phần ETL", trỏ tới 7 slide mapping của Phúc.
5. Kiểm ghi chú người nói còn đủ sau khi dán.
6. Dùng phụ lục 71 slide thay cho bản 65.

## 9. Nhận xét của thầy: xử lý ở đâu

Chỉ gồm các nhận xét thuộc phần Lê, Hiền, Phú, hoặc chạm cả nhóm. Mọi slide ghi "Đã xử lý" đều đã được xem ảnh xuất từ PowerPoint.

| Nhận xét | Slide (số mới) | Trạng thái |
| --- | --- | --- |
| Nội dung lộn xộn | 44; phụ lục 66–71 | Đã xử lý trong phần Lê |
| Cây phân loại dữ liệu có ví dụ, đẹp hơn | 49–53 | Đã xử lý |
| ERD: màu và gạch chân chưa nổi | 55, 57 | Đã xử lý |
| Khám phá dữ liệu: bình luận, đa dạng, đẹp hơn | 46, 61–67, 72–77, 79–84 | Đã xử lý. Slide 63 và 67 giữ hình cũ, chỉ thêm bình luận |
| Con số có nghĩa | 131–158, 181–189, 195 | Đã xử lý trên chữ. Số trong ảnh dashboard và Superset vẫn giữ số lẻ vì là ảnh chụp |
| Story telling | 138, 144, 150, 155 | Đã xử lý |
| Phân tích theo thời gian | 142 | Đã xử lý |
| Kiến trúc chưa hợp lý, ODS | 54, 58, 62, 183, 196 | Xong trong phần Lê, Phú. **Còn chờ** phần Phúc và slide 15 của Phương Anh |
| Kiến trúc lakehouse có logo | 173 | Đã xử lý: đủ logo chín công cụ |
| Bài học | 191–194 | Đã xử lý |
| Tách chiều khái niệm với bảng dimension | 194 | Có bài học; **còn chờ** Phúc sửa sơ đồ chiều |
| Tập trung 1–2 hướng mở rộng | 169, 197 | Giữ hai hướng lakehouse và API, không thêm hướng mới |

## 10. Chỗ chưa xong và ngoại lệ

- **Nguồn logo** ở slide 173 (tải 29/12/2026, file ở `figures/p15/logo_*.png`): Debezium, Trino, Superset, Iceberg lấy từ repo GitHub của chính dự án; Kafka, Spark, dbt từ `gilbarbara/logos`; MinIO từ `homarr-labs/dashboard-icons`; PostgreSQL cắt từ hình công nghệ của nhóm.
- Slide 183 (thu thập API) ghi tên bốn nguồn bằng chữ, chưa có logo nguồn.
- **File Power BI** (`powerbi/DB_nhom_19_publish_final.pbix`, sửa 29/12/2026; bản dự phòng `DB_nhom_19_publish_final_backup_2912.pbix`; cả hai không nằm trong git):
  - Đã sửa: trang "DB4 Chi tiết seller", thẻ Bang dùng `dim_seller[state_code]` thay cho `DimState[state_name]`. Seller 7d13fca1… hiện SP, seller 612170e3… hiện RS, khớp file nguồn.
  - Đã sửa: trang "Tooltip_Muc_tre", bỏ thẻ điểm trung bình 3,08; hai thẻ còn lại dàn đều.
  - **Còn lỗi: slicer "Ngành seller" ở DB4.** Ngành chỉ có ở 842 deal đã chốt, nên lọc theo ngành thì tỷ lệ chốt luôn ra 100%. Không bấm slicer này khi demo.
  - **Giữ nguyên (Phú quyết định 29/12/2026): tooltip mức trễ ở DB2 không lọc theo cột đang rê.** Đã thử cột "Trễ 1-3 ngày" và "Trễ 4-7 ngày" trên hai biểu đồ: đều hiện 96K review, 12K tiêu cực và cùng một biểu đồ, tức là số của toàn giai đoạn. Khi demo, nói đây là số toàn giai đoạn.
  - **Phú cần publish lại**: link publish vẫn là bản cũ cho đến khi publish.
- Thanh tiêu đề trên ảnh dashboard vẫn ghi D1–D5; slide 134 và 189 có ghi chú.
- Slide 189: ảnh DB5 đang lọc năm 2017, đã ghi ở dòng nguồn.
- Cỡ chữ dưới 16 pt: bảng mẫu dữ liệu 50–53 (13,5 pt), nhãn sơ đồ 49, 54, 55, 57, 58 (12–15 pt), đoạn code DAX, dòng nguồn (11 pt); bảng ở 48, 69 giữ cỡ 14 pt như cũ.
