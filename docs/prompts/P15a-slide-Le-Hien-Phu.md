# P15a – Sửa slide phần Lê, Hiền, Phú theo nhận xét của thầy

Đọc trước: `CLAUDE.md`, `handoff/2026-12-29-chuyen-session.md`, `slides-pptx/BAN-CHOT.md`, file này, và hai file của nhóm trong `slides-pptx/nop/sua-sau-cham/`: `Phuc.md`, `PhuongAnh.md`.

## 1. Bối cảnh và phạm vi
- Nhóm đã thuyết trình và được chấm. Nay sửa slide theo nhận xét rồi tự quay lại phần thuyết trình. **Quay thuyết trình ngày 01/01/2027; phần này phải xong tối 30/12 để Phúc ghép trong ngày 31/12.** Hạn nộp: trước thứ Hai 04/01/2027.
- Phương Anh (slide 1–42) và Phúc (92–136) đã tự sửa. Phú sửa phần còn lại, rồi **Phúc ghép thành một bản**.
- **Được sửa:** 43–91 (Lê), 137–174 (Hiền), 175–203 (Phú). Số slide theo `Olist_Nhom19_final.pptx`, bản 203 slide.
- **Không sửa:** slide 1–42 và 92–136. Thấy lỗi ở đó thì ghi vào file md bàn giao.
- **Chỉ sửa chữ, ghi chú, bảng và hình trên slide.** Không viết hay chạy lại pipeline, ETL, API, lakehouse; không đổi database, SQL, `scripts/export_powerbi.py`, file `.pbix`. Được viết script nhỏ để vẽ lại hình từ số liệu có sẵn (CSV, handoff, truy vấn SELECT).

## 2. Cách làm
1. Chép `slides-pptx/Olist_Nhom19_final.pptx` thành `slides-pptx/Olist_Nhom19_final_sua_Phu.pptx`. **Chỉ sửa trên bản chép**, bằng python-pptx hoặc COM.
2. Không chạy `gen_pptx.py`, `p13*_khung.py`, `p13_noi_dung.py`, `gen_beamer.py`.
3. Giữ mẫu, font Arial, màu và vòng số hiện có. Chữ nội dung từ 16 pt, chữ trong hình từ 11 pt sau khi chèn. Sơ đồ mới vẽ bằng shape hoặc ảnh từ 200 ppi.
4. Sửa chữ trên slide thì sửa luôn **ghi chú người nói** cho khớp.
5. Mỗi đợt: xuất PDF, **mở ảnh từng slide đã sửa để xem**, rồi commit trên nhánh `phase/P15-slide`. Không push khi Phú chưa đồng ý.
6. Không bịa số. Số lấy từ `slides-pptx/so-lieu-chot.xlsx`, handoff hoặc truy vấn SELECT.
7. **Không dừng giữa chừng.** Làm liên tục theo thứ tự ở mục 2a; chỗ cần quyết định thì chọn phương án mặc định trong file này và ghi lại để Phú xem sau.

### 2a. Thứ tự làm
a. Toàn bộ Đợt 1.
b. Bốn slide "Câu chuyện" 145, 150, 156, 161; thêm slide "Xu thế, mùa vụ và dự báo"; slide 138.
c. ERD: slide 62, 64.
d. Bình luận biểu đồ cho 47, 68, 72; vẽ lại 82; sửa font 69, 87–90.
e. Slide 179, 195, 197–199, 200.
f. Cây phân loại dữ liệu: slide 56.
g. File bàn giao (mục 5), lời nói từng người, kiểm tra (mục 7).

Các việc khác trong Đợt 2–4 chỉ làm sau khi xong a–g. Sắp hết lượt thì dừng nhận việc mới và làm g ngay, để luôn có bản gửi được.

**Lời nói:** xuất `loi-noi-Le.md`, `loi-noi-Hien.md`, `loi-noi-Phu.md` vào `slides-pptx/`, gồm số slide, tiêu đề, lời nói, thời lượng. Lời nói phải đọc lên được tự nhiên và khớp số trên slide.

## 3. Quyết định dùng chung cả nhóm

