# Nội dung slide bài học tổng kết

Dành cho P13. Theo cách trình bày của nhóm 5 (trang 207–212; file PDF có mật khẩu nên cấu trúc lấy theo mô tả trong `docs/prompts/P13-slide-pptx.md` mục 2): mỗi slide 3 dòng đánh số, tiêu đề ngắn bên trái, chi tiết có số bên phải. Số từ `bai-hoc-nhap.md` (mỗi số có nguồn ở đó).

| # | Tiêu đề (≤ 65 ký tự) | Bố cục | Cách | Bài trong `bai-hoc-nhap.md` |
| ---: | --- | --- | --- | --- |
| 1 | Bài học 1/3 – Chỉ số: mỗi KPI một định nghĩa, ghi cạnh con số | 3 dòng đánh số | Vừa | A1, A2, A3 |
| 2 | Bài học 2/3 – Dữ liệu và ETL: đối soát, dựng lại được mới tin | 3 dòng đánh số | Vừa | B1, B2, B4 |
| 3 | Bài học 3/3 – Công cụ: ghép dashboard sai ở chỗ khó thấy | 3 dòng đánh số | Vừa | C1, C2 |
| 4 | Kết quả đạt được: kho chạy, bốn dashboard, 99 measure | 4 thẻ số lớn + dải | Nói kỹ | B4 và số kho |
| 5 | Kiến thức nền tảng thu được: năm mảng | 5 dòng | Vừa | - |

## Slide 1 – Bài học 1/3 – Chỉ số: mỗi KPI một định nghĩa, ghi cạnh con số

| Dòng | Nội dung (tiêu đề trái → chi tiết có số phải) |
| --- | --- |
| 1  Hai cách đo GMV | 13,49 so với 13,59 triệu BRL (lệch 97.243 BRL, 0,7%). Chọn GMV loại đơn Failed, một measure duy nhất, đối chiếu SQL. |
| 2  Review đúng hạn sai | 4,21 sửa thành 4,29: đơn chưa giao bị tính vào nhóm đúng hạn. Sửa ở tầng kho (is_delivered), không sửa ở Power BI. |
| 3  Đúng hạn che lời hứa | Hứa 24,4 ngày, giao 12,6 ngày nên đúng hạn 93,2% dễ đạt; điểm review rơi từ 4,29 xuống 1,70. Thêm KPI hứa so với thực tế. |

Nguồn số: A1 (huong-dan/05-nghiep-vu-nhap.md mục 13); A2 (huong-dan/05-nghiep-vu-nhap.md mục 13); A3 (huong-dan/dashboards/DB2.md mục 8 và 9 (số toàn bộ dữ liệu)).

*Ghi chú người nói:* Ba bài học này cùng một ý: con số chỉ có nghĩa khi biết nó đo cái gì. GMV có hai cách đo, lệch gần 0,1 triệu BRL; điểm review từng sai 0,08 vì tính cả đơn chưa giao. Nhóm chọn một định nghĩa, ghi cạnh con số và sửa ở tầng kho.

## Slide 2 – Bài học 2/3 – Dữ liệu và ETL: đối soát, dựng lại được mới tin

| Dòng | Nội dung (tiêu đề trái → chi tiết có số phải) |
| --- | --- |
| 1  Đối soát với nguồn | Silver thiếu 21.206 đơn (24.765 trên 45.971) mà log không báo lỗi. Phép so với bảng nguồn mới lộ ra; sửa bằng localCheckpoint(). |
| 2  Gắn cờ, không xoá | Giữ 1.411 đơn (1,4%) có cờ chất lượng; chỉ loại 42 điểm toạ độ ngoài Brazil, ghi lý do. Tổng giá hàng khớp nguồn 13.591.643,70 BRL. |
| 3  Dựng lại một lệnh | 396 giây, 16/16 bảng khớp, 136/136 kiểm thử đạt. Dựng lại không API lộ ra một phép kiểm thử thiếu điều kiện. |

Nguồn số: B1 (handoff/2026-11-19-P10-lakehouse.md (mục đối soát)); B2 (attach/Nguoi 3/.../GUI-NGUOI-4.md mục 2 bài 1); B4 (handoff/2026-11-19-etl-loi-va-api.md).

*Ghi chú người nói:* Có lỗi không do log báo mà do đối soát: lakehouse thiếu 21 nghìn đơn mà luồng vẫn chạy xong. Vì vậy nhóm gắn cờ thay vì xoá, ghi mọi dòng bị loại, và kiểm tra tái lập bằng cách dựng lại toàn bộ trong 396 giây.

## Slide 3 – Bài học 3/3 – Công cụ: ghép dashboard sai ở chỗ khó thấy

