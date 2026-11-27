"""P14: draft of project lessons (problem -> number -> fix -> next time).

Writes slides-pptx/nop/bai-hoc/{bai-hoc-nhap.md, bai-hoc-slide.md, mau-gop-y.md, bai-hoc-nhap.docx}.
All numbers below were checked against the repo and the olist_dw database on 2026-11-28;
each lesson lists its source. Run: python scripts/p14_bai_hoc.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "slides-pptx" / "nop" / "bai-hoc"

G_A = "A. Chỉ số và định nghĩa"
G_B = "B. Dữ liệu, ETL và thiết kế kho"
G_C = "C. Công cụ (Power BI, Git, môi trường) và làm việc nhóm"
GROUPS = [G_A, G_B, G_C]

# id, group, star, title, problem, number, fix, next, source, people
L = []


def add(id, group, star, title, problem, number, fix, nxt, source, people):
    assert len(title) <= 65, (id, len(title), title)
    L.append(dict(id=id, group=group, star=star, title=title, problem=problem, number=number,
                  fix=fix, nxt=nxt, source=source, people=people))


# ---------------------------------------------------------------- A
add("A1", G_A, True, "Một KPI một định nghĩa: GMV lệch gần 0,1 triệu BRL",
    "GMV có hai cách đo: tổng giá hàng của mọi đơn, hoặc chỉ đơn không thuộc nhóm Failed (huỷ, không khả dụng).",
    "13.591.643,70 so với 13.494.400,74 BRL (lệch 97.242,96 BRL, 0,7%); Orders 98.199 so với Orders placed 99.441.",
    "Dashboard dùng GMV loại đơn Failed bằng một measure DAX duy nhất, đối chiếu với SQL và ghi định nghĩa cạnh con số.",
    "Viết từ điển KPI (tên, công thức, phạm vi đơn) trước khi dựng bảng và dashboard.",
    "huong-dan/05-nghiep-vu-nhap.md mục 13; truy vấn dw.fact_order_item ngày 28/11/2026 (hai tổng 13.591.643,70 và 13.494.400,74).",
    "Người 1, Phú")
add("A2", G_A, True, "Điểm review đúng hạn sai 0,08: đơn chưa giao bị tính vào nhóm",
    "Cờ giao trễ của đơn chưa giao bằng 0, nên đơn chưa giao rơi vào nhóm \"đúng hạn\" và kéo điểm xuống.",
    "Điểm nhóm đúng hạn 4,21 trước khi sửa, 4,29 sau khi thêm điều kiện is_delivered = 1.",
    "Thêm cột is_delivered vào fact_review ở tầng kho; measure DAX lọc is_delivered = 1. Không sửa ở Power BI.",
    "Mỗi cờ đúng/sai ghi rõ phạm vi áp dụng (chỉ đơn đã giao) và có test riêng.",
    "huong-dan/05-nghiep-vu-nhap.md mục 13; truy vấn mart_cx.v_review_vs_delay (nhóm Giao sớm 4,29 trên 88.653 review).",
    "Người 2, Phú")
add("A3", G_A, True, "Đúng hạn 93,2% che lời hứa rộng: hứa 24,4 ngày, giao 12,6",
    "Ngày dự kiến giao quá rộng nên hầu hết đơn \"đúng hạn\"; chỉ số không phản ánh trải nghiệm của khách.",
    "Hứa TB 24,4 ngày, giao thực tế 12,6 ngày (sớm hơn 11,8); đúng hạn 93,2%, nhưng điểm review 4,29 (giao sớm) rơi xuống 1,70 (trễ trên 7 ngày).",
    "Thêm KPI Promised vs actual (days) và tách điểm review theo mức trễ trên DB2.",
    "Với mỗi KPI dạng tỷ lệ, kiểm ngưỡng của nó (ở đây là ngày hứa) trước khi đặt làm KPI chính.",
    "huong-dan/dashboards/DB2.md mục 8 và 9 (số toàn bộ dữ liệu); truy vấn mart_cx.v_review_vs_delay (4,29 / 4,03 / 3,29 / 2,10 / 1,70).",
    "Người 2")
add("A4", G_A, False, "380 hay 379 seller: phạm vi đơn quyết định cả số 462 và 463",
    "Khám phá dữ liệu đếm seller có đơn ở mọi trạng thái (380); kho chỉ tính đơn không thuộc Failed (379). Tài liệu cũ vì thế ghi 462 deal chốt chưa bán.",
    "380 so với 379 seller; deal chốt chưa bán là 842 − 380 = 462 hoặc 842 − 379 = 463.",
    "KPI Sellers with first sale dùng 379; thống nhất 463 và thêm một dòng giải thích ở mọi chỗ ghi 462 (P13a2).",
    "Ghi phạm vi (có hay không đơn Failed) cạnh mỗi con số đếm; sinh tài liệu từ một nguồn duy nhất.",
    "huong-dan/05-nghiep-vu-nhap.md mục 13; truy vấn dw.fact_lead_funnel (8.000 / 842 / 379 / 463); handoff/2026-11-28-P13a-nguoi-4.md.",
    "Người 4, Phú")
add("A5", G_A, False, "Cửa sổ 01/2017–08/2018 lệch 0,33% so với toàn bộ dữ liệu",
    "Năm 2016 và cuối 2018 rất thưa; nếu không lọc thì xu hướng và dự báo bị méo.",
    "2016 chỉ 329 đơn; 09/2018 có 16 đơn, 10/2018 có 4 đơn. GMV cửa sổ 13.449.529,68 so với toàn bộ 13.494.400,74 BRL (lệch 44.871,06 BRL).",
    "Cột dim_date[InWindow] làm bộ lọc mức báo cáo; ghi phạm vi (cửa sổ hay toàn bộ) trên mỗi slide có số.",
    "Chốt phạm vi thời gian ngay ở phần khảo sát và in nó cạnh mọi con số.",
    "huong-dan/05-nghiep-vu-nhap.md mục 13; huong-dan/dashboards/DB1.md mục 9; truy vấn dw.fact_order_item.",
    "Người 1, Phú")

# ---------------------------------------------------------------- B
add("B1", G_B, True, "Đối soát với nguồn bắt lỗi mà log không thấy: thiếu 21.206 đơn",
    "Lần nạp bù đầu của tầng Silver (lakehouse) chạy xong không báo lỗi nhưng thiếu gần một nửa số đơn.",
    "24.765 trên 45.971 đơn (53,9%), thiếu 21.206 đơn. Sau khi sửa, đối soát đạt 16/16 bảng.",
    "So Silver với bảng nguồn mới lộ ra. Nguyên nhân: Spark tính lại DataFrame đã cache sau khi bảng nguồn bị xoá; sửa bằng localCheckpoint().",
    "Đặt phép đối soát số dòng và tổng tiền với nguồn ở cuối mỗi luồng, bắt buộc, thay vì tin log.",
    "handoff/2026-11-19-P10-lakehouse.md (mục đối soát); report/chapters/06-ket-luan.tex.",
    "Phú")
add("B2", G_B, True, "Gắn cờ thay vì xoá: giữ 1.411 đơn, chỉ loại 42 điểm có lý do",
    "Một số đơn có mốc thời gian sai hoặc thiếu; một số toạ độ nằm ngoài Brazil.",
    "1.411 đơn (1,4% trong 99.441) có cờ chất lượng nhưng vẫn giữ vì là đơn thật có tiền; 42 điểm toạ độ ngoài Brazil bị loại và ghi etl_log.rejected_rows; tổng giá hàng ở kho khớp nguồn (13.591.643,70 BRL).",
    "Cột dq_flag_count trên fact; dòng bị loại ghi etl_log.rejected_rows kèm lý do, không xoá âm thầm.",
    "Quyết định \"gắn cờ hay loại\" theo từng loại lỗi trước khi viết ETL và đo số dòng bị ảnh hưởng.",
    "attach/Nguoi 3/.../GUI-NGUOI-4.md mục 2 bài 1; truy vấn dw.fact_order_fulfillment (1.411 / 99.441); handoff/2026-11-05-P2.md (42 điểm).",
    "Người 3, Phú")
add("B3", G_B, False, "Dòng con đến trước dòng cha: thử lại mồ côi, 16/16 bảng khớp",
    "Khi nạp tăng dần, deal có thể đến trước MQL; bị loại vĩnh viễn thì kết quả tăng dần lệch nạp đầy đủ.",
    "Sau 11 đợt tăng dần, 16/16 bảng dim và fact khớp nạp đầy đủ; 3 phép kiểm thử kịch bản mồ côi đạt; funnel lấp dần: MQL 2.002 → 8.000, deal 3 → 842.",
    "Mỗi thủ tục ODS lấy lại các bản ghi mồ côi của lô trước và nạp khi đã có cha; extract theo \"chưa có trong staging\" thay vì mốc ngày.",
    "Giả định thứ tự đến của hai hệ thống không đảm bảo; viết sẵn test \"đến muộn\" từ đầu.",
    "handoff/2026-11-05-P5.md (mục thử lại dòng mồ côi và kết quả incremental = full).",
    "Người 3, Phú")
add("B4", G_B, True, "Dựng lại bằng một lệnh trong 396 giây, 16/16 bảng khớp",
    "Một phụ thuộc ngầm: chạy pipeline không có --with-api trượt phép kiểm thử API cuối vì thiếu điều kiện \"chưa nạp API thì đạt\"; chỉ lộ ra khi dựng lại ở cấu hình khác.",
    "Dựng lại không API 396,0 giây (có API: 500,0 giây cho các bước tương đương); 16/16 bảng dim và fact khớp; 136/136 phép kiểm thử đạt, cộng 20 phép API.",
    "Sửa điều kiện test (commit 89fa340); dùng scripts/rebuild_all.py và scripts/compare_databases.py làm bài kiểm tra tái lập.",
    "Chạy kiểm thử tái lập sau mỗi phase và với mọi công tắc bật/tắt.",
    "handoff/2026-11-19-etl-loi-va-api.md; handoff/rebuild-report.md.",
    "Phú")
add("B5", G_B, False, "Chọn grain là dòng hàng: 1.278 đơn có từ hai seller",
    "Một đơn có thể gồm hàng của nhiều seller và nhiều sản phẩm; sản phẩm và seller nằm ở cấp dòng hàng.",
    "1.278 trên 98.666 đơn có dòng hàng (1,3%) có từ 2 seller; 9.803 đơn (9,9%) có nhiều dòng hàng; 112.650 dòng hàng.",
    "fact_order_item lấy grain là dòng hàng; fact_order_fulfillment lấy grain là đơn (accumulating snapshot).",
    "Viết grain thành một câu và kiểm khoá duy nhất ở grain đó trước khi vẽ bảng fact.",
    "attach/Nguoi 3/.../GUI-NGUOI-4.md mục 2 bài 3 (không kèm số); truy vấn dw.fact_order_fulfillment (seller_count, item_count) và dw.fact_order_item.",
    "Người 3")
add("B6", G_B, False, "Phân cấp phải mang theo cấp trên: 303 tên thành phố bị trùng",
    "Tên thành phố không duy nhất; drill-down theo tên đơn thuần sẽ cộng nhầm hai nơi khác nhau.",
    "303 tên thành phố xuất hiện ở từ hai bang trở lên; \"bom jesus\" và \"sao domingos\" ở 6 bang.",
    "Phân cấp Vùng → Bang → Thành phố → Zip, mỗi cấp mang theo cấp trên.",
    "Kiểm tính duy nhất của từng cấp trong phân cấp trước khi dựng drill-down.",
    "attach/Nguoi 3/.../GUI-NGUOI-4.md mục 2 bài 2; truy vấn dw.dim_geography (đếm tên thành phố theo số bang).",
    "Người 3")

# ---------------------------------------------------------------- C
add("C1", G_C, True, "Measure trùng tên: chép trang sang vẫn chạy bản cũ của file tổng",
    "Late rate và Avg lead days có ở file DB3 riêng (bản đã sửa) và ở file tổng (bản cũ). Visual gọi measure theo tên nên chạy bản cũ.",
    "Chọn cỡ hàng XL: đúng phải ra 15,2 ngày và 9,5% trễ, file tổng ra 12,5 ngày và 6,8%.",
    "Sửa thẳng công thức measure đang có trong file tổng (không tạo measure trùng tên, không đổi tên); kiểm lại bằng bảng thao tác và kết quả.",
    "Cả nhóm dựng trên cùng một file gốc; khi ghép, so từng công thức của các measure trùng tên.",
    "powerbi/SUA-DB3-FILE-TONG.md mục 1 đến 4; PBIP file tổng (Late rate, Avg lead days có nhánh TREATAS); powerbi/measures.md mục 9.3.",
    "Người 3, Nhi (người ghép file tổng)")
add("C2", G_C, True, "Slicer không tới measure: dim_product chỉ nối một fact",
    "dim_product chỉ nối fact_order_item, nên slicer ngành và cỡ hàng không lọc measure tính trên fact_order_fulfillment và fact_review. Khi chỉ sửa mẫu số của % negative, tử số vẫn là toàn bộ.",
    "7 measure phải sửa (On-time rate, Late rate, Avg lead days, Avg promised days, Reviews, Avg review, % negative). Thẻ % negative từng ra 1398,9% [__] (cần Nhi xác nhận số).",
    "Thêm nhánh ISCROSSFILTERED và TREATAS qua order_id, lọc cả tử lẫn mẫu; khi không có bộ lọc đó, kết quả bằng bản gốc.",
    "Lập bảng \"dim nào lọc được fact nào\" từ powerbi/model.md trước khi viết measure; thử từng measure với từng slicer.",
    "PBIP file tổng (_Measures.tmdl); powerbi/measures.md mục 9.3. Số 1398,9% lấy từ mô tả của Nhi, chưa có file lưu lại.",
    "Người 3, Người 2")
add("C3", G_C, False, "Bảng mart rời không nhận slicer: thẻ tooltip ra 3,08 thay vì 4,09",
    "v_review_vs_delay, v_seller_scorecard, v_seller_by_channel không nối với dim nào: không nhận slicer, không drill-through được. Thẻ tooltip lấy trung bình đơn giản của 5 nhóm.",
    "3,08 = (4,29 + 4,03 + 3,29 + 2,10 + 1,70) / 5 so với 4,09 đúng; biểu đồ cũ lệch 4,3 / 3,8 / 3,3 / 2,2 / 1,8 so với kho 4,29 / 4,03 / 3,29 / 2,10 / 1,70.",
    "Vẽ lại từ fact_review[Delay bucket] với measure Avg review; ở DB4 drill-through dùng dim_seller và fact_seller_monthly, bảng v_seller_scorecard chỉ để hiển thị.",
    "Dựng visual từ fact và dim; bảng mart dùng để xuất, kiểm và hiển thị phụ.",
    "slides-pptx/nop/Nguoi-4/03-DB2.md mục 5; huong-dan/dashboards/DB4.md mục 5; truy vấn mart_cx.v_review_vs_delay. Thẻ tooltip vẫn chưa sửa tới 28/11.",
    "Người 2, Người 4")
add("C4", G_C, False, "Thuộc tính chỉ có ở một phần dữ liệu: lọc ngành, chốt ra 100%",
    "business_segment chỉ có ở deal đã chốt; lọc theo ngành thì mọi MQL còn lại đều là deal đã chốt.",
    "842 trên 8.000 MQL có business_segment, đúng bằng số deal chốt; khi lọc ngành, tỷ lệ chốt MQL là 100%.",
    "Tắt tương tác của slicer business_segment với 4 visual tính trên MQL (thẻ tỷ lệ chốt, thanh theo kênh, phễu, đường MQL).",
    "Trước khi dùng một thuộc tính làm slicer, đếm tỷ lệ có giá trị theo từng nhóm (MQL, deal).",
    "truy vấn dw.fact_lead_funnel nối dw.dim_lead_profile (8.000 / 842 / 842); cài đặt tương tác trang DB4 trong PBIP file tổng (4 visual NoFilter).",
    "Người 4")
add("C5", G_C, False, "Power BI Desktop tự lưu đè 64 file dự án; 7 file .pbix nặng 42 MB",
    "Mở dự án PBIP bằng Power BI Desktop thì ứng dụng ghi đè nhiều file mô hình; diff chỉ là lineageTag, định dạng và đường dẫn tham số. File .pbix nặng, không hợp với Git.",
    "64 file powerbi/olist_base/ bị ghi đè và phải restore; 7 file .pbix cỡ 41,8–42,6 MB nằm trong powerbi/.",
    "Thêm *.pbix và thư mục tạm vào .gitignore; chỉ commit khi diff có thay đổi thật, còn lại restore.",
    "Mỗi người làm trên bản sao; duyệt thay đổi bằng git diff trước khi commit; không để Desktop mở thư mục đã commit.",
    "handoff/2026-11-27-chuyen-session.md (64 file); kích thước ls -l powerbi/*.pbix ngày 28/11/2026; .gitignore.",
    "Phú, Nhi")

# ------------------------------------------------- small lessons (appendix, not counted)
SMALL = [
    ("S1", "Sao chép visual không mang theo cài đặt trang",
     "Trang drill-through mất trường drill-through; định dạng có điều kiện (fx) gắn trên từng visual bị mất.",
     "3 thẻ Tỷ lệ giao trễ (trang chính, Chi tiết bang, tooltip) phải gắn lại Color Late rate; 2 trang drill-through phải đặt lại trường lọc.",
     "Đặt lại trường drill-through và gắn lại fx theo bảng 3 bước.",
     "Sau khi chép, mở lại Page information và Format của từng visual theo danh sách kiểm.",
     "powerbi/SUA-DB3-FILE-TONG.md mục 3; số trang drill-through đếm từ PBIP file tổng.", "Người 3, Người 4"),
    ("S2", "Display units: thẻ GMV của một seller luôn hiện 0",
     "Thẻ đặt đơn vị hiển thị là triệu cho một seller có GMV nhỏ.",
     "GMV seller 7d13fca1… là 113.629 BRL; chia triệu ra 0,1, hiển thị 0 [__] (cần Nhi hoặc Người 4 xác nhận; PBIP file tổng hiện không còn thấy lỗi này).",
     "Đổi đơn vị sang nghìn hoặc để tự động.",
     "Chọn đơn vị hiển thị theo cỡ nhỏ nhất của dữ liệu trên thẻ.",
     "Mô tả của Nhi trong yêu cầu P14; truy vấn mart_acquisition.v_seller_scorecard (113.628,97 BRL).", "Người 4"),
    ("S3", "Tenant trường tắt Publish to web; Key Influencers không hiện khi publish",
     "Tài khoản trường tắt mục Publish to web; visual Key Influencers không hiển thị ở bản công khai.",
     "1 visual (Key Influencers) phải thay bằng biểu đồ thanh ở bản publish; link và QR: [__] (Phú).",
     "Publish qua tenant khác và publish đè (Replace) để giữ link và QR; slide dùng ảnh chụp Key Influencers từ Desktop.",
     "Thử Publish to web sớm, không để đến cuối; ghi sẵn phương án ảnh chụp.",
     "file hướng dẫn gốc của repo (mục Trạng thái hiện tại); slides-pptx/nop/Nguoi-4/gia-tri-doc-tay.md; slides-pptx/nop/Nguoi-4/08-publish-checklist.md.", "Phú, Nhi"),
    ("S4", "Overleaf nhận tối đa 180 file mỗi lần tải",
     "Bộ slide và báo cáo có quá nhiều file hình nên không tải lên Overleaf được.",
     "Slide 213 file và báo cáo 189 file; sau khi lọc hình thật sự dùng: 113 và 147 file.",
     "Viết lại script tạo zip chỉ lấy hình được dùng; tách zip theo từng người.",
     "Giới hạn file của công cụ cộng tác biết từ đầu và gom hình theo phần ngay khi tạo.",
     "handoff/2026-11-25-P12g-zip.md.", "Phú"),
    ("S5", "Cơ sở dữ liệu nằm trên một máy: mọi thứ phải xuất ra file",
     "Chỉ một máy chạy kho; các bạn khác dựng dashboard, báo cáo và slide từ file.",
     "45 file CSV cho Power BI (exports/powerbi); hơn 50 file trong handoff/ (51 file ngày 28/11/2026).",
     "Mỗi phase kết thúc bằng handoff có số liệu truy vấn thật và file xuất; cả nhóm làm từ các file đó.",
     "Ghi trong handoff cả cách kiểm số (truy vấn) để người khác tự đối chiếu được.",
     "file hướng dẫn gốc của repo (mục Ai làm gì); đếm file exports/powerbi/*.csv và handoff/ ngày 28/11/2026.", "Phú"),
    ("S6", "Tương quan cao do định nghĩa, không phải do quan hệ thật",
     "Hai cặp biến trong ma trận tương quan có hệ số cao vì cùng một công thức.",
     "Tiền hàng và tổng thanh toán ρ = 0,99 (thanh toán = tiền hàng + phí vận chuyển); ngày vận chuyển và lead time ρ = 0,89.",
     "Bỏ tổng thanh toán khỏi hình slide, đánh dấu cặp còn lại.",
     "Loại biến suy ra từ nhau trước khi tính tương quan.",
     "handoff/2026-11-25-P12c-tuong-quan.md.", "Người 2"),
    ("S7", "Mô hình sao không tự nhanh: tốc độ đến từ chỉ mục và materialized view",
     "Trên dữ liệu vài trăm nghìn dòng, truy vấn tổng hợp trên mô hình sao gần bằng trên mô hình chuẩn hoá.",
     "dw nhanh hơn oltp 1,0–1,6 lần ở truy vấn tổng hợp, 7,8 lần ở tra cứu một seller; bỏ chỉ mục khoá ngoại chậm 9,0 lần ở tra cứu; materialized view nhanh hơn view thường 13.709 lần (Q1).",
     "Giữ mô hình sao cho tính nhất quán; thêm chỉ mục khoá ngoại và materialized view cho mart.",
     "Đo trước khi hứa tốc độ; nêu lý do dùng mô hình sao là nhất quán.",
     "handoff/benchmark.md.", "Người 3, Phú"),
]

N = {g: [x for x in L if x["group"] == g] for g in GROUPS}
STAR = [x for x in L if x["star"]]

# ------------------------------------------------------------------ slides
SLIDES = [
    dict(title="Bài học 1/3 – Chỉ số: mỗi KPI một định nghĩa, ghi cạnh con số",
         ids=["A1", "A2", "A3"],
         lines=[
             ("1  Hai cách đo GMV", "13,49 so với 13,59 triệu BRL (lệch 97.243 BRL, 0,7%). Chọn GMV loại đơn Failed, một measure duy nhất, đối chiếu SQL."),
             ("2  Review đúng hạn sai", "4,21 sửa thành 4,29: đơn chưa giao bị tính vào nhóm đúng hạn. Sửa ở tầng kho (is_delivered), không sửa ở Power BI."),
             ("3  Đúng hạn che lời hứa", "Hứa 24,4 ngày, giao 12,6 ngày nên đúng hạn 93,2% dễ đạt; điểm review rơi từ 4,29 xuống 1,70. Thêm KPI hứa so với thực tế."),
         ],
         note="Ba bài học này cùng một ý: con số chỉ có nghĩa khi biết nó đo cái gì. GMV có hai cách đo, lệch gần 0,1 triệu BRL; điểm review từng sai 0,08 vì tính cả đơn chưa giao. Nhóm chọn một định nghĩa, ghi cạnh con số và sửa ở tầng kho."),
    dict(title="Bài học 2/3 – Dữ liệu và ETL: đối soát, dựng lại được mới tin",
         ids=["B1", "B2", "B4"],
         lines=[
             ("1  Đối soát với nguồn", "Silver thiếu 21.206 đơn (24.765 trên 45.971) mà log không báo lỗi. Phép so với bảng nguồn mới lộ ra; sửa bằng localCheckpoint()."),
             ("2  Gắn cờ, không xoá", "Giữ 1.411 đơn (1,4%) có cờ chất lượng; chỉ loại 42 điểm toạ độ ngoài Brazil, ghi lý do. Tổng giá hàng khớp nguồn 13.591.643,70 BRL."),
             ("3  Dựng lại một lệnh", "396 giây, 16/16 bảng khớp, 136/136 kiểm thử đạt. Dựng lại không API lộ ra một phép kiểm thử thiếu điều kiện."),
         ],
         note="Có lỗi không do log báo mà do đối soát: lakehouse thiếu 21 nghìn đơn mà luồng vẫn chạy xong. Vì vậy nhóm gắn cờ thay vì xoá, ghi mọi dòng bị loại, và kiểm tra tái lập bằng cách dựng lại toàn bộ trong 396 giây."),
    dict(title="Bài học 3/3 – Công cụ: ghép dashboard sai ở chỗ khó thấy",
         ids=["C1", "C2", None],
         lines=[
             ("1  Measure trùng tên", "Chép trang DB3 sang file tổng vẫn chạy bản cũ: cỡ XL ra 12,5 ngày và 6,8% thay vì 15,2 ngày và 9,5%. Sửa thẳng measure có sẵn."),
             ("2  Dim chỉ nối một fact", "dim_product chỉ nối fact_order_item nên slicer không tới 7 measure. Thêm TREATAS qua order_id, lọc cả tử lẫn mẫu."),
             ("3  Làm việc nhóm", "[__] chờ nhóm bổ sung (phân công, Git, khó khăn thực tế): xem mau-gop-y.md. Gợi ý số sẵn có: 45 CSV và hơn 50 file handoff cho cả nhóm làm từ file."),
         ],
         note="Khi ghép bốn dashboard vào một file, lỗi không hiện ra ở giao diện: slicer vẫn lọc nhưng một số thẻ không đổi. Nhóm phải kiểm từng measure với từng slicer. Dòng thứ ba để dành cho các bạn bổ sung bài học làm việc nhóm."),
]

KQ = dict(
    title="Kết quả đạt được: kho chạy, bốn dashboard, 99 measure",
    cards=[
        ("1,56 triệu", "dòng từ hai hệ thống nguồn (1.559.764: OLTP 1.550.922 và CRM 8.842)", "handoff/2026-11-05-P0.md"),
        ("16", "bảng trong kho: 10 chiều và 6 fact; 17 view ở 4 data mart", "report/chapters/06-ket-luan.tex; handoff/2026-11-14-P8-layers.md"),
        ("4 · 99", "dashboard · measure có công thức (file tổng: 47 bảng, 35 quan hệ)", "powerbi/measures.md mục 9; PBIP file tổng"),
        ("13.709×", "materialized view nhanh hơn view thường (truy vấn GMV theo bang × tháng)", "handoff/benchmark.md mục 3"),
    ],
    strip="136 kiểm thử đạt · dựng lại một lệnh 396 giây, 16/16 bảng khớp · lakehouse đối soát 16/16 bảng · GMV 13,49 triệu BRL từ 98.199 đơn",
    strip_src="handoff/2026-11-19-etl-loi-va-api.md; handoff/2026-11-19-P10-reconcile.md; slides/sections/05-tong-ket.tex",
    note="Kho chạy từ đầu đến cuối: 16 bảng từ hơn 1,5 triệu dòng nguồn, bốn dashboard dùng chung một mô hình với 99 measure. Chỉ số hiệu năng đáng nhớ là materialized view nhanh hơn view thường hơn mười nghìn lần, trong khi mô hình sao tự nó chỉ nhanh hơn 1,0 đến 1,6 lần. Mọi số đều có nguồn trong handoff.",
)

KT = dict(
    title="Kiến thức nền tảng thu được: năm mảng",
    rows=[
        ("Thiết kế kho hình sao", "grain, ba loại fact, SCD loại 1 và 2, bus matrix, bảng chiều dùng chung"),
        ("ETL có kiểm thử", "làm sạch ở ODS, ghi dòng bị loại, đối soát số dòng và tổng tiền, nạp tăng dần, tái lập"),
        ("Khám phá dữ liệu và thống kê", "profiling, ngoại lai (IQR, iForest), Spearman, χ², Cramér's V, MCA, mùa vụ"),
        ("BI và dashboard", "mô hình ngữ nghĩa, DAX, drill-down, drill-through, tooltip, dự báo, Key Influencers, định dạng có điều kiện"),
        ("Mở rộng", "lakehouse (Debezium, Kafka, Spark, Iceberg, dbt, Trino) và dữ liệu API công khai (IBGE, Banco Central, BrasilAPI, Open-Meteo)"),
    ],
    src="slides/sections/05-tong-ket.tex (frame Kiến thức thu được); handoff P8, P10, P12c, P9.",
    note="Năm mảng này khớp năm phần của bài: nghiệp vụ và dữ liệu, thiết kế kho, ETL, BI, mở rộng. Mỗi mảng có một sản phẩm chạy được trong repo, không chỉ là lý thuyết.",
)


# ------------------------------------------------------------------ writers
def lesson_md(x):
    s = []
    star = "★ " if x["star"] else ""
    s.append("### %s%s. %s" % (star, x["id"], x["title"]))
    s.append("")
    s.append("| Vấn đề | Con số | Cách xử lý | Lần sau |")
    s.append("| --- | --- | --- | --- |")
    s.append("| %s | %s | %s | %s |" % (x["problem"], x["number"], x["fix"], x["nxt"]))
    s.append("")
    s.append("- Nguồn số: %s" % x["source"])
    s.append("- Người liên quan: %s" % x["people"])
    s.append("")
    return s


def build_nhap_md():
    s = ["# Bản nháp bài học tổng kết (vấn đề → con số → cách xử lý → lần sau)", ""]
    s.append("Bản nháp để cả nhóm sửa, thêm, bớt (phiếu góp ý: `mau-gop-y.md`; bản Word: `bai-hoc-nhap.docx`). Mọi bài học lấy từ việc đã xảy ra trong dự án; mỗi con số có nguồn ghi bên dưới bảng. Ngày soạn: 28/11/2026. Dấu ★ là bài đề xuất lên slide. `[__]` là chỗ cần người nêu tên xác nhận.")
    s.append("")
    s.append("## Tổng hợp")
    s.append("")
    s.append("| Nhóm | Số bài | Số bài ★ | Mã bài ★ |")
    s.append("| --- | ---: | ---: | --- |")
    for g in GROUPS:
        st = [x["id"] for x in N[g] if x["star"]]
        s.append("| %s | %d | %d | %s |" % (g, len(N[g]), len(st), ", ".join(st)))
    s.append("| **Cộng** | **%d** | **%d** | |" % (len(L), len(STAR)))
    s.append("")
    s.append("Ngoài ra có %d bài nhỏ ở phụ lục (S1–S%d, không tính vào tổng): dùng để trả lời khi được hỏi, hoặc nâng lên nếu nhóm muốn." % (len(SMALL), len(SMALL)))
    s.append("")
    s.append("Phần của Người 2 (nhận xét chữ về dữ liệu nguồn và DB2) **chưa có**: cần Người 2 bổ sung bài học theo khuôn ở `mau-gop-y.md`.")
    s.append("")
    s.append("## Khuôn mỗi bài")
    s.append("")
    s.append("| Vấn đề | Con số | Cách xử lý | Lần sau |")
    s.append("| --- | --- | --- | --- |")
    s.append("| chuyện gì đã xảy ra | đo được bao nhiêu | đã làm gì | làm gì từ đầu |")
    s.append("")
    for g in GROUPS:
        s.append("## %s" % g)
        s.append("")
        for x in N[g]:
            s.extend(lesson_md(x))
    s.append("## Phụ lục: bài nhỏ (không tính vào tổng)")
    s.append("")
    for (id, title, p, n, f, nx, src, people) in SMALL:
        s.extend(lesson_md(dict(id=id, title=title, star=False, problem=p, number=n, fix=f, nxt=nx, source=src, people=people)))
    s.append("## Việc cần người xác nhận")
    s.append("")
    s.append("- C2: số 1398,9% của thẻ % negative (Nhi): chưa có file lưu lại.")
    s.append("- S2: Display units của thẻ GMV seller (Nhi hoặc Người 4): PBIP file tổng hiện không còn thấy lỗi.")
    s.append("- S3: link Publish to web và ảnh QR (Phú).")
    s.append("- C3: thẻ tooltip 3,08 vẫn chưa sửa trong file tổng (Người 2).")
    s.append("- Nhóm làm việc nhóm: chưa có bài từ Người 1, Người 2, Phú; Người 3 đã gửi bài về kho và ETL (đã đưa vào B2, B4, B5, B6, C1, C2).")
    s.append("")
    return "\n".join(s)


def build_slide_md():
    s = ["# Nội dung slide bài học tổng kết", ""]
    s.append("Dành cho P13. Theo cách trình bày của nhóm 5 (trang 207–212; file PDF có mật khẩu nên cấu trúc lấy theo mô tả trong `docs/prompts/P13-slide-pptx.md` mục 2): mỗi slide 3 dòng đánh số, tiêu đề ngắn bên trái, chi tiết có số bên phải. Số từ `bai-hoc-nhap.md` (mỗi số có nguồn ở đó).")
    s.append("")
    s.append("| # | Tiêu đề (≤ 65 ký tự) | Bố cục | Cách | Bài trong `bai-hoc-nhap.md` |")
    s.append("| ---: | --- | --- | --- | --- |")
    rows = []
    for i, sl in enumerate(SLIDES, 1):
        rows.append((i, sl["title"], "3 dòng đánh số", "Vừa", ", ".join(x for x in sl["ids"] if x) or "-"))
    rows.append((4, KQ["title"], "4 thẻ số lớn + dải", "Nói kỹ", "B4 và số kho"))
    rows.append((5, KT["title"], "5 dòng", "Vừa", "-"))
    for t in rows:
        assert len(t[1]) <= 65, (len(t[1]), t[1])
        s.append("| %d | %s | %s | %s | %s |" % t)
    s.append("")
    for i, sl in enumerate(SLIDES, 1):
        s.append("## Slide %d – %s" % (i, sl["title"]))
        s.append("")
        s.append("| Dòng | Nội dung (tiêu đề trái → chi tiết có số phải) |")
        s.append("| --- | --- |")
        for (a, b) in sl["lines"]:
            s.append("| %s | %s |" % (a, b))
        s.append("")
        s.append("Nguồn số: " + "; ".join("%s (%s)" % (x, next(l["source"] for l in L if l["id"] == x).split(";")[0]) for x in sl["ids"] if x) + ".")
        s.append("")
        s.append("*Ghi chú người nói:* " + sl["note"])
        s.append("")
    s.append("## Slide 4 – %s" % KQ["title"])
    s.append("")
    s.append("| Số lớn | Chú thích | Nguồn |")
    s.append("| --- | --- | --- |")
    for (a, b, c) in KQ["cards"]:
        s.append("| **%s** | %s | %s |" % (a, b, c))
    s.append("")
    s.append("Dải dưới: %s. Nguồn: %s." % (KQ["strip"], KQ["strip_src"]))
    s.append("")
    s.append("*Ghi chú người nói:* " + KQ["note"])
    s.append("")
    s.append("## Slide 5 – %s" % KT["title"])
    s.append("")
    s.append("| Mảng | Nội dung |")
    s.append("| --- | --- |")
    for (a, b) in KT["rows"]:
        s.append("| %s | %s |" % (a, b))
    s.append("")
    s.append("Nguồn: %s" % KT["src"])
    s.append("")
    s.append("*Ghi chú người nói:* " + KT["note"])
    s.append("")
    s.append("## Ghi chú cho P13")
    s.append("- Dòng 3 của slide 3 là chỗ trống cho bài học làm việc nhóm: thay `[__]` bằng nội dung nhóm gửi (xem `mau-gop-y.md`); nếu chưa có thì bỏ dòng và để slide 2 dòng.")
    s.append("- Phạm vi số: số kho dùng toàn bộ dữ liệu; số có ghi \"cửa sổ\" chỉ ở A5.")
    s.append("- Slide bài học dùng 8 bài ★: A1, A2, A3, B1, B2, B4, C1, C2.")
    s.append("")
    return "\n".join(s)


def build_gopy_md():
    s = ["# Phiếu góp ý bài học tổng kết", ""]
    s.append("Mỗi người đánh dấu **Giữ / Sửa / Bỏ** cho từng bài (đánh X vào một ô), ghi nội dung sửa ở cột cuối, rồi thêm tối đa 2 bài mới theo khuôn ở cuối phiếu. Chi tiết từng bài: `bai-hoc-nhap.md`.")
    s.append("")
    s.append("**Người góp ý:** ____________________   **Ngày:** ____________")
    s.append("")
    s.append("| Mã | Bài (★ = đề xuất lên slide) | Giữ | Sửa | Bỏ | Nội dung sửa hoặc lý do bỏ |")
    s.append("| --- | --- | :-: | :-: | :-: | --- |")
    for g in GROUPS:
        s.append("| | **%s** | | | | |" % g)
        for x in N[g]:
            s.append("| %s | %s%s | ☐ | ☐ | ☐ | |" % (x["id"], "★ " if x["star"] else "", x["title"]))
    s.append("| | **Bài nhỏ (phụ lục)** | | | | |")
    for (id, title, *_r) in SMALL:
        s.append("| %s | %s | ☐ | ☐ | ☐ | |" % (id, title))
    s.append("")
    s.append("**Bài nên đưa thêm hoặc bớt khỏi slide:** ______________________________")
    s.append("")
    for k in (1, 2):
        s.append("## Bài thêm %d (tuỳ chọn)" % k)
        s.append("")
        s.append("Tiêu đề (câu kết luận có số, tối đa 65 ký tự): ______________________________")
        s.append("")
        s.append("| Vấn đề | Con số (kèm nguồn) | Cách xử lý | Lần sau |")
        s.append("| --- | --- | --- | --- |")
        s.append("| | | | |")
        s.append("")
        s.append("Nhóm: ☐ Chỉ số  ☐ Dữ liệu, ETL, kho  ☐ Công cụ và làm việc nhóm. Người liên quan: ____________")
        s.append("")
    s.append("## Gợi ý chủ đề cho phần còn trống")
    s.append("- Người 2: dữ liệu nguồn, khám phá dữ liệu, DB2 (bài học riêng của Người 2 chưa có).")
    s.append("- Cả nhóm: phân công, Git, thời gian, khó khăn khi dựng dashboard (dòng 3 của slide bài học 3/3).")
    s.append("")
    return "\n".join(s)


def build_docx(path):
    from docx import Document
    from docx.shared import Pt
    from docx.enum.section import WD_ORIENT

    d = Document()
    sec = d.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = sec.page_height, sec.page_width
    st = d.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10)
    d.add_heading("Bản nháp bài học tổng kết", 0)
    d.add_paragraph("Khuôn mỗi bài: vấn đề → con số → cách xử lý → lần sau. Dấu ★ là bài đề xuất lên slide. [__] là chỗ cần người nêu tên xác nhận. Ngày soạn 28/11/2026. Sửa trực tiếp trên file này rồi gửi lại.")
    d.add_heading("Tổng hợp", 1)
    t = d.add_table(rows=1, cols=4)
    t.style = "Table Grid"
    for i, h in enumerate(["Nhóm", "Số bài", "Số bài ★", "Mã bài ★"]):
        t.rows[0].cells[i].text = h
    for g in GROUPS:
        st_ = [x["id"] for x in N[g] if x["star"]]
        r = t.add_row().cells
        r[0].text, r[1].text, r[2].text, r[3].text = g, str(len(N[g])), str(len(st_)), ", ".join(st_)
    r = t.add_row().cells
    r[0].text, r[1].text, r[2].text = "Cộng", str(len(L)), str(len(STAR))
    d.add_paragraph("Phần của Người 2 chưa có: cần Người 2 bổ sung.")

    def lesson(x):
        d.add_heading("%s%s. %s" % ("★ " if x["star"] else "", x["id"], x["title"]), 3)
        tb = d.add_table(rows=2, cols=4)
        tb.style = "Table Grid"
        for i, h in enumerate(["Vấn đề", "Con số", "Cách xử lý", "Lần sau"]):
            tb.rows[0].cells[i].text = h
            for p in tb.rows[0].cells[i].paragraphs:
                for run in p.runs:
                    run.bold = True
        for i, k in enumerate(["problem", "number", "fix", "nxt"]):
            tb.rows[1].cells[i].text = x[k]
        d.add_paragraph("Nguồn số: " + x["source"])
        d.add_paragraph("Người liên quan: " + x["people"])
        d.add_paragraph("Giữ ☐   Sửa ☐   Bỏ ☐   Ghi chú: ____________________")

    for g in GROUPS:
        d.add_heading(g, 1)
        for x in N[g]:
            lesson(x)
    d.add_heading("Phụ lục: bài nhỏ (không tính vào tổng)", 1)
    for (id, title, p, n, f, nx, src, people) in SMALL:
        lesson(dict(id=id, title=title, star=False, problem=p, number=n, fix=f, nxt=nx, source=src, people=people))
    d.add_heading("Việc cần người xác nhận", 1)
    for line in ["C2: số 1398,9% của thẻ % negative (Nhi).", "S2: Display units của thẻ GMV seller (Nhi hoặc Người 4).",
                 "S3: link Publish to web và ảnh QR (Phú).", "C3: thẻ tooltip 3,08 chưa sửa trong file tổng (Người 2).",
                 "Làm việc nhóm: chưa có bài từ Người 1, Người 2, Phú."]:
        d.add_paragraph(line, style="List Bullet")
    d.add_heading("Bài thêm (tối đa 2)", 1)
    for k in (1, 2):
        d.add_paragraph("Tiêu đề (câu kết luận có số, tối đa 65 ký tự): ____________________")
        tb = d.add_table(rows=2, cols=4)
        tb.style = "Table Grid"
        for i, h in enumerate(["Vấn đề", "Con số (kèm nguồn)", "Cách xử lý", "Lần sau"]):
            tb.rows[0].cells[i].text = h
    d.save(path)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "bai-hoc-nhap.md").write_text(build_nhap_md(), encoding="utf-8")
    (OUT / "bai-hoc-slide.md").write_text(build_slide_md(), encoding="utf-8")
    (OUT / "mau-gop-y.md").write_text(build_gopy_md(), encoding="utf-8")
    build_docx(OUT / "bai-hoc-nhap.docx")
    print("lessons:", len(L), "star:", len(STAR), "small:", len(SMALL))
    for g in GROUPS:
        print(g, len(N[g]), [x["id"] for x in N[g] if x["star"]])


if __name__ == "__main__":
    main()