| Việc | Quyết định |
| --- | --- |
| ODS | Theo bản của Phúc và bài giảng: **ODS = hệ thống nguồn đang hoạt động (`oltp`, `crm`)**. Luồng: ODS → Staging (khu 1: chép nguyên trạng; khu 2: làm sạch) → Kho → Data mart → BI. Schema `ods` trong code là khu 2 của staging, tên giữ nguyên |
| Nguồn của Power BI | Lựa chọn 2 của Phúc: **sửa sơ đồ theo code**. Power BI đọc bảng fact, dim của kho và view của data mart, xuất qua 45 file CSV. Không viết "Power BI chỉ đọc từ data mart" |
| Tên dashboard | Trên slide đổi **D5 thành DB5** cho cùng kiểu DB1–DB4. Gọi là "bốn dashboard chính và DB5 mở rộng" |
| "cửa sổ" | Đổi thành "giai đoạn 01/2017–08/2018" |
| Làm tròn | Tiền: 13,45 triệu BRL. AOV 137 BRL. Phần trăm từ 10% làm tròn số nguyên, dưới 10% giữ một chữ số. **Giữ số lẻ** khi làm tròn làm mất ý cần so sánh (điểm review 4,29 → 1,70) và ở bảng đối soát |
| Câu kết luận cuối slide | Giữ kiểu chữ đậm, căn trái |
| Màu dashboard | Theo màu thật của trang: DB1 xanh dương, DB2 vàng nâu, DB3 xanh lá, DB4 đỏ đô, DB5 tím |
| Từ ngữ | Không viết quan hệ nhân quả khi chỉ có tương quan: dùng "đi kèm", "cao gấp", không dùng "làm tăng", "tác động trực tiếp" |

---

## Đợt 1. Lỗi sai và mâu thuẫn (bắt buộc)

| Slide | Đang sai | Sửa thành |
| --- | --- | --- |
| 61 | Hình và câu kết luận ghi nguồn → staging → ODS → kho | Vẽ lại theo luồng ở mục 3. Sửa cả tiêu đề trong hình, ghi chú; nối BI với kho và mart qua CSV |
| 65 | Hai khung trong hình ghi "ODS"; hình tràn lề phải | Đổi thành "Staging – khu làm sạch (schema ods)", cột Nguồn ghi "ODS (nguồn)"; thu hình vào trong lề |
| 69 | "xử lý và ghi nhận tại ODS" | "xử lý tại khu làm sạch của staging, ghi nhận vào etl_log"; sửa ghi chú |
| 189 | "landing zone, staging, ODS"; "rồi ODS và ghép đô thị" | "landing zone, staging (chép rồi làm sạch)"; "rồi làm sạch và ghép đô thị" |
| 201 | "làm sạch ở ODS" | "làm sạch ở vùng staging" |
| 188 | Thẻ "**190 / 270** bảng khớp kho" | "**16/16** bảng khớp kho" (khớp slide 179, 184) |
| 202 | "chưa dùng AI trong Power BI", trong khi slide 151 dùng Key Influencers | "AI mới dừng ở Key Influencers"; hướng phát triển: Copilot, phân cụm khách hàng |
| 154 | Ảnh tooltip hiện điểm trung bình **3,08**; số đúng là 4,09 | Dùng ảnh chụp lại (mục 6). Chưa có thì cắt chỉ còn biểu đồ số đánh giá tiêu cực theo tháng |
| 162 | Seller `7d13fca1…` hiện bang **Acre**; dữ liệu nguồn và bảng trên slide 160 là **SP** | Dùng ảnh chụp lại (mục 6). Chưa có thì cắt bỏ hàng thẻ, chỉ giữ biểu đồ |
| 169 | Nói về bang MA nhưng ảnh là **toàn sàn** (97.905 đơn, chưa chọn bang) | Dùng ảnh trang chi tiết đã chọn MA; tạm dùng ảnh MA ở slide 157 |
| 174 | Ô DB3 "Drill-through vào bang MA" cũng dùng ảnh toàn sàn | Như trên |
| 157 | Ảnh giao diện DB3 cũ (nền xanh dương, tiêu đề dạng câu hỏi), khác DB3 hiện tại | Thay khi có ảnh mới |
| 144, 145 | Chữ ghi GMV 13,45 triệu, 97.905 đơn; thẻ trên ảnh là 848,86 nghìn và 6.421 vì hiển thị **tháng cuối 08/2018** | Vòng ① nói đúng số trên thẻ: "Tháng 08/2018: 849 nghìn BRL, 6.421 đơn, GMV giảm 3,3% so với tháng trước". Tổng cả giai đoạn đưa vào câu kết luận |
| 147 | "chuẩn bị tồn kho", "phân bổ ngân sách và tồn kho"; sàn không giữ kho | "chuẩn bị seller và vận chuyển"; "ưu tiên khuyến mãi và thu hút seller" |
| 84 | Kết luận "tập trung ở Nordeste và Norte", nhưng hình có RJ 12,1%, ES 10,7%, MS 9,7% | "Các bang trễ cao nhất phần lớn thuộc Nordeste; RJ và ES cũng cao hơn mức chung". Bỏ chú giải "Bằng hoặc thấp hơn" vì hình không có cột nào như vậy |
| 83, 151 | Viết quan hệ nhân quả ("tác động trực tiếp", "làm khả năng… tăng ×5,56"), trái với slide 78 | "đi kèm"; "Đơn giao trễ có khả năng bị đánh giá tiêu cực cao gấp 5,56 lần" |
| 88, 89 | Hai slide dùng cùng một khối chữ | 88 chỉ nói về ngày và tuần; 89 chỉ nói về tháng và giới hạn 20 tháng |
| 152 | Trộn số toàn bộ dữ liệu với số giai đoạn, trong khi chân trang chỉ ghi giai đoạn | Tính lại cùng phạm vi bằng SELECT, hoặc ghi rõ cạnh từng số |
| 194 | Tiêu đề và kết luận nói về USD nhưng hình không có USD | Thêm biểu đồ `figures/5-2_gmv_usd_theo_thang.png` vẽ lại cùng kiểu, hoặc bỏ USD |
| 195 | Ghi chú nói DB5 có "ảnh hưởng của ngày lễ"; trang không có biểu đồ này | Bỏ câu đó |
| 140, 172 | 140: 76 + 24 measure = 100 nhưng thẻ ghi 99. 172: cộng các nhóm được 100 | Đếm lại trong `powerbi/_file_tong_pbip`, ghi rõ tổng và số measure có công thức |
| 142 | Ví dụ định dạng "98,2K" lẫn với "13,5 triệu" | Thống nhất nghìn, triệu |
| 163 | Dùng 380 seller, chỗ khác dùng 379 | Ghi rõ "380 seller có đơn ở mọi trạng thái" |