| Dòng | Nội dung (tiêu đề trái → chi tiết có số phải) |
| --- | --- |
| 1  Measure trùng tên | Chép trang DB3 sang file tổng vẫn chạy bản cũ: cỡ XL ra 12,5 ngày và 6,8% thay vì 15,2 ngày và 9,5%. Sửa thẳng measure có sẵn. |
| 2  Dim chỉ nối một fact | dim_product chỉ nối fact_order_item nên slicer không tới 7 measure. Thêm TREATAS qua order_id, lọc cả tử lẫn mẫu. |
| 3  Làm việc nhóm | Chia việc theo tầng (nghiệp vụ, nguồn, kho, dashboard), trao đổi qua Git: 45 CSV, hơn 50 file handoff. Khó nhất là khớp số giữa các thành viên, nên chốt một bảng số liệu chung làm chuẩn. |

Nguồn số: C1 (powerbi/SUA-DB3-FILE-TONG.md mục 1 đến 4); C2 (PBIP file tổng (_Measures.tmdl)).

*Ghi chú người nói:* Khi ghép bốn dashboard vào một file, lỗi không hiện ra ở giao diện: slicer vẫn lọc nhưng một số thẻ không đổi. Nhóm phải kiểm từng measure với từng slicer. Dòng thứ ba để dành cho các bạn bổ sung bài học làm việc nhóm.

## Slide 4 – Kết quả đạt được: kho chạy, bốn dashboard, 99 measure

| Số lớn | Chú thích | Nguồn |
| --- | --- | --- |
| **1,56 triệu** | dòng từ hai hệ thống nguồn (1.559.764: OLTP 1.550.922 và CRM 8.842) | handoff/2026-11-05-P0.md |
| **16** | bảng trong kho: 10 chiều và 6 fact; 17 view ở 4 data mart | report/chapters/06-ket-luan.tex; handoff/2026-11-14-P8-layers.md |
| **4 · 99** | dashboard · measure có công thức (file tổng: 47 bảng, 35 quan hệ) | powerbi/measures.md mục 9; PBIP file tổng |
| **13.709×** | materialized view nhanh hơn view thường (truy vấn GMV theo bang × tháng) | handoff/benchmark.md mục 3 |

Dải dưới: 136 kiểm thử đạt · dựng lại một lệnh 396 giây, 16/16 bảng khớp · lakehouse đối soát 16/16 bảng · GMV 13,49 triệu BRL từ 98.199 đơn. Nguồn: handoff/2026-11-19-etl-loi-va-api.md; handoff/2026-11-19-P10-reconcile.md; slides/sections/05-tong-ket.tex.

*Ghi chú người nói:* Kho chạy từ đầu đến cuối: 16 bảng từ hơn 1,5 triệu dòng nguồn, bốn dashboard dùng chung một mô hình với 99 measure. Chỉ số hiệu năng đáng nhớ là materialized view nhanh hơn view thường hơn mười nghìn lần, trong khi mô hình sao tự nó chỉ nhanh hơn 1,0 đến 1,6 lần. Mọi số đều có nguồn trong handoff.

## Slide 5 – Kiến thức nền tảng thu được: năm mảng

| Mảng | Nội dung |
| --- | --- |
| Thiết kế kho hình sao | grain, ba loại fact, SCD loại 1 và 2, bus matrix, bảng chiều dùng chung |
| ETL có kiểm thử | làm sạch ở ODS, ghi dòng bị loại, đối soát số dòng và tổng tiền, nạp tăng dần, tái lập |
| Khám phá dữ liệu và thống kê | profiling, ngoại lai (IQR, iForest), Spearman, χ², Cramér's V, MCA, mùa vụ |
| BI và dashboard | mô hình ngữ nghĩa, DAX, drill-down, drill-through, tooltip, dự báo, Key Influencers, định dạng có điều kiện |
| Mở rộng | lakehouse (Debezium, Kafka, Spark, Iceberg, dbt, Trino) và dữ liệu API công khai (IBGE, Banco Central, BrasilAPI, Open-Meteo) |

Nguồn: slides/sections/05-tong-ket.tex (frame Kiến thức thu được); handoff P8, P10, P12c, P9.

*Ghi chú người nói:* Năm mảng này khớp năm phần của bài: nghiệp vụ và dữ liệu, thiết kế kho, ETL, BI, mở rộng. Mỗi mảng có một sản phẩm chạy được trong repo, không chỉ là lý thuyết.

## Ghi chú cho P13
- Dòng 3 của slide 3 là chỗ trống cho bài học làm việc nhóm: thay `[__]` bằng nội dung nhóm gửi (xem `mau-gop-y.md`); nếu chưa có thì bỏ dòng và để slide 2 dòng.
- Phạm vi số: số kho dùng toàn bộ dữ liệu; số có ghi "cửa sổ" chỉ ở A5.
- Slide bài học dùng 8 bài ★: A1, A2, A3, B1, B2, B4, C1, C2.