Quét thêm toàn bộ phạm vi (chữ và ghi chú): `ODS`, `cửa sổ`, `D5`, `D8`, `137,37`, `137,42`, `13.449.529,68`, `13.494.400,74`, `1.003.862`, `tụt`, `chương 3`. Sửa hết hoặc nêu lý do giữ.

**Kết thúc Đợt 1:** commit, ghi bảng "slide – trước – sau" vào file bàn giao rồi làm tiếp.

## Đợt 2. Nhận xét của thầy, phần Lê (43–91)

1. **Bớt lộn xộn.** Chuyển slide 50–55 (từng cột của bảng nguồn) sang phụ lục. Phúc vừa thêm 7 slide mapping mức cột OLTP → OLAP nên phần này bị trùng. Trước khi chuyển, đối chiếu mô tả trong `Phuc.md`. Ghép slide 44 và 45 nếu vẫn đọc được.
2. **Cây phân loại dữ liệu (56–60), "có ví dụ dữ liệu, đẹp hơn".** Slide 56: thêm giá trị thật vào lá (ví dụ: Trạng thái đơn → `delivered`; Hình thức thanh toán → `credit_card`; Kênh → `paid_search`), chữ to hơn. Slide 57–60: bảng mẫu giữ 4–5 cột quan trọng nhất, chữ to hơn.
3. **ERD OLTP (62, 64), "màu và gạch chân chưa nổi vì nhiều thông tin".**
   - 62: ERD tổng thể **chỉ có tên bảng và quan hệ**, tô bốn màu theo nhóm dữ liệu.
   - 64: ERD rút gọn chỉ có **các trường đi sang kho**, gạch chân và tô nền nổi; đánh dấu nhóm trường tạo ra dimension (xanh) và fact (cam). Bỏ kiểu dữ liệu, ghi chú tiếng Anh. Trường không dùng ghi "+ n trường khác".
4. **Khám phá dữ liệu (68–90), "bình luận biểu đồ, đa dạng hơn, đẹp hơn".**
   - Mỗi slide biểu đồ có 2–3 ý ngắn: thấy gì (có số), vì sao đáng chú ý, dẫn tới quyết định thiết kế nào. Hiện 68 và 72 không có bình luận; 47 cũng vậy.
   - Nội dung bình luận nằm trên slide, không chỉ trong ghi chú.
   - 82: vẽ lại, nhãn trục đang dính nhau (`1000200030004000`, `100–500500–1000`) và ảnh bị kéo giãn.
   - 73, 79, 80, 81, 86, 87, 88: chữ trong hình hoặc cột chữ quá nhỏ; phóng to.
   - 69, 87, 88, 89: tiêu đề bị lẫn font Times; đưa về Arial. 90: gạch đầu dòng đang căn giữa.
   - Loại biểu đồ đã có: histogram, Pareto, boxplot, hexbin, heatmap, cột, đường, STL. Chỉ thêm loại mới nếu trả lời được một câu hỏi thật.

## Đợt 3. Nhận xét của thầy, phần Hiền (137–174)

1. **Story telling (145, 150, 156, 161).** Viết lại bốn slide "Câu chuyện" thành một mạch: ① tình huống → ② điều bất thường → ③ đào sâu → ④ nguyên nhân hoặc yếu tố đi kèm, rồi chuyển sang hành động ở slide "Phát hiện và khuyến nghị" liền sau. Mỗi vòng số đặt đúng visual chứa con số đó. Ghi chú người nói kể liền mạch, không đọc danh sách.

   | DB | Mạch gợi ý (kiểm lại số trước khi dùng) |
   | --- | --- |
   | DB1 | Doanh thu tăng đến đỉnh 11/2017 → đúng tháng đó giao đúng hạn giảm còn 88% → tăng trưởng gây quá tải? → sang DB2 |
   | DB2 | Đúng hạn 93% nghe ổn → nhưng hứa 24,3 ngày, giao 12,5 ngày → đơn trễ có điểm 1,70 thay vì 4,29 → trễ tập trung ở đâu? → sang DB3 |
   | DB3 | Phí và thời gian cao ở Norte, Nordeste → nổi bật là MA → drill-through → seller ở xa → cần seller gần hơn → sang DB4 |
   | DB4 | 8.000 MQL → 842 deal → 379 seller có đơn → hơn nửa deal chưa bán → hỗ trợ seller sau chốt |

2. **Phân tích theo thời gian (thầy ghi chưa có).** Thêm **một slide** "Xu thế, mùa vụ và dự báo" sau phần DB1: xu thế GMV theo tháng, mùa vụ trong tuần và Black Friday, dự báo ba tháng có vùng tin cậy. Ghi phương pháp dự báo của Power BI và hạn chế 20 tháng nên chưa kết luận mùa vụ theo năm.
3. **Tổng quan bộ dashboard (138).** Thêm DB5; mỗi dashboard có icon, người dùng và câu hỏi trả lời bằng lời dễ hiểu; đổi sang màu thật.
4. 167: khoanh vùng Norte, Nordeste và MA trên ảnh để thấy "bất thường" là gì.
5. 143, 148, 153, 159, 164 (DAX): giữ, mức lướt; thêm một câu "measure này giúp trả lời câu hỏi nào".
6. 173: cách khoảng trắng trước chữ "dashboard", ghi rõ năm dashboard trong cùng một link.

## Đợt 4. Phần Phú (175–203)

1. **Kiến trúc lakehouse (179):** vẽ lại có **logo** (PostgreSQL, Debezium, Kafka, Spark, Iceberg, MinIO, dbt, Trino, Superset); mỗi khối một dòng nói dễ hiểu; đổi "Kho chương 3" thành "Kho PostgreSQL"; bỏ mũi tên đỏ cắt chéo.
2. **Vì sao cần lakehouse (176):** thêm ý mở đầu: kho hiện tại còn thiếu gì (cập nhật theo lô, khó quay lại phiên bản cũ), lakehouse giải quyết gì.
3. **Câu hỏi cần dữ liệu ngoài (190):** thêm cột "Kết quả" cho từng câu, lấy từ `handoff/2026-11-18-P9-results.md`. Ví dụ ngày lễ rơi vào ngày thường: đơn trung bình thấp hơn 27,9% (01/2017–08/2018, bỏ Black Friday).
4. **Quy trình thu thập API (189):** thay bảng khái niệm bằng sơ đồ API → landing zone → staging → kho → DB5, có logo hoặc icon nguồn. Tham khảo `figures/5-2_kien_truc_api.png`, sửa nhãn ODS.
5. **DB5 (195):** thêm vòng số và 3–4 phát hiện như slide DB1–DB4.
6. **Bài học (197–199), thầy cho 3 điểm:** mỗi bài theo khuôn vấn đề → con số → cách xử lý → lần sau làm khác gì. Viết bớt thuật ngữ. Thêm một bài từ nhận xét của thầy: tách phân tích (chiều khái niệm) với thiết kế (bảng dimension), và dùng đúng nghĩa ODS.
7. **Kết quả (200):** tách "4 · 99" thành số dễ hiểu; thẻ 13.709× ghi rõ "ở truy vấn GMV theo bang và tháng".
8. Không thêm hướng mở rộng mới. Thầy yêu cầu tập trung 1–2 hướng.

## 5. File bàn giao cho Phúc

Viết `slides-pptx/Thay-doi-phan-Le-Hien-Phu.md`, cùng kiểu với file của Phúc và Phương Anh, tiếng Việt, giọng trung lập:
1. **Tóm tắt:** sửa bao nhiêu slide, thêm, bớt, chuyển phụ lục; số slide trước và sau.
2. **Bảng đổi số slide:** số trong bản 203 → số trong bản 207 của Phúc → vị trí mới. Slide 137 trở đi trong bản 203 cộng 4 để ra bản 207.
3. **Đã sửa gì:** slide | trước | sau | nhận xét nào của thầy.
4. **Đã xử lý mục nào trong `Phuc.md` và `PhuongAnh.md`:** từng mục, trạng thái.
5. **Quyết định dùng chung:** bảng ở mục 3.
6. **Việc cho Phúc:**
   - sửa 92, 93, 95, 98, 101 và hai slide data mart theo lựa chọn 2;
   - slide 133 bản 203 (OLAP roll-up): tổng phải là 97.905 đơn và 13.449.529,68 BRL; đang lẫn một đơn 145 BRL ngày 03/09/2018, đã kiểm trên dữ liệu nguồn;
   - số "46 bảng, 33 quan hệ, 76 measure" trong hình kiến trúc khác slide 140;
   - thêm DB5 và icon từng dashboard vào hình kiến trúc;
   - hệ thống chiều khái niệm chỉ dùng tên nghiệp vụ, tách khỏi bảng `dim_*`; mỗi dim thuộc đúng một nhóm;
   - data model: nhìn tổng quan phải phân biệt được ngay fact và dim.
7. **Việc cho Phương Anh:**
   - slide 3 còn "Đối chiếu yêu cầu" dù phần 5 không có mục này, và còn "D5";
   - slide 4 đang bị **ẩn** trong PowerPoint, nên PDF chỉ có 202 trang và số trang lệch 1; bỏ ẩn hoặc xoá;
   - cây phân tích DB2: chọn cách B, ghi rõ nhánh nào đã có trên dashboard, nhánh nào mới tính trong kho;
   - sơ đồ hệ thống mới (slide 15) phải dùng đúng luồng ODS;
   - câu kết luận chữ đậm, căn trái.
8. **Khi ghép:** Keep Source Formatting; đánh lại số trang; kiểm mục lục; kiểm ghi chú người nói.

Nộp cho Phúc: `Olist_Nhom19_final_sua_Phu.pptx`, `Thay-doi-phan-Le-Hien-Phu.md`, thư mục hình mới. Nếu đã chuyển slide sang phụ lục thì nộp cả `Olist_Nhom19_final_phuluc_sua_Phu.pptx`.

## 6. Ảnh Phú cần chụp lại từ Power BI
Claude Code không tự làm phần này. Ảnh mới đặt trong `slides-pptx/DB takes/moi/`.

| Ảnh | Yêu cầu |
| --- | --- |
| `DB3_chi_tiet_MA.png` | Drill-through vào bang MA trên giao diện hiện tại; thẻ phải hiện 118,6 nghìn BRL, 732 đơn |
| `DB3_tooltip_MA.png` | Tooltip khi rê vào MA trên giao diện hiện tại |
| `DB2_tooltip.png` | Điểm trung bình phải là 4,09, không phải 3,08 |
| `DB4_chi_tiet_seller.png` | Thẻ Bang phải là São Paulo, không phải Acre |

## 7. Kiểm tra trước khi giao
- Mở bằng PowerPoint: không báo lỗi sửa chữa file, không vỡ font.
- Xuất PDF và xem từng slide đã sửa: không tràn lề, không chồng chữ, không hình méo.
- So với bản gốc: slide 1–42 và 92–136 không thay đổi.
- Mọi số trên slide khớp ảnh dashboard cạnh nó hoặc có ghi phạm vi.
- Cập nhật bảng nhận xét của thầy: đã xử lý ở slide nào, chỗ nào chưa xong. Không ghi "xong" khi chưa xem hình.
