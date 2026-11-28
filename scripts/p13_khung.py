"""P13 step 1: numbers sheet and slide frame for the .pptx deck.

Writes (all under slides-pptx/):
  so-lieu-chot.xlsx   every number used on slides (code, value, unit, scope, source) + conflicts
  khung.yaml          one entry per slide (content only, no drawing)
  khung.xlsx          one row per slide, with time totals per part and per person
  ghep-bai.md         member file -> slide mapping, unused content, open [__] by person

Run: python scripts/p13_khung.py
Inputs: slides/sections/*.tex (existing frame titles), slides-pptx/nop/Nguoi-4/*.md,
        slides-pptx/nop/bai-hoc/bai-hoc-slide.md, member files in attach/.
"""
from __future__ import annotations

import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

import yaml
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "slides-pptx"
NOP4 = OUT / "nop" / "Nguoi-4"
BH = OUT / "nop" / "bai-hoc"

SEC = {"NK": 30, "V": 12, "L": 4}
CACH = {"NK": "Nói kỹ", "V": "Vừa", "L": "Lướt"}
CACH_REV = {v: k for k, v in CACH.items()}
PHAN = {0: "Mở đầu", 1: "Khảo sát", 2: "Phân tích và thiết kế", 3: "Xây dựng hệ thống (dashboard)",
        4: "Chủ đề mở rộng", 5: "Tổng kết"}
NGUOI = {"P": "Phú", "N1": "Người 1", "N2": "Người 2", "N3": "Người 3", "N4": "Người 4"}
BACKSLASH = chr(92)

# ----------------------------------------------------------------------------- numbers
# code, value, unit, scope, source
NUM = [
    ("GMV_TOTAL", "13.494.400,74", "BRL", "toàn bộ", "huong-dan/dashboards/DB1.md mục 9; truy vấn dw.fact_order_item 28/11/2026"),
    ("GMV_WINDOW", "13.449.529,68", "BRL", "cửa sổ 01/2017–08/2018", "DB1.md mục 9"),
    ("GMV_ALLPRICE", "13.591.643,70", "BRL", "toàn bộ, mọi đơn", "huong-dan/05-nghiep-vu-nhap.md mục 13; truy vấn"),
    ("GMV_GAP", "97.242,96", "BRL", "toàn bộ", "13.591.643,70 trừ 13.494.400,74"),
    ("ORDERS_TOTAL", "98.199", "đơn", "toàn bộ", "DB1.md mục 9"),
    ("ORDERS_PLACED", "99.441", "đơn", "toàn bộ", "DB2.md mục 9"),
    ("ORDERS_WINDOW", "97.905", "đơn", "cửa sổ", "DB1.md mục 9"),
    ("AOV_TOTAL", "137,42", "BRL/đơn", "toàn bộ", "DB1.md mục 9"),
    ("AOV_WINDOW", "137,37", "BRL/đơn", "cửa sổ", "DB1.md mục 9"),
    ("FREIGHT_RATIO", "16,6%", "% giá hàng", "toàn bộ và cửa sổ", "DB1.md mục 9"),
    ("FREIGHT_WINDOW", "2.234.177", "BRL", "cửa sổ", "DB1.md mục 9; truy vấn"),
    ("ONTIME_RATE", "93,2%", "% đơn đã giao", "toàn bộ và cửa sổ", "DB2.md mục 9"),
    ("LATE_RATE", "6,8%", "% đơn đã giao", "toàn bộ và cửa sổ", "DB2.md mục 9"),
    ("CANCEL_RATE", "1,24%", "% đơn đặt", "toàn bộ", "DB2.md mục 9"),
    ("AVG_REVIEW", "4,09", "điểm", "toàn bộ và cửa sổ", "DB2.md mục 9"),
    ("LEAD_DAYS_TOTAL", "12,6", "ngày", "toàn bộ", "DB2.md mục 9"),
    ("LEAD_DAYS_WINDOW", "12,5", "ngày", "cửa sổ", "DB2.md mục 9"),
    ("PROMISED_TOTAL", "24,4", "ngày", "toàn bộ", "DB2.md mục 8 và 9"),
    ("PROMISED_WINDOW", "24,3", "ngày", "cửa sổ", "DB2.md mục 9"),
    ("EARLY_DAYS_TOTAL", "11,8", "ngày", "toàn bộ", "DB2.md mục 9"),
    ("REVIEW_EARLY", "4,29", "điểm", "toàn bộ", "truy vấn mart_cx.v_review_vs_delay"),
    ("REVIEW_ONDAY", "4,03", "điểm", "toàn bộ", "truy vấn mart_cx.v_review_vs_delay"),
    ("REVIEW_L13", "3,29", "điểm", "toàn bộ", "truy vấn mart_cx.v_review_vs_delay"),
    ("REVIEW_L47", "2,10", "điểm", "toàn bộ", "truy vấn mart_cx.v_review_vs_delay"),
    ("REVIEW_L7", "1,70", "điểm", "toàn bộ", "truy vấn mart_cx.v_review_vs_delay"),
    ("NEG_WINDOW", "14,6%", "% review", "cửa sổ", "DB2.md mục 9"),
    ("REPEAT_RATE", "3,11%", "% khách", "cửa sổ", "DB2.md mục 9"),
    ("GMV_JAN17", "120.098", "BRL", "tháng 01/2017", "truy vấn dw.fact_order_item"),
    ("GMV_NOV17", "1.003.862", "BRL", "tháng 11/2017", "DB1.md mục 8; truy vấn"),
    ("MOM_NOV17", "+52,1%", "%", "11/2017 so với 10/2017", "DB1.md mục 9; truy vấn"),
    ("BF_DAY", "152.654", "BRL", "24/11/2017", "DB1.md mục 8; truy vấn"),
    ("SUDESTE_SHARE", "65,4%", "% GMV", "cửa sổ", "DB3.md mục 8; truy vấn"),
    ("ONTIME_NOV17", "87,6%", "%", "11/2017", "DB2.md mục 8; truy vấn"),
    ("ONTIME_MAR18", "81,0%", "%", "03/2018", "DB2.md mục 8; truy vấn"),
    ("PARETO_CAT", "18/74", "danh mục tạo 80% GMV", "toàn bộ", "DB1.md mục 8; truy vấn mart_sales.v_category_pareto"),
    ("FC_0918", "846.572", "BRL (dự báo)", "09/2018", "slides-pptx/nop/Nguoi-4/gia-tri-doc-tay.md (Nhi đọc từ Power BI)"),
    ("FC_1018", "844.285", "BRL (dự báo)", "10/2018", "gia-tri-doc-tay.md"),
    ("FC_1118", "841.997", "BRL (dự báo)", "11/2018", "gia-tri-doc-tay.md"),
    ("KI_TOP1", "×5,56", "lần", "Key Influencers: giao trễ", "gia-tri-doc-tay.md"),
    ("MQLS", "8.000", "MQL", "toàn bộ", "DB4.md mục 9; truy vấn dw.fact_lead_funnel"),
    ("WON", "842", "deal", "toàn bộ", "DB4.md mục 9"),
    ("SELL_FIRST", "379", "seller", "toàn bộ", "DB4.md mục 9"),
    ("WON_NOSALE", "463", "deal", "toàn bộ", "truy vấn dw.fact_lead_funnel (842 − 379)"),
    ("MQL_WON_RATE", "10,5%", "%", "toàn bộ", "DB4.md mục 9"),
    ("DAYS_CLOSE", "48,5", "ngày", "toàn bộ", "DB4.md mục 9"),
    ("DAYS_WON_SALE", "51,9", "ngày", "toàn bộ", "DB4.md mục 9"),
    ("FUNNEL_GMV_SHARE", "4,99%", "% GMV", "toàn giai đoạn", "truy vấn mart_acquisition.v_seller_by_channel (674.005/13.494.401)"),
    ("FR_NORTE", "22,7%", "% giá hàng", "cửa sổ", "truy vấn dw.fact_order_item; GUI-NGUOI-4.md"),
    ("FR_NORDESTE", "21,7%", "% giá hàng", "cửa sổ", "như trên"),
    ("FR_SUDESTE", "15,2%", "% giá hàng", "cửa sổ", "như trên"),
    ("FR_MA", "26,2%", "% giá hàng", "cửa sổ", "như trên"),
    ("FR_RR", "27,8%", "% giá hàng", "cửa sổ", "như trên"),
    ("FR_SP", "13,8%", "% giá hàng", "cửa sổ", "như trên"),
    ("MA_LEAD", "21,5", "ngày", "cửa sổ", "GUI-NGUOI-4.md; truy vấn"),
    ("MA_LATE", "17,5%", "%", "cửa sổ", "GUI-NGUOI-4.md; truy vấn"),
    ("MA_GMV", "118.587", "BRL", "cửa sổ", "truy vấn"),
    ("MA_DIST", "2.106", "km", "toàn bộ có toạ độ", "truy vấn mart_fulfillment.v_shipping_distance"),
    ("SP_DIST", "248", "km", "toàn bộ có toạ độ", "như trên"),
    ("FR_SIZE_S", "20,2%", "% giá hàng", "cửa sổ", "GUI-NGUOI-4.md; truy vấn"),
    ("FR_SIZE_L", "14,4%", "% giá hàng", "cửa sổ", "như trên"),
    ("SRC_ROWS", "1.559.764", "dòng", "hai hệ thống nguồn", "handoff/2026-11-05-P0.md (1.550.922 + 8.842)"),
    ("SRC_TABLES", "11", "bảng", "nguồn", "handoff/2026-11-05-P0.md"),
    ("SRC_MB", "121", "MB", "nguồn", "handoff/2026-11-05-P0.md"),
    ("DIM_N", "10", "bảng chiều", "kho", "report/chapters/06-ket-luan.tex"),
    ("FACT_N", "6", "bảng fact lõi (thêm fact_state_year của API)", "kho", "như trên; truy vấn information_schema"),
    ("MART_VIEWS", "17", "view mart", "4 data mart", "slides/sections/05-tong-ket.tex"),
    ("TESTS_DW", "136", "phép kiểm thử đạt", "kho (chương 3)", "handoff/2026-11-19-etl-loi-va-api.md"),
    ("TESTS_ALL", "162", "phép ghi vào dq_check mỗi lô", "kho + 6 đối chiếu EDA + 20 API", "như trên; truy vấn etl_log.dq_check (162/162)"),
    ("REBUILD_SEC", "396,0", "giây", "dựng lại không API", "handoff/2026-11-19-etl-loi-va-api.md"),
    ("REBUILD_API_SEC", "500,0", "giây", "dựng lại có API, các bước tương đương", "như trên"),
    ("INCR_BATCHES", "11", "đợt", "nạp tăng dần", "handoff/2026-11-05-P5.md"),
    ("INCR_NEW", "286.144", "bản ghi mới", "11 đợt", "slides/sections/02b-kien-truc-etl-model.tex; Người 3 slide 13"),
    ("ODS_ROWS", "678.183", "dòng", "18 bảng ODS", "handoff/00-TONG-QUAN.md"),
    ("SILVER_MISSING", "21.206", "đơn", "lakehouse Silver lần nạp bù đầu", "handoff/2026-11-19-P10-lakehouse.md (45.971 − 24.765)"),
    ("FLAGGED_ORDERS", "1.411", "đơn có cờ chất lượng", "toàn bộ", "truy vấn dw.fact_order_fulfillment (1,4%)"),
    ("GEO_REJECTED", "42", "điểm toạ độ ngoài Brazil", "toàn bộ", "handoff/2026-11-05-P2.md"),
    ("DIM_GEO", "19.178", "dòng (19.177 + Unknown)", "toàn bộ", "truy vấn dw.dim_geography"),
    ("DIM_GEO_COORD", "19.010", "zip có toạ độ", "toàn bộ", "truy vấn dw.dim_geography"),
    ("DIM_DATE", "1.828", "ngày (2016–2020)", "toàn bộ", "truy vấn dw.dim_date"),
    ("MODEL_TABLES", "47", "bảng", "file tổng Power BI", "PBIP file tổng (powerbi/measures.md mục 9)"),
    ("MODEL_REL", "35", "quan hệ (25 hoạt động)", "file tổng", "như trên"),
    ("MODEL_MEAS", "99", "measure có công thức (100 kể cả 1 measure rỗng)", "file tổng", "như trên"),
    ("PAGES_N", "11", "trang (5 chính, 2 drill-through, 4 tooltip)", "DB1–DB4", "slides-pptx/nop/Nguoi-4/01-tong-quan-dashboard.md"),
    ("VISUALS_N", "82", "visual dữ liệu (66 + 16 thẻ tooltip)", "DB1–DB4", "như trên"),
    ("SLICERS_N", "17", "slicer", "DB1–DB4", "như trên"),
    ("BENCH_STAR", "1,0–1,6×", "star nhanh hơn OLTP", "truy vấn tổng hợp", "handoff/benchmark.md"),
    ("BENCH_LOOKUP", "7,8×", "star nhanh hơn OLTP", "tra cứu một seller", "handoff/benchmark.md"),
    ("BENCH_MV", "13.709×", "materialized view nhanh hơn view", "Q1 GMV theo bang × tháng", "handoff/benchmark.md mục 3"),
    ("LAKE_SNAPSHOT", "1.273.620", "dòng snapshot Debezium", "nạp ban đầu đến 31/12/2017", "handoff/2026-11-19-P10-lakehouse.md"),
    ("LAKE_RECON", "16/16", "bảng Gold khớp kho", "lakehouse", "handoff/2026-11-19-P10-reconcile.md"),
    ("LESSON_WIN_CUT", "0,33%", "lệch cửa sổ so với toàn bộ", "GMV", "13.449.529,68 so với 13.494.400,74"),
]

NUM.extend([
    ("BF_ORDERS", "1.176", "đơn", "24/11/2017", "docx Người 2 mục 2.4.2 và 3.1.7"),
    ("BF_MULT", "6,6", "lần so với trung bình 23 ngày đầu tháng 11/2017 (178 đơn/ngày)", "11/2017", "docx Người 2 mục 3.1.7"),
    ("V_LATE_REV", "0,403", "Cramér's V cờ giao trễ – nhóm review", "toàn bộ", "docx Người 2 mục 3.1.6; handoff/2026-11-14-P8-eda.md"),
    ("ETA_LEAD", "0,604", "η lead time – cờ giao trễ", "toàn bộ", "docx Người 2 mục 3.1.6"),
    ("RHO_DIST_FREIGHT", "0,632", "Spearman khoảng cách – phí vận chuyển", "toàn bộ", "handoff/geo-distance.md"),
    ("RHO_DIST_LEAD", "0,539", "Spearman khoảng cách – lead time", "toàn bộ", "handoff/geo-distance.md"),
    ("PARETO_SELLER", "540/3.053", "seller tạo 80% GMV", "toàn bộ", "docx Người 2 mục 3.1.2"),
    ("PARETO_STATE", "7/27", "bang của khách tạo 80% GMV", "cửa sổ 01/2017–08/2018", "truy vấn olist_dw 28/11/2026 (scripts/p13b_pareto_bang.py)"),
    ("SP_STATE_SHARE", "38,3%", "GMV của bang SP", "cửa sổ", "như trên"),
    ("TOP3_STATE_SHARE", "63,4%", "GMV ba bang đầu (SP, RJ, MG)", "cửa sổ", "như trên"),
    ('BF_GMV_MULT', '5,2', 'lần: GMV ngày 24/11/2017 so với GMV trung bình một ngày của 29 ngày còn lại trong tháng 11/2017', '11/2017 (đơn không Failed)', 'truy vấn olist_dw 28/11/2026: 152.653,74 / 29.352,01'),
])
NUM_D = {c[0]: c for c in NUM}

# levels demoted after the first draft (2.394 s) to land in 30-35 minutes
ADJUST_NK_V = [
    "Yêu cầu phân tích: sáu chủ điểm", "Quy mô dữ liệu:", "Chất lượng dữ liệu: bản đồ nhiệt",
    "Tương quan dim–dim", "OLTP sang OLAP: bảng nguồn và bảng đích", "Data lakehouse: kiến trúc CDC",
]
ADJUST_V_L = [
    "Olist và phạm vi", "Hệ thống mới: tám", "Quy trình nghiệp vụ: Olist nối", "BPMN thu hút seller", "Điểm phân tích trên quy trình",
    "Cây yêu cầu phân tích", "Bảng KPI: 19", "Cây KPI",
    "Tần suất cập nhật", "Data taxonomy: ", "Data flow hiện trạng", "ERD OLTP: cột gạch", "OLTP sang OLAP: bảng nguồn nuôi",
    "Khám phá dữ liệu: năm khối", "Chất lượng dữ liệu: 45", "Phân bố: giá", "Phân bố theo thời gian", "Pareto seller", "Pareto thứ ba",
    "Thống kê đặc trưng bằng Excel", "Ngoại lai", "Tương quan fact–fact", "Khuynh hướng và mùa vụ: STL", "Khuynh hướng và mùa vụ: đỉnh",
    "Kiến trúc: vai trò", "Tóm tắt ETL", "ODS làm sạch", "Ví dụ: một đơn", "Before – after: sản phẩm", "Đa dạng công cụ ETL",
    "Dimension: SCD2", "Nhóm dimension", "Data model: ba loại fact", "Data mart: mỗi mart", "OLAP: slice", "Lựa chọn fact",
    "Lý thuyết: từ kho", "Lý thuyết: Parquet", "Data lakehouse: bảy dịch vụ", "Data lakehouse: CDC bằng", "Data lakehouse: time travel",
    "Data lakehouse: DB1 trên", "Thu thập dữ liệu qua API: ghép", "Thu thập dữ liệu qua API: làm giàu", "Phân tích dữ liệu API: GMV danh nghĩa",
]


# Key sentences with {CODE} placeholders for the dashboard and lesson slides (filled when the slide has no ket_luan yet)
KL = [
    ("DB1 – Dashboard: tổng quan", "GMV cửa sổ {GMV_WINDOW} BRL từ {ORDERS_WINDOW} đơn; AOV {AOV_WINDOW} BRL"),
    ("DB1 – Câu chuyện", "GMV đỉnh {GMV_NOV17} BRL tháng 11/2017 ({MOM_NOV17}); đúng hạn tụt còn {ONTIME_NOV17}; dự báo giữ quanh 0,85 triệu BRL mỗi tháng"),
    ("DB1 – Trang Sản phẩm", "{PARETO_CAT} danh mục tạo 80% GMV"),
    ("DB2 – Câu chuyện", "Hứa {PROMISED_WINDOW} ngày, giao {LEAD_DAYS_WINDOW} ngày; điểm review từ {REVIEW_EARLY} xuống {REVIEW_L7} khi trễ trên 7 ngày"),
    ("DB2 – Key Influencers", "Giao trễ làm khả năng review tiêu cực tăng {KI_TOP1}"),
    ("DB3 – Câu chuyện", "Phí vận chuyển Norte {FR_NORTE}, Nordeste {FR_NORDESTE}, Sudeste {FR_SUDESTE} giá hàng"),
    ("DB3 – Drill-through", "MA: phí {FR_MA}, giao {MA_LEAD} ngày, trễ {MA_LATE}"),
    ("DB4 – Câu chuyện", "{MQLS} MQL, {WON} deal ({MQL_WON_RATE}), {SELL_FIRST} seller có đơn; {WON_NOSALE} deal chưa bán"),
    ("Mô hình Power BI: một mô hình", "{MODEL_TABLES} bảng, {MODEL_REL} quan hệ, {MODEL_MEAS} measure có công thức"),
    ("Thống kê bộ dashboard", "{PAGES_N} trang, {VISUALS_N} visual dữ liệu, {SLICERS_N} slicer"),
    ("Bài học 1/3", "GMV {GMV_TOTAL} so với {GMV_ALLPRICE} BRL; review đúng hạn 4,21 sửa thành {REVIEW_EARLY}"),
    ("Bài học 2/3", "Silver thiếu {SILVER_MISSING} đơn; giữ {FLAGGED_ORDERS} đơn có cờ; dựng lại {REBUILD_SEC} giây"),
    ("Kết quả đạt được: kho", "{SRC_ROWS} dòng nguồn; {DIM_N} chiều và {FACT_N} fact; {MODEL_MEAS} measure; materialized view {BENCH_MV}"),
    ("ETL jobs: sáu giai đoạn", "{TESTS_DW} phép kiểm thử đạt; dựng lại {REBUILD_SEC} giây"),
    ("Hiệu năng: star schema", "Star nhanh hơn OLTP {BENCH_STAR}; tra cứu một seller {BENCH_LOOKUP}"),
    ("Data lakehouse: đối soát", "Gold khớp kho {LAKE_RECON} bảng"),
]


def apply_kl(slides):
    for sl in slides:
        if sl.get("ket_luan"):
            continue
        for key, val in KL:
            if sl["tieu_de"].startswith(key):
                sl["ket_luan"] = val
                break

def apply_adjust(slides):
    """Demote levels so the deck fits 30-35 minutes (not applied to Nguoi-4 and lesson slides)."""
    changed = 0
    for lst, new in ((ADJUST_NK_V, "V"), (ADJUST_V_L, "L")):
        for sub in lst:
            m = [s for s in slides if sub in s["tieu_de"] and not s["nguon"].startswith("slides-pptx/nop/")]
            assert m, "ADJUST no match: " + sub
            for s in m:
                s["cach"] = new
                s["giay"] = SEC[new]
                changed += 1
    return changed

# conflicts: item, values, note, chosen
LECH = [
    ("Dựng lại từ đầu (giây)", "Người 3: 396,0; slide Beamer 02b: 443; handoff có API: 500,0 (540 gồm xoá DB và nạp olist_full)",
     "443 là số trước P9 (gồm nạp olist_full và xuất 37 CSV); 396,0 là không API", "chốt 396,0 (REBUILD_SEC); Người 3 sửa slide cũ"),
    ("Số test ETL", "Beamer 02b: 142 test đạt; Người 3 và handoff: 136", "136 là kho; cộng 6 đối chiếu EDA và 20 API là 162", "chốt 136 (TESTS_DW) và 162 (TESTS_ALL)"),
    ("Số điểm phân tích", "Beamer 01a: A1 đến A11; TV1 của Người 1: A1–A10", "A11 từng là giám sát ETL, nay là bảng ở mục 3.3", "chốt A1–A10; Người 1 xác nhận"),
    ("Số dòng dim_geography", "Beamer và handoff P5/P8: 19.178; Người 3: 19.015 zip ODS; 19.010 zip có toạ độ", "19.177 dòng thật + Unknown = 19.178; 19.015 là ODS", "chốt DIM_GEO 19.178 và DIM_GEO_COORD 19.010; Người 3 xác nhận 19.015"),
    ("Số dòng dim_date", "handoff P3: 1.461/1.462; kho: 1.828 (2016–2020, thêm cột API)", "1.461 là số cũ", "chốt 1.828"),
    ("Deal chốt chưa bán", "tài liệu cũ: 462; kho: 463", "462 = 842 − 380 (380 seller tính cả đơn Failed)", "chốt 463 (đã sửa ở P13a2)"),
    ("Key Influencers: giao trễ", "ảnh cũ Người 2: ×5,38; Nhi đọc từ file tổng: ×5,56", "ảnh cũ từ bản trước của Người 2", "chốt ×5,56; Người 2 xác nhận"),
    ("Số test API", "slide cũ và handoff P9: 156; kho: 162", "156 = 136 + 20; 162 gồm thêm 6 đối chiếu EDA", "chốt 162 khi nói về dq_check; 156 chỉ khi nói kho + API"),
    ("Ngày hứa giao", "24,4 (toàn bộ) và 24,3 (cửa sổ); giao 12,6 và 12,5", "khác phạm vi", "slide ảnh dashboard dùng 24,3 và 12,5 (cửa sổ); slide kho dùng 24,4 và 12,6"),
    ("Điểm review theo mức trễ (biểu đồ Người 2)", "ảnh: khoảng 4,3 / 3,8 / 3,3 / 2,2 / 1,8; kho: 4,29 / 4,03 / 3,29 / 2,10 / 1,70", "biểu đồ cũ lấy trung bình của trung bình tháng", "chốt số kho; chụp lại ảnh sau khi Người 2 sửa"),
    ("Thẻ tooltip điểm trung bình", "ảnh Người 2: 3,08; đúng: 4,09", "trung bình đơn giản của 5 nhóm", "chốt 4,09; Người 2 sửa"),
    ("Số bảng, quan hệ, measure Power BI", "mô hình gốc 46 / 33 / 76; file tổng 47 / 35 / 99", "file tổng thêm DimState và 24 measure", "chốt số file tổng (MODEL_*)"),
    ("Chủ điểm 5 (Seller) của Người 1", "TV1 có 6 chủ điểm; khung chờ tên 3-2-6 chủ điểm 5 - seller.jpg", "chỉ thiếu hình", "Người 1 đã gửi attach/Nguoi 1/Chu diem 5.png (538 × 300 px, thấp hơn 250 ppi khi phóng); slide dùng file này"),
    ("Điểm đơn trễ và review tiêu cực (docx Người 2, mục 4)", "docx đọc từ ảnh DB2 cũ: Key Influencers 5,96×; điểm đơn trễ 2,27; review tiêu cực 14,6%; điểm theo mức trễ 4,3 / 3,8 / 3,3 / 2,2 / 1,8", "ảnh DB2 cũ, trước khi ghép file tổng", "chốt ×5,56 và 4,29 / 4,03 / 3,29 / 2,10 / 1,70; điểm đơn trễ theo EDA 1,70; Người 2 sửa docx"),
    ("Black Friday: gấp bao nhiêu lần (docx Người 2)", "gấp 7,2 lần trung bình toàn kỳ (163 đơn/ngày) và gấp 6,6 lần trung bình 23 ngày đầu tháng 11 (178 đơn/ngày)", "hai cơ sở so sánh khác nhau", "slide chọn một cơ sở: 6,6 lần so với 23 ngày đầu tháng 11, ghi rõ trên slide (BF_MULT)"),
    ("Excel ToolPak (docx Người 2, mục 3.1.5)", "docx: chưa có ảnh Excel thực chạy; thư mục ảnh có 3-1_toolpak_descriptive.png", "ảnh có thật", "đọc ảnh: 8 số (mean, median, std của price_total; mean, std của lead_days và review_score) khớp Python; slide ghi khớp"),
    ("Phạm vi thống kê giá và lead time (docx Người 2)", "bảng 3.1.2: giá trung bình 120,65, lead time 12,56 (theo dòng hàng); bảng ToolPak: giá đơn 138,22, lead time 12,43 (mẫu 5.000 đơn)", "khác grain và phạm vi", "slide ghi rõ phạm vi từng số; không trộn"),
    ("Bang MA giao trễ", "DB2.md mục 8: 17,4%; DB3 và so-lieu-chot: 17,5%", "khác phạm vi lọc (toàn bộ và cửa sổ)", "slide DB3 dùng 17,5% (MA_LATE); slide EDA không nêu số MA"),
    ("462 và 463 (docx Người 2)", "docx: deal chưa có seller trong OLTP 462/842; kho: 463 deal chốt chưa có đơn đầu", "hai đại lượng khác nhau", "giữ 462 (seller chỉ có trong CRM); thêm câu phân biệt với 463 trên slide funnel"),
    ('Black Friday: 5,2× và 6,6× (slide DB1 và EDA)', 'slide DB1 ghi 5,2 lần ngày thường (GMV 152.654 BRL so với GMV TB 29 ngày còn lại của tháng 11/2017); EDA ghi 6,6 lần (số đơn 1.176 so với TB 23 ngày đầu tháng, 178 đơn/ngày)', 'khác đại lượng (GMV và số đơn) và khác cơ sở (29 ngày còn lại và 23 ngày đầu tháng); tính lại từ olist_dw: GMV 6,07× và đơn 6,68× so với 23 ngày đầu tháng; GMV 5,20× so với 29 ngày còn lại', 'mỗi slide ghi rõ cơ sở ngay trên slide: slide DB1 dùng BF_GMV_MULT (GMV, 29 ngày còn lại), slide EDA dùng BF_MULT (đơn, 23 ngày đầu tháng)'),
    ('Review tiêu cực 14,6% (DB2) và 14,7% (toàn bộ)', 'slide DB2: 14,6% (cửa sổ 01/2017–08/2018, 98.899 review); số 14.575 review tiêu cực trong slide Phát hiện DB2 là toàn bộ dữ liệu (99.224 review, 14,69%)', 'khác phạm vi: truy vấn kho cho cửa sổ 14.479/98.899 = 14,64%; toàn bộ 14.575/99.224 = 14,69%', "14,6% khớp NEG_WINDOW (cửa sổ); slide Phát hiện ghi rõ 'toàn bộ dữ liệu' khi dùng 4.000/14.575"),
]

# ----------------------------------------------------------------------------- slides
# Each entry: cach|nguoi|muc_bc|bo_cuc|tieu_de|hinh|nguon|trang_thai|y|ket_luan
# trang_thai: du / thieu / cho_nguoi_2 / cho_anh
LONG = []
BLOCKS = []  # (phan, muc_nho, [rows])


def B(phan, muc, text):
    rows = []
    for line in text.strip().split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        while len(f) < 10:
            f.append("")
        rows.append(f)
    BLOCKS.append((phan, muc, rows))


B(0, "Mở đầu", """
L|P|1|bia|Kho dữ liệu và BI cho 99.441 đơn hàng thương mại điện tử Olist|-|00-mo-dau.tex; template giao_dien_mau slide 1|du|Chủ đề lớn, viên Nhóm 19 và Giảng viên (lấy từ template)|
L|P|1|the_thanh_vien|Thành viên và phân công|-|template giao_dien_mau slide 2; huong-dan/phan-viec/README.md|du|Năm thành viên (họ tên, MSSV từ template) và phần phụ trách theo vai|
L|P|1|muc_luc_the|Bài trình bày đi qua năm phần, từ khảo sát đến tổng kết|-|00-mo-dau.tex|du|Mục lục 5 thẻ đánh số|
V|P|1|muc_tieu|Mục tiêu: kho chạy được, bốn dashboard, một chủ đề mở rộng|-|00-mo-dau.tex; attach/muctieu.jpg|du|Hộp mục tiêu tổng quát và 5 thẻ|
V|P|1|the_so|Từ {SRC_ROWS} dòng nguồn đến {FACT_N} fact, {MART_VIEWS} view mart và 4 dashboard|-|00-mo-dau.tex|du|Bốn thẻ số lớn|Kho dùng số toàn bộ dữ liệu
""")

B(1, "2.1 Nghiệp vụ", """
L|N1|2.1|chuyen_phan|Khảo sát: nghiệp vụ, yêu cầu, dữ liệu nguồn, ERD|-|01a-nghiep-vu-yeu-cau.tex|du|Trang chuyển phần|
V|N1|2.1|gioi_thieu|Olist và phạm vi dữ liệu: hai hệ thống nguồn, {SRC_TABLES} bảng|-|TV1.docx mục 2.1.1|du|Nguồn, cách thu thập, dữ liệu công khai|
NK|N1|2.1|hinh_chu_thich|Mô hình kinh doanh: Canvas hai phía|3-2-3 BMC.jpg|TV1.docx mục 2.1.2|du|Hình BMC 9 khối, nhãn DB1–DB4 theo khối|
L|N1|2.1|bang|Liên kết mô hình kinh doanh với dashboard|-|01a; TV1.docx mục 2.1.2|du|Mỗi khối Canvas gắn câu hỏi, chỉ số, dashboard|
L|N1|2.1|bang_2cot|Hiện trạng: dữ liệu rời hai nguồn, báo cáo thủ công|-|TV1.docx mục 2.1.3|du|Bảng hạn chế|
V|N1|2.1|bang|Hệ thống mới: tám yêu cầu cải tiến|-|TV1.docx mục 2.1.4; 01a|du|Tích hợp, lịch sử, KPI, dashboard, hiệu năng, publish|
V|N1|2.1|so_do_khoi|Quy trình nghiệp vụ: Olist nối seller nhỏ với sàn lớn|-|01a-nghiep-vu-yeu-cau.tex|du|Sơ đồ hai quy trình và quan hệ|
NK|N1|2.1|bpmn|BPMN xử lý đơn hàng: bảy điểm thu thập dữ liệu|3-2-1 BPMN quy trình xử lý đơn.jpg|TV1.docx mục 2.1.5a|du|BPMN có ô A1–A6 ở dải hệ thống BI|
L|N1|2.1|bang_mo_ta_quy_trinh|Mô tả quy trình xử lý đơn: bước, dữ liệu sinh ra, KPI|-|TV1.docx mục 2.1.5a|du|Bảng 3 cột|
V|N1|2.1|bpmn|BPMN thu hút seller: từ MQL đến seller có đơn|3-2-2 BPMN quy trình thu hút seller.jpg|TV1.docx mục 2.1.5b|du|BPMN|
L|N1|2.1|bang_mo_ta_quy_trinh|Mô tả quy trình thu hút seller: bước, dữ liệu sinh ra, KPI|-|TV1.docx mục 2.1.5b|du|Bảng 3 cột|
V|N1|2.1|bang_diem_phan_tich|Điểm phân tích trên quy trình: A1 đến A10|-|TV1.docx mục 2.1.6|du|Bảng điểm phân tích: bước, dashboard, chỉ số|Số điểm: xem so-lieu lệch (A10 hay A11)
NK|N1|2.1|hinh|Cây nghiệp vụ: năm nhóm hoạt động|3-2-5 Cây nghiệp vụ.jpg|TV1.docx mục 2.1.7|du|Cây có mã điểm phân tích và dashboard|
""")

B(1, "2.2 Yêu cầu phân tích", """
NK|N1|2.2|bang_chu_diem|Yêu cầu phân tích: sáu chủ điểm, chỉ số, khía cạnh|-|TV1.docx mục 2.2.1|du|Bảng chủ điểm 3 cột|
L|N1|2.2|the_chu_diem|Chủ điểm 1 – Bán hàng: GMV, đơn, AOV|3-2-6 chủ điểm 1 - Bán hàng.jpg|TV1.docx mục 2.2.3|du|Câu hỏi, chỉ số, khía cạnh, người dùng|
L|N1|2.2|the_chu_diem|Chủ điểm 2 – Xử lý đơn: thời gian từng chặng|3-2-6 chủ điểm 2 - xử lý đơn.jpg|TV1.docx mục 2.2.3|du|như trên|
L|N1|2.2|the_chu_diem|Chủ điểm 3 – Thanh toán: cơ cấu, số kỳ trả góp|3-2-6 chủ điểm 3 - thanh toán.jpg|TV1.docx mục 2.2.3|du|như trên|
L|N1|2.2|the_chu_diem|Chủ điểm 4 – Trải nghiệm khách: review, khách quay lại|3-2-6 chủ điểm 4 - trải nghiệm khách.jpg|TV1.docx mục 2.2.3|du|như trên|
L|N1|2.2|the_chu_diem|Chủ điểm 5 – Seller: scorecard, GMV theo seller|attach/Nguoi 1/Chu diem 5.png|TV1.docx mục 2.2.3|du|như trên|
L|N1|2.2|the_chu_diem|Chủ điểm 6 – Thu hút seller: funnel MQL đến seller|3-2-6 chủ điểm 6 - thu hút seller.jpg|TV1.docx mục 2.2.3|du|như trên|
L|N1|2.2|bang|Nhu cầu theo người dùng: sáu nhóm, tần suất xem|-|TV1.docx mục 2.2.4|du|Vai trò, chỉ số, khía cạnh, tần suất|
V|N1|2.2|mindmap|Cây yêu cầu phân tích: chủ điểm, câu hỏi, chiều|3-2-6 cây yêu cầu phân tích.jpg|TV1.docx mục 2.2.2|du|Mindmap|
L|N1|2.2|bang|Yêu cầu phi chức năng: hiệu năng, nhất quán, bảo mật|-|TV1.docx mục 2.2.5|du|Bảng|
V|N1|2.2|bang|Giới hạn dữ liệu: KPI có hai con số|-|TV1.docx mục 2.2.6; huong-dan/05-nghiep-vu-nhap.md mục 13|du|GMV {GMV_TOTAL} so với {GMV_ALLPRICE} BRL; 380 so với 379 seller|Hai cách đo GMV lệch {GMV_GAP} BRL
""")

B(1, "2.3 KPI", """
V|N1|2.3|bang_kpi_nhom_mau|Bảng KPI: 19 chỉ số, mỗi chỉ số một định nghĩa DAX|-|TV1.docx mục 2.3.1|du|Cột nhóm KPI tô màu, mã KPI ngắn|
L|N1|2.3|bang|KPI bán hàng: công thức, giá trị, dashboard|-|TV1.docx mục 2.3.1|du|GMV, Orders, Items, AOV, Freight ratio, MoM, YoY|
L|N1|2.3|bang|KPI xử lý đơn: công thức, giá trị, dashboard|-|TV1.docx mục 2.3.1|du|On-time rate, Late rate, thời gian từng chặng|
L|N1|2.3|bang|KPI thanh toán và trải nghiệm khách|-|TV1.docx mục 2.3.1|du|Avg review, % negative, Repeat customer rate|
L|N1|2.3|bang|KPI seller và thu hút seller|-|TV1.docx mục 2.3.1|du|MQLs, Won deals, MQL to won rate, Seller late rate|
V|N1|2.3|cay_kpi|Cây KPI: từ GMV đến thành phần và khía cạnh|-|tự làm từ repo (powerbi/measures.md)|thieu|Sơ đồ khối cây KPI vẽ bằng shape|
L|N1|2.3|hinh|Cây phân tích DB1: quy mô, ngành, thị trường, vận hành|2-3_cay_phan_tich_DB1.png|TV1.docx mục 2.3.2; figures/|du|Cây phân tích|
L|N1|2.3|hinh|Cây phân tích DB2: chặng, đúng hạn, review, thanh toán|2-3_cay_phan_tich_DB2.png|TV1.docx mục 2.3.2; figures/|du|Cây phân tích|
L|N1|2.3|hinh|Cây phân tích DB3: địa lý, phí, khoảng cách|2-3_cay_phan_tich_DB3.png|TV1.docx mục 2.3.2; figures/|du|Cây phân tích|
L|N1|2.3|hinh|Cây phân tích DB4: funnel, kênh, seller|2-3_cay_phan_tich_DB4.png|TV1.docx mục 2.3.2; figures/|du|Cây phân tích|
""")

B(1, "2.4 Dữ liệu nguồn", """
NK|N2|2.4|the_so|Quy mô dữ liệu: {SRC_TABLES} bảng, {SRC_MB} MB, {SRC_ROWS} dòng|-|01b-du-lieu-nguon-erd.tex; handoff P0|cho_nguoi_2|Bốn thẻ số lớn; giới thiệu bộ Olist và Marketing Funnel|Nguồn là dữ liệu công khai của Olist
L|N2|2.4|bang|Quy mô chi tiết (1/2): đơn hàng, dòng hàng, thanh toán, review|-|tự làm từ repo (handoff/stats.md)|du|Dung lượng, số dòng, số cột từng bảng|
L|N2|2.4|bang|Quy mô chi tiết (2/2): khách, seller, sản phẩm, toạ độ, CRM|-|tự làm từ repo (handoff/stats.md)|du|như trên|
V|N2|2.4|bieu_do|Tần suất cập nhật: lô hằng ngày là đủ|2-4_tan_suat_cap_nhat.png|01b; figures/|cho_nguoi_2|Số bản ghi theo tháng|
L|N2|2.4|bang|Dung lượng cập nhật mới theo tháng và chu kỳ nạp đề xuất|-|tự làm từ repo (handoff P5)|du|MB phát sinh mỗi tháng|
L|N2|2.4|bang_truong|Trường dữ liệu (1/6): đơn hàng|-|tự làm từ repo (docs/DW_DESIGN.md)|du|Cột chính và ý nghĩa tiếng Việt|
L|N2|2.4|bang_truong|Trường dữ liệu (2/6): dòng hàng và thanh toán|-|tự làm từ repo|du|như trên|
L|N2|2.4|bang_truong|Trường dữ liệu (3/6): khách và seller|-|tự làm từ repo|du|như trên|
L|N2|2.4|bang_truong|Trường dữ liệu (4/6): sản phẩm và review|-|tự làm từ repo|du|như trên|
L|N2|2.4|bang_truong|Trường dữ liệu (5/6): toạ độ theo mã bưu chính|-|tự làm từ repo|du|như trên|
L|N2|2.4|bang_truong|Trường dữ liệu (6/6): CRM, MQL và deal đã chốt|-|tự làm từ repo|du|như trên|
V|N2|2.4|cay_taxonomy|Data taxonomy: {SRC_TABLES} bảng chia 4 nhóm|2-4_data_taxonomy.png|01b; attach/Nguoi 2|cho_nguoi_2|Cây phân loại dữ liệu; ví dụ mỗi nhánh|
L|N2|2.4|nhanh_taxonomy|Taxonomy: nhóm giao dịch|2-4_data_giaodich.png|attach/Nguoi 2|cho_nguoi_2|Bảng và thuộc tính trong nhánh|
L|N2|2.4|nhanh_taxonomy|Taxonomy: nhóm master|2-4_data_master.png|attach/Nguoi 2|cho_nguoi_2|như trên|
L|N2|2.4|nhanh_taxonomy|Taxonomy: nhóm tham chiếu|2-4_data_thamchieu.png|attach/Nguoi 2|cho_nguoi_2|như trên|
L|N2|2.4|nhanh_taxonomy|Taxonomy: nhóm tương tác|2-4_data_tuongtac.png|attach/Nguoi 2|cho_nguoi_2|như trên|
V|N2|2.4|so_do|Data flow hiện trạng: hai nguồn tách rời|2-4_data_flow_hien_trang.png|01b; attach/Nguoi 2|cho_nguoi_2|Mũi tên ghi thông tin, không chỉ hành động|
NK|N2|2.4|so_do|Data flow đề xuất: từ nguồn đến BI|2-4_data_flow_de_xuat.png|01b; attach/Nguoi 2|cho_nguoi_2|Hệ thống nguồn, staging, DW, mart, BI; tần suất, công cụ|
""")

B(1, "2.5 ERD OLTP", """
NK|N2|2.5|erd|ERD OLTP: chín bảng nối quanh đơn hàng|3-2-4_erd_oltp.png|01b; figures/|cho_nguoi_2|ERD tổng thể|
V|N2|2.5|erd_mapping|ERD OLTP: cột gạch chân đi sang kho|2-5_erd_oltp_gach_chan.png|01b; attach/Nguoi 2|cho_nguoi_2|Gạch chân trường, ghi chú đích fact/dim|Số cột đi sang OLAP: xem slides/99-du-phong (65 trong 71)
V|N2|2.5|so_do|OLTP sang OLAP: bảng nguồn nuôi dimension và fact|2-5_data-flow-oltp-olap 0.png|01b; attach/Nguoi 2|cho_nguoi_2|Sơ đồ tổng thể|
L|N2|2.5|bang|Bảng quan hệ khoá: cha, con, khoá, bản số|Bảng quan hệ ERD.png|attach/Nguoi 2|cho_nguoi_2|Bảng quan hệ|
""")

B(2, "3.1 Khám phá dữ liệu", """
L|N2|3.1|chuyen_phan|Phân tích và thiết kế: khám phá dữ liệu, kiến trúc, ETL, mô hình|-|02a-kham-pha.tex|du|Trang chuyển phần|
V|N2|3.1|muc_luc_nho|Khám phá dữ liệu: năm khối phân tích|-|02a-kham-pha.tex|cho_nguoi_2|Chất lượng, phân bố, đặc trưng, tương quan, mùa vụ|
NK|N2|3.1|heatmap|Chất lượng dữ liệu: bản đồ nhiệt ô rỗng theo bảng và cột|3-3-1_null_heatmap.png|handoff/data-quality.md|cho_nguoi_2|NULL có nghĩa và NULL là lỗi|
V|N2|3.1|bang|Chất lượng dữ liệu: 45 loại lỗi cần xử lý ở ODS|3-3-1_data_quality.png|02a-kham-pha.tex; handoff/data-quality.md|cho_nguoi_2|Bảng lỗi: bảng, cột, vấn đề, số dòng, cách xử lý|
L|N2|3.1|bang|Lỗi định dạng và lỗi logic: ví dụ trước và sau|-|handoff/data-quality.md|cho_nguoi_2|Khoảng trắng, mã mất số 0, ngày âm|
V|N2|3.1|bieu_do_nhan_xet|Phân bố: giá, phí vận chuyển, lead time lệch phải|3-3-1_distributions_numeric.png|02a-kham-pha.tex|cho_nguoi_2|Histogram, nhận xét|
V|N2|3.1|bieu_do_nhan_xet|Phân bố theo thời gian: 99,6% số đơn trong 01/2017–08/2018|3-3-1_orders_per_month.png|02a-kham-pha.tex|cho_nguoi_2|Cột theo tháng|
NK|N2|3.1|bieu_do_nhan_xet|Pareto danh mục: {PARETO_CAT} tạo 80% GMV|3-3-1_pareto_category.png|02a-kham-pha.tex|cho_nguoi_2|Biểu đồ Pareto|
V|N2|3.1|bieu_do_nhan_xet|Pareto seller: 540 seller tạo 80% GMV|3-3-1_pareto_seller.png|99-du-phong.tex|cho_nguoi_2|Pareto thứ hai|
V|N2|3.1|bieu_do_nhan_xet|Pareto thứ ba: nhóm bang hoặc khách tạo 80% GMV|-|tự làm từ kho|thieu|Pareto thứ ba cho đủ yêu cầu từ ba trở lên|Chưa có: [__] Người 2 hoặc tự làm từ kho
L|N2|3.1|bang|Thống kê đặc trưng (Python): mean, median, độ lệch, độ nhọn|-|02a-kham-pha.tex|cho_nguoi_2|Bảng|
V|N2|3.1|anh_cong_cu|Thống kê đặc trưng bằng Excel ToolPak: đối chiếu Python|3-1_toolpak_descriptive.png|attach/Nguoi 2|cho_nguoi_2|Ảnh Excel|
V|N2|3.1|bieu_do_nhan_xet|Ngoại lai: IQR và Isolation Forest|3-1_outliers_boxplot.png|02a-kham-pha.tex|cho_nguoi_2|Boxplot|
V|N2|3.1|bang|Tương quan: chọn phương pháp theo loại biến|-|02a-kham-pha.tex; handoff P12c|cho_nguoi_2|Bảng 3 dòng: số–số Spearman, phân loại–phân loại χ², V, U|Dùng Spearman, không Pearson
V|N2|3.1|bieu_do_nhan_xet|Tương quan fact–fact: khoảng cách, phí, lead time|3-5-2_distance_vs_freight.png|02a-kham-pha.tex; handoff/geo-distance.md|cho_nguoi_2|Scatter|
V|N2|3.1|bieu_do_nhan_xet|Tương quan dim–fact: giao trễ kéo điểm review từ {REVIEW_EARLY} xuống {REVIEW_L7}|3-3-1_delay_vs_review.png|02a-kham-pha.tex|cho_nguoi_2|Cột điểm theo mức trễ|
L|N2|3.1|bieu_do_nhan_xet|Tương quan dim–fact: vùng và tỷ lệ trễ|3-3-1_late_rate_by_state.png|02a-kham-pha.tex|cho_nguoi_2|Cột theo bang|
NK|N2|3.1|heatmap|Tương quan dim–dim: Cramér's V 0,40, Theil's U có chiều|3-1_cramer_v_heatmap_p.png|02a-kham-pha.tex|cho_nguoi_2|Heatmap kèm dấu *|
L|N2|3.1|bieu_do_nhan_xet|Tương quan: funnel và bán hàng giao nhau một phần|3-3-1_funnel_seller_overlap.png|02a-kham-pha.tex|cho_nguoi_2|Venn|
V|N2|3.1|bieu_do_nhan_xet|Khuynh hướng và mùa vụ: STL số đơn theo ngày|3-1_stl_daily.png|02a-kham-pha.tex|cho_nguoi_2|Phân rã STL (R hoặc Python)|
V|N2|3.1|bieu_do_nhan_xet|Khuynh hướng và mùa vụ: đỉnh Black Friday {BF_DAY} BRL một ngày|3-1_black_friday.png|02a-kham-pha.tex|cho_nguoi_2|Biểu đồ ngày|
NK|N2|3.1|bang|Kết luận khám phá: sáu quyết định thiết kế|-|02a-kham-pha.tex|cho_nguoi_2|Bảng: lỗi cần xử lý, chiều làm slicer, định hướng ETL|
""")

B(2, "3.2 Kiến trúc", """
L|N3|3.2|chuyen_phan|Kiến trúc, ETL, dimension và mô hình dữ liệu|-|02b-kien-truc-etl-model.tex|du|Trang chuyển phần|
NK|N3|3.2|kien_truc|Kiến trúc: sáu tầng, thành phần, công nghệ, số dòng|3-2_kien_truc_cac_lop.png|N3 slide 1|du|Hình kiến trúc có logo công nghệ và tên fact, dim, mart, dashboard|Kiến trúc gồm 10 chiều, {FACT_N} fact, {MART_VIEWS} view mart
V|N3|3.2|bang|Kiến trúc: vai trò từng lớp|-|N3 slide 2|du|Bảng lớp, vai trò, số dòng|
V|N3|3.2|bang_cong_nghe|Kiến trúc: bốn công nghệ, chạy trên một laptop|3-2_cong_nghe.png|N3 slide 3|du|Tầng, công cụ, lý do chọn; logo|
L|N3|3.2|so_do|Tầng staging: giữ nguyên dữ liệu gốc, gắn mã lô|-|tự làm từ repo (handoff/2026-11-14-P8-layers.md)|du|Danh sách bảng staging|
""")

B(2, "3.3 ETL", """
V|N3|3.3|bang|Tóm tắt ETL: một lệnh chạy các bước và ghi nhật ký|-|N3 slide 4|du|Bảng bước, nội dung, công cụ|
V|N3|3.3|bang|ODS làm sạch 18 bảng, {ODS_ROWS} dòng; lỗi xử lý ba cách|-|N3 slide 5|du|Bảng quy tắc biến đổi|
NK|N3|3.3|pipeline|ETL jobs: sáu giai đoạn, {TESTS_DW} phép kiểm thử đạt|3-3_etl_jobs.png|N3 slide 6|du|Pipeline: staging, ODS, dim, fact, mart, kiểm thử|Số test: xem so-lieu lệch (136 hay 142)
V|N3|3.3|vi_du|Ví dụ: một đơn đi qua các lớp|-|N3 slide 6b|du|Một đơn từ nguồn đến fact|
L|N3|3.3|bang|ETL jobs: làm giàu khoảng cách haversine|-|N3 slide 7|du|Công thức haversine bằng SQL|
V|N3|3.3|before_after|Before – after: bảng đơn hàng|3-3_before_after_don_hang.png|N3 slide 8|du|Ảnh trước và sau có shape khoanh|
V|N3|3.3|before_after|Before – after: 1.000.163 điểm toạ độ thành {DIM_GEO_COORD} zip|3-4-3_before_after_geolocation.png|N3 slide 9|du|Ảnh trước và sau|Số zip: xem so-lieu lệch
V|N3|3.3|before_after|Before – after: sản phẩm, seller, MQL và deal|3-4-3_before_after_products.png|02b; 99-du-phong|du|Bốn bảng before–after (cần ít nhất 4 bảng)|
NK|N3|3.3|so_do|OLTP sang OLAP: bảng nguồn và bảng đích|2-5_data_flow_oltp_olap.png|N3 slide 10|du|Sơ đồ tổng thể|
L|N3|3.3|bang_mapping|OLTP sang OLAP: mỗi bảng đích lấy từ đâu|-|N3 slide 10b; docs/mapping.csv|du|Bảng mapping 2 cột|
V|N3|3.3|bang|Đa dạng công cụ ETL: SQL, Python, Power Query|3-3_power_query_before_after.png|N3 slide 11|du|Ba công cụ, ảnh Applied Steps|
L|N3|3.3|bang|Đối soát số dòng: nguồn = staging = ODS + loại|-|N3 slide 12|du|Bảng theo bảng|
V|N3|3.3|bieu_do|Nạp tăng dần: {INCR_BATCHES} đợt, {INCR_NEW} bản ghi mới, trùng nạp đầy đủ|-|N3 slide 13|du|Bảng các đợt; 16/16 bảng khớp|
L|N3|3.3|bang|Kiểm thử ETL: {TESTS_DW} phép đạt, cộng 6 phép đối chiếu|-|N3 slide 14|du|Bảng nhóm test|
V|N3|3.3|bang|Dựng lại từ đầu: {REBUILD_SEC} giây, kết quả giống hệt|-|N3 slide 15|du|Bảng các bước|Số cũ 443: xem so-lieu lệch
""")

B(2, "3.4 Dimension", """
L|N3|3.4|bang|Số dòng mỗi dimension: từ 6 đến 96.339|-|N3 slide 16|du|Bảng 10 dim|
V|N3|3.4|bang|Nhóm dimension: sáu nhóm theo vai trò|-|N3 slide 17|du|Bảng nhóm|
NK|N3|3.4|chieu_khai_niem|Hệ thống chiều khái niệm: 10 chiều trên một hình|3-4_he_thong_chieu.png|N3 slide 18|du|Hình tổng có phân cấp|
V|N3|3.4|bang|Chiều khái niệm: phân cấp mang theo cấp trên, số giá trị mỗi cấp|3-4_phan_cap.png|N3 slide 19|du|Số giá trị từng cấp|
V|N3|3.4|bang|Dimension: SCD2 địa chỉ khách, 96.339 dòng|-|N3 slide 20|du|Ví dụ khách đổi zip|
L|N3|3.4|bang|Thuộc tính dẫn xuất và quy tắc: nhóm do nhóm tạo|-|tự làm từ repo (docs/DW_DESIGN.md)|thieu|Nguồn, quy tắc, ví dụ|
L|N3|3.4|bang|dim_date: {DIM_DATE} ngày, cách sinh và thuộc tính|-|tự làm từ repo (sql/40_dw)|thieu|Bảng thuộc tính và code|
""")

B(2, "3.5 Data model OLAP", """
V|N3|3.5|bang|Lựa chọn fact: các fact có thể có và lý do chọn sáu fact|-|tự làm từ repo (docs/DW_DESIGN.md)|thieu|Bảng lựa chọn|
NK|N3|3.5|bus_matrix|Data model logic: bus matrix sáu fact|3-3-4_constellation_sl.png|N3 slide 21|du|Fact một màu, dim một màu, shape nhóm vùng|
V|N3|3.5|erd|Data model logic: constellation bốn mart|3-3-4_constellation_a.png|N3 slide 22|du|Sơ đồ|
V|N3|3.5|erd|Data model vật lý: sinh từ cơ sở dữ liệu|3-5_data_model_vat_ly.png|N3 slide 23|du|ERD vật lý|
L|N3|3.5|erd|Mô hình lớp ODS: 18 bảng|3-5_data_model_ods.png|N3 slide 23b|du|Sơ đồ|
L|N3|3.5|erd|Data model vật lý: khoá chính, khoá ngoại, index từng fact|3-3-4_erd_dw_fact_order_item.png|N3 slide 24|du|Một hình mỗi fact|
V|N3|3.5|bang|Data model: ba loại fact của Kimball|-|N3 slide 25|du|Bảng 3 loại|
V|N3|3.5|bang|Data mart: mỗi mart một nhóm câu hỏi|3-5_data_mart.png|N3 slide 26|du|Sơ đồ|
V|N3|3.5|bang_so_lieu|OLAP: roll-up và drill-down trên GMV theo quý|-|N3 slide 27|du|Bảng roll-up|
V|N3|3.5|bang_so_lieu|OLAP: slice, dice và pivot|-|N3 slide 28|du|Bảng pivot|
NK|N3|3.5|bieu_do|Hiệu năng: star schema nhanh hơn OLTP {BENCH_STAR}, tra cứu {BENCH_LOOKUP}|3-5-1_benchmark.png|N3 slide 29; handoff/benchmark.md|du|Biểu đồ cột 5 truy vấn|Materialized view nhanh hơn {BENCH_MV}
L|N3|3.5|bieu_do|Thời gian nạp dữ liệu: lô đầu và 11 đợt tăng dần|-|handoff/2026-11-19-etl-loi-va-api.md|thieu|Biểu đồ cột thời gian nạp|
""")

B(3, "4.1 Tổng quan và nguyên tắc", "")  # filled from Nguoi-4 files (parsed)
B(4, "5.1 Data lakehouse", """
L|P|5.1|chuyen_phan|Chủ đề mở rộng: lakehouse và thu thập dữ liệu từ API|-|04-mo-rong.tex|du|Thuộc danh sách của thầy: giải pháp lưu trữ, thu thập dữ liệu|
V|P|5.1|ly_thuyet|Lý thuyết: từ kho dữ liệu đến data lake và lakehouse|-|handoff/2026-11-19-P10-lakehouse.md|thieu|DW, data lake, lakehouse|Viết ở bước 2 từ handoff P10
V|P|5.1|ly_thuyet|Lý thuyết: Parquet, Iceberg và kiến trúc Bronze, Silver, Gold|-|handoff/2026-11-19-P10-lakehouse.md|thieu|Định dạng, bảng, tầng|Viết ở bước 2
V|P|5.1|bang_so_sanh|So sánh kho PostgreSQL và lakehouse theo sáu tiêu chí|-|handoff P10|thieu|Bảng từ 6 tiêu chí|Viết ở bước 2
NK|P|5.1|kien_truc|Data lakehouse: kiến trúc CDC, Bronze, Silver, Gold|5-1_kien_truc_lakehouse_sl.png|04-mo-rong.tex|du|Sơ đồ khối|
V|P|5.1|bang|Data lakehouse: bảy dịch vụ trong 4 GB RAM|5-1_minio_console_tc.png|04-mo-rong.tex|du|Bảng dịch vụ|
V|P|5.1|bang|Data lakehouse: CDC bằng Debezium, {LAKE_SNAPSHOT} dòng snapshot|-|04-mo-rong.tex|du|Bảng|
L|P|5.1|bang|Data lakehouse: Silver bằng nguồn ở 10/10 bảng|-|04-mo-rong.tex|du|Bảng đối soát|
V|P|5.1|bang|Data lakehouse: Gold bằng dbt, 20 model trong 70 giây|5-1_dbt_lineage_fact_tc.png|04-mo-rong.tex|du|Lineage|
V|P|5.1|bieu_do|Data lakehouse: đối soát Gold với kho, {LAKE_RECON} bảng|5-1_reconcile_tc.png|04-mo-rong.tex|du|Bảng đối soát|
V|P|5.1|bai_hoc|Bài học lakehouse: Silver thiếu {SILVER_MISSING} đơn mà log không báo|-|04-mo-rong.tex; bai-hoc B1|du|Vấn đề, số, cách xử lý|
V|P|5.1|bang|Data lakehouse: time travel và rollback|-|04-mo-rong.tex|du|Bảng thử nghiệm|
V|P|5.1|anh_chup|Data lakehouse: DB1 trên Superset|5-1_superset_db1_tc.png|04-mo-rong.tex|du|Ảnh chụp|
V|P|5.1|bang_so_sanh|Data lakehouse: tổng kết, cùng số liệu với kho|-|04-mo-rong.tex|du|Đánh giá, khi nào nên dùng|
""")
B(4, "5.2 Thu thập dữ liệu từ API", """
V|P|5.2|ly_thuyet|Lý thuyết: thu thập dữ liệu qua API công khai và landing zone|-|handoff/2026-11-18-P9-api.md|thieu|REST, thử lại, landing zone, staging|Viết ở bước 2 từ handoff P9
V|P|5.2|bang|Thu thập dữ liệu qua API: năm câu hỏi cần dữ liệu ngoài|5-2_kien_truc_api_sl.png|04-mo-rong.tex|du|Bốn nguồn: IBGE, Banco Central, BrasilAPI, Open-Meteo|
V|P|5.2|bieu_do|Thu thập dữ liệu qua API: ghép đô thị bốn tầng|5-2_ty_le_khop_theo_tang_sl.png|04-mo-rong.tex|du|Tỉ lệ ghép|
V|P|5.2|bang|Thu thập dữ liệu qua API: làm giàu kho, {TESTS_ALL} phép kiểm thử|-|04-mo-rong.tex|du|Bảng|Số test: xem so-lieu lệch (156 hay 162)
V|P|5.2|bieu_do_nhan_xet|Phân tích dữ liệu API: GMV trên 1.000 dân theo bang|5-2_gmv_dau_nguoi_theo_bang_sl.png|04-mo-rong.tex|du|Biểu đồ cột|
V|P|5.2|bieu_do_nhan_xet|Phân tích dữ liệu API: GMV danh nghĩa, thực và USD|5-2_danh_nghia_so_voi_thuc_sl.png|04-mo-rong.tex|du|Biểu đồ đường|
NK|P|5.2|anh_dashboard|Dashboard D8: thị trường Brazil từ dữ liệu API|anh-dashboard/4_D8_mot_trang.png|04-mo-rong.tex; huong-dan/dashboards/D8.md|cho_anh|Ảnh cả trang D8|
L|P|5.2|bang|Hướng mở rộng: AI trong Power BI đã dùng, Copilot, khai phá|-|04-mo-rong.tex|du|Bảng|
""")

B(5, "6 Tổng kết", """
NK|P|6|bang_doi_chieu|Đối chiếu với yêu cầu của thầy: đủ các mục trong barem|-|attach/chamdiem.jpg; huong-dan-lam-slide.md mục 6|thieu|Bảng có/thiếu theo từng mục barem, kèm số slide|Làm ở bước 3
V|P|6|bang|Hạn chế và hướng phát triển|-|05-tong-ket.tex|du|Hai cột hạn chế và hướng|
L|P|6|cam_on|Cảm ơn quý thầy cô và các bạn đã lắng nghe|-|05-tong-ket.tex|du|Hỏi đáp|
""")

# rows appended later (parsed): demo
DEMO = dict(cach="DEMO", nguoi="N4", muc_bc="4.1", bo_cuc="demo", tieu_de="Demo trực tiếp trên dashboard đã publish", hinh="-",
            nguon="slides-pptx/nop/Nguoi-4/08-publish-checklist.md", trang_thai="thieu", y="Khoảng 2 phút; DB1 đến DB4 theo 09-ghi-chu-nguoi-noi.md",
            ket_luan="", giay=120)

# ----------------------------------------------------------------------------- parsing helpers


def tex_titles(path):
    out = []
    for l in open(path, encoding="utf-8"):
        m = re.match(BACKSLASH * 2 + r"begin\{frame\}(?:\[[^\]]*\])?\{(.*)\}\s*$", l.rstrip())
        if m:
            t = m.group(1)
            t = re.sub(BACKSLASH * 2 + r"texttt\{([^}]*)\}", r"\1", t)
            for a, b in (("\\_", "_"), ("\\%", "%"), ("\\&", "&"), ("$\\rightarrow$", "→"), ("\\textendash{}", "–")):
                t = t.replace(a, b)
            out.append(t)
    return out


def md_rows(path):
    block = open(path, encoding="utf-8").read().split("## Slide đề xuất")[1].split("\n---")[0]
    rows = []
    for l in block.splitlines():
        m = re.match(r"^\| (\d+) \| (.+?) \| (Nói kỹ|Vừa|Lướt) \| (.*?) \| (.*?) \|\s*$", l)
        if m:
            rows.append((int(m.group(1)), m.group(2), CACH_REV[m.group(3)], m.group(4), m.group(5)))
    return rows


def guess_layout(t):
    t = t.lower()
    for k, v in (("dax", "hop_code_dax"), ("câu chuyện", "cau_chuyen_dashboard"), ("phát hiện và quyết định", "phat_hien_khuyen_nghi"),
                 ("phát hiện", "phat_hien_khuyen_nghi"), ("key influencers", "anh_dashboard"), ("drill-through", "anh_dashboard"),
                 ("dashboard:", "anh_dashboard"), ("tooltip", "anh_dashboard"), ("thư viện measure", "bang"), ("checklist", "bang_checklist"),
                 ("qr", "qr_link"), ("publish to web", "buoc_danh_so"), ("slice và dice", "anh_dashboard"), ("roll-up", "anh_dashboard"),
                 ("đi sâu (1/4)", "di_sau_1"), ("đi sâu (2/4)", "di_sau_2"), ("đi sâu (3/4)", "di_sau_3_o_mui_ten"),
                 ("đi sâu (4/4)", "di_sau_4_bang"), ("bốn dashboard", "ban_do_bo_dashboard"), ("thống kê bộ dashboard", "bang_thong_ke"),
                 ("mô hình power bi: một", "anh_model_view"), ("khuôn trang", "so_do_khuon_trang"), ("nguyên tắc thiết kế: màu", "the_so"),
                 ("usERELATIONSHIP".lower(), "hop_code_dax"), ("trang sản phẩm", "anh_dashboard")):
        if k in t:
            return v
    return "bang"


FILES4 = [
    ("01-tong-quan-dashboard.md", "N4", "4.1"), ("02-DB1.md", "N4", "4.1.1"), ("03-DB2.md", "N4", "4.1.2"),
    ("04-DB3.md", "N4", "4.1.3"), ("05-DB4.md", "N4", "4.1.4"), ("06-olap-di-sau.md", "N4", "4.1.6"),
    ("07-dax-canh-bao-measure.md", "N4", "4.1.5"), ("08-publish-checklist.md", "N4", "4.1.7"),
]
MUC3 = {"01": "4.1 Tổng quan và nguyên tắc", "02": "4.1.1 DB1 Tổng quan và doanh thu", "03": "4.1.2 DB2 Giao hàng và trải nghiệm khách",
        "04": "4.1.3 DB3 Địa lý và phí vận chuyển", "05": "4.1.4 DB4 Thu hút và hiệu quả seller", "06": "4.1.5 OLAP và phân tích đi sâu",
        "07": "4.1.6 DAX cảnh báo và thư viện measure", "08": "4.1.7 Publish và checklist"}


def build_slides():
    slides = []
    cnt = defaultdict(int)

    def add(phan, muc, cach, nguoi, muc_bc, bo_cuc, tieu, hinh, nguon, tt, y, kl, extra=None):
        cnt[phan] += 1
        sid = "s%d-%02d" % (phan, cnt[phan])
        d = OrderedDict(id=sid, phan=phan, muc_nho=muc, tieu_de=tieu, bo_cuc=bo_cuc, y=y, hinh=hinh, ket_luan=kl, ghi_chu="",
                        nguoi=nguoi, cach=cach, giay=SEC.get(cach, 0), muc_bc=muc_bc, nguon=nguon, trang_thai=tt)
        if extra:
            d.update(extra)
        slides.append(d)
        return d

    for phan, muc, rows in BLOCKS:
        if phan == 3:
            continue
        for f in rows:
            cach, nguoi, mbc, bo, tieu, hinh, nguon, tt, y, kl = f[:10]
            assert cach in SEC, f
            LONG.append(tieu)
            add(phan, muc, cach, nguoi, mbc, bo, tieu, hinh, nguon, tt, y, kl)
        if phan == 2 and muc == "3.5 Data model OLAP":
            pass

    # phan 3 from Nguoi-4 files (insert before phan-4 numbering is fine: ids by phan)
    p3 = []
    for fn, who, mbc in FILES4:
        key = fn[:2]
        for n, title, cach, hinh, nguon in md_rows(NOP4 / fn):
            assert len(title) <= 65, (fn, len(title), title)
            tt = "du"
            if re.search(r"`4_[A-Za-z0-9_]+\.png`", hinh):
                tt = "cho_anh"
            if fn.startswith("03"):
                tt = "cho_nguoi_2"
            if fn.startswith("08") and n == 2:
                tt = "thieu"
            if "tự làm" in hinh and False:
                tt = "du"
            names = re.findall(r"`(4_[A-Za-z0-9_]+\.png)`", hinh)
            hh = ", ".join("anh-dashboard/" + x for x in names) if names else "-"
            if names and fn.startswith("03") and n == 6:
                hh = "anh-dashboard/4_DB2_tooltips_muc_tre.png"
            ghi = ""
            if fn.startswith("08") and n == 2:
                ghi = "Link Publish to web và ảnh QR: [__] Phú"
            if fn.startswith("06") and n == 6:
                ghi = "Nguyên nhân MA giao chậm 02/2018: [__] Người 3 (không đoán)"
            nguon_out = "slides-pptx/nop/Nguoi-4/" + fn + " (slide %d); số: %s" % (n, nguon)
            p3.append(dict(muc=MUC3[key], cach=cach, nguoi=who, mbc=mbc, bo=guess_layout(title), tieu=title, hinh=hh, nguon=nguon_out, tt=tt,
                           y=hinh, kl="", ghi=ghi))
    # Add the demo slide after the checklist
    for d in p3:
        s = add(3, d["muc"], d["cach"], d["nguoi"], d["mbc"], d["bo"], d["tieu"], d["hinh"], d["nguon"], d["tt"], d["y"], d["kl"])
        s["ghi_chu"] = d["ghi"]
    add(3, MUC3["08"], "DEMO", "N4", "4.1.7", "demo", DEMO["tieu_de"], "-", DEMO["nguon"], "thieu", DEMO["y"], DEMO["ket_luan"], extra=dict(giay=120))
    slides[-1]["ghi_chu"] = "Link Publish to web và mã QR nằm ở slide Publish và QR."

    # phan 5 additions: bài học (P14) placed before 'Hạn chế'
    bh_rows = []
    block = open(BH / "bai-hoc-slide.md", encoding="utf-8").read().split("\n## Slide 1")[0]
    for l in block.splitlines():
        m = re.match(r"^\| (\d) \| (.+?) \| (.+?) \| (Nói kỹ|Vừa|Lướt) \| (.*?) \|\s*$", l)
        if m:
            bh_rows.append((int(m.group(1)), m.group(2), m.group(3), CACH_REV[m.group(4)], m.group(5)))
    assert len(bh_rows) == 5, bh_rows
    ins = []
    for n, title, layout, cach, ids in bh_rows:
        assert len(title) <= 65, title
        bo = {1: "bai_hoc_dong_danh_so", 2: "bai_hoc_dong_danh_so", 3: "bai_hoc_dong_danh_so", 4: "the_so_ket_qua", 5: "nam_mang_kien_thuc"}[n]
        tt = "du"
        ghi = ""
        if n == 3:
            tt = "thieu"
            ghi = "Dòng 3 (làm việc nhóm): [__] chờ nhóm bổ sung, xem mau-gop-y.md"
        ins.append(dict(cach=cach, tieu=title, bo=bo, tt=tt, ghi=ghi, ids=ids, n=n))
    # insert after 'Đối chiếu' (first phan-5 slide)
    p5 = [s for s in slides if s["phan"] == 5]
    others = [s for s in slides if s["phan"] != 5]
    first = p5[0]
    rest = p5[1:]
    new_p5 = [first]
    for d in ins:
        new_p5.append(OrderedDict(id="", phan=5, muc_nho="6 Tổng kết", tieu_de=d["tieu"], bo_cuc=d["bo"], y="Bài học theo khuôn vấn đề, con số, cách xử lý",
                                  hinh="-", ket_luan="", ghi_chu=d["ghi"], nguoi="N4", cach=CACH[d["cach"]] and d["cach"], giay=SEC[d["cach"]],
                                  muc_bc="6", nguon="slides-pptx/nop/bai-hoc/bai-hoc-slide.md (slide %d); bài: %s" % (d["n"], d["ids"]),
                                  trang_thai=d["tt"]))
    new_p5.extend(rest)
    slides = others + new_p5
    # re-number ids per phan
    cnt = defaultdict(int)
    for s in slides:
        cnt[s["phan"]] += 1
        s["id"] = "s%d-%02d" % (s["phan"], cnt[s["phan"]])
    return slides


def build_appendix():
    out = []
    ts = tex_titles(ROOT / "slides" / "sections" / "99-du-phong.tex")
    rules = [(("lakehouse", "iceberg", "spark", "dbt", "api", "minio", "debezium", "kafka", "hạ tầng", "dung sai", "thông lượng", "ram đỉnh", "kiểm thử ba lớp",
               "haversine", "landing", "collector", "staging giữ", "ngày lễ", "mưa", "ghép luỹ kế", "ngưỡng fuzzy", "đủ 27 bang", "phát lại", "lineage", "20 phép"), "P"),
             (("quy trình nghiệp vụ", "yêu cầu theo chủ điểm", "mô hình kinh doanh", "bi: từ kho"), "N1"),
             (("quy mô dữ liệu", "tần suất cập nhật", "erd oltp", "chất lượng dữ liệu", "phân bố", "thống kê đặc trưng", "tương quan", "khuynh hướng", "pareto"), "N2"),
             (("fact", "scd2", "rolap", "molap", "hiệu năng", "etl", "olap", "nạp tăng dần", "dòng mồ côi", "before", "dimension", "data model", "kiến trúc",
               "nhật ký", "giám sát", "kimball", "mô hình chiều", "geolocation", "gmv khác", "chọn grain"), "N3"),
             (("đúng hạn", "ngày hứa"), "N2")]
    for i, t in enumerate(ts, 1):
        low = t.lower()
        who = "P"
        for keys, w in rules:
            if any(k in low for k in keys):
                who = w
                break
        out.append(OrderedDict(id="pl-%03d" % i, phan=9, muc_nho="Phụ lục", tieu_de=t, bo_cuc="phu_luc", y="", hinh="-", ket_luan="", ghi_chu="",
                               nguoi=who, cach="L", giay=0, muc_bc="", nguon="slides/sections/99-du-phong.tex (frame %d)" % i, trang_thai="du", phu_luc=True))
    return out


# ----------------------------------------------------------------------------- image resolution
def find_img(name):
    if not name or name == "-":
        return None
    n = name.split("/")[-1]
    cands = [ROOT / "attach" / "Nguoi 1" / n, ROOT / "attach" / "Nguoi 2" / "ảnh" / n,
             ROOT / "attach" / "Nguoi 3" / "goi-cho-Phu-nguoi3" / "hinh" / n, ROOT / "figures" / "slide" / n, ROOT / "figures" / n,
             OUT / "anh-dashboard" / n]
    for c in cands:
        if c.exists():
            return c
    # N1 jpg alt names (cây yêu cầu etc.)
    for c in (ROOT / "attach" / "Nguoi 1").glob("*"):
        if c.name == n:
            return c
    return None


def resolve_images(slides):
    missing = []
    for s in slides:
        h = s["hinh"]
        if h in ("", "-"):
            continue
        if h.startswith("anh-dashboard/") or ", anh-dashboard/" in h:
            s["hinh_co"] = False
            continue
        p = find_img(h)
        if p is None:
            s["hinh"] = "[__] " + h
            s["hinh_co"] = False
            missing.append((s["id"], h))
            if s["trang_thai"] == "du":
                s["trang_thai"] = "thieu"
        else:
            s["hinh"] = str(p.relative_to(ROOT)).replace("\\", "/")
            s["hinh_co"] = True
    return missing


NUM_RE = re.compile(r"\{([A-Z0-9_]+)\}")


def check_codes(slides):
    bad = []
    for s in slides:
        for k in ("tieu_de", "y", "ket_luan", "ghi_chu"):
            for c in NUM_RE.findall(str(s.get(k, ""))):
                if c not in NUM_D:
                    bad.append((s["id"], c))
    return bad


def resolve(text):
    return NUM_RE.sub(lambda m: NUM_D[m.group(1)][1] if m.group(1) in NUM_D else m.group(0), str(text))


# ----------------------------------------------------------------------------- outputs
HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="6F55A8")


def write_sheet(ws, header, rows, widths=None):
    ws.append(header)
    for c in ws[1]:
        c.font = HEAD
        c.fill = FILL
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for r in rows:
        ws.append(list(r))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"



def rng(ids):
    """Compact list of slide ids."""
    return ", ".join(ids) if len(ids) <= 6 else "%s … %s (%d slide)" % (ids[0], ids[-1], len(ids))


def build_ghep(slides, app, miss):
    by = lambda pred: [s["id"] for s in slides if pred(s)]
    L_ = []
    A = L_.append
    A("# Ghép bài: file thành viên và nguồn → slide (P13 bước 1)")
    A("")
    A("Sinh bởi `scripts/p13_khung.py` từ `khung.yaml`. Mỗi dòng cho biết nội dung đi vào những slide nào. Phụ lục không tính giờ.")
    A("")
    A("## 1. File thành viên → slide")
    A("")
    A("| File | Nội dung | Slide (id) | Số slide | Ghi chú |")
    A("| --- | --- | --- | ---: | --- |")
    rows = [
        ("`attach/Nguoi 1/TV1.docx`", "2.1 khảo sát, 2.2 yêu cầu, 2.3 KPI và cây phân tích", by(lambda s: "TV1.docx" in s["nguon"]),
         "Dùng ảnh rời `3-2-*` thay ảnh nhúng. Thiếu hình chủ điểm 5 (Seller)"),
        ("`attach/Nguoi 1/3-2-*.jpg` (10 ảnh)", "BMC, 2 BPMN, cây nghiệp vụ, 5 chủ điểm, cây yêu cầu", by(lambda s: "attach/Nguoi 1" in s["hinh"]),
         "Ảnh chủ điểm 5 chưa có"),
        ("`attach/Nguoi 2/ảnh/` (13 ảnh không phải DB2)", "taxonomy 4 nhánh, data flow, ERD gạch chân, OLTP → OLAP, ToolPak", by(lambda s: "attach/Nguoi 2" in s["hinh"] or "attach/Nguoi 2" in s["nguon"]),
         "Nội dung chữ của Người 2 chưa có: các slide này `cho_nguoi_2`"),
        ("`attach/Nguoi 3/.../DAN-Y-SLIDE-NGUOI-3.md` (S1–S29)", "kiến trúc, ETL, dimension, data model, OLAP, hiệu năng", by(lambda s: "N3 slide" in s["nguon"]),
         "S30–S35 (DB3) nằm ở nhóm dưới"),
        ("`attach/Nguoi 3/.../DAN-Y-SLIDE-NGUOI-3.md` (S30–S35) và `GUI-NGUOI-4.md`", "DB3: tình huống, trang chính, drill-through, kỹ thuật, phát hiện, quyết định", by(lambda s: "04-DB3.md" in s["nguon"]),
         "Số DB3 đã đối chiếu kho ở P13a; gộp S33 (kỹ thuật theo barem) vào checklist"),
        ("`slides-pptx/nop/Nguoi-4/01…09`", "tổng quan dashboard, DB1–DB4, OLAP, đi sâu, DAX, publish, checklist, lời nói", by(lambda s: s["nguon"].startswith("slides-pptx/nop/Nguoi-4")),
         "P13b: Nhi chốt người nói toàn bộ phần dashboard (DB1–DB4) là Người 4, khớp `09-ghi-chu-nguoi-noi.md`"),
        ("`slides-pptx/nop/bai-hoc/`", "5 slide: 3 bài học, kết quả, kiến thức", by(lambda s: s["nguon"].startswith("slides-pptx/nop/bai-hoc")), "Dòng 3 của bài học 3/3 chờ nhóm"),
        ("`slides/sections/00-mo-dau.tex`, `04-mo-rong.tex`, `05-tong-ket.tex` (Phú)", "mở đầu, lakehouse, API và D8, tổng kết",
         by(lambda s: s["nguoi"] == "P" and s["phan"] in (0, 4, 5)), "Thêm slide lý thuyết lakehouse và API (chưa có trong Beamer)"),
        ("`slides/sections/02a-kham-pha.tex` (bổ trợ cho Người 2)", "khám phá dữ liệu, tương quan, mùa vụ", by(lambda s: "02a-kham-pha" in s["nguon"]), "Dùng thay phần chữ của Người 2 cho tới khi có bài"),
        ("`slides/sections/01b-du-lieu-nguon-erd.tex`", "dữ liệu nguồn, taxonomy, data flow, ERD", by(lambda s: "01b" in s["nguon"]), "Bổ trợ cho Người 2"),
        ("`slides/sections/99-du-phong.tex`", "100 frame dự phòng", [a["id"] for a in app], "Toàn bộ vào phụ lục, cách Lướt, không tính giờ"),
    ]
    for f, nd, ids, note in rows:
        A("| %s | %s | %s | %d | %s |" % (f, nd, rng(ids) if ids else "-", len(ids), note))
    A("")
    A("## 2. Nội dung không vào slide chính, và lý do")
    A("")
    A("| Nội dung | Lý do | Đi đâu |")
    A("| --- | --- | --- |")
    for r in [
        ("`BAO-CAO-NGUOI-3.docx` và `.md`", "văn xuôi cho báo cáo, quá dài cho slide", "báo cáo giai đoạn 2"),
        ("`attach/Nguoi 3/.../hinh/bao-cao/`, `drawio/`", "khổ báo cáo; P13 chỉ dùng `hinh/` và `drawio/slide/`", "không dùng"),
        ("Ảnh DB trong `attach/Nguoi 2/ảnh/` (`4_DB2_*`) và ảnh trong `TV1.docx`, `slides/`, `figures/human_takes/`", "P13 quy định chụp lại toàn bộ ảnh dashboard từ file tổng", "không dùng; khung chờ trong `slides-pptx/anh-dashboard/`"),
        ("`slides/sections/03-dashboard.tex` (38 frame Beamer)", "thay bằng nội dung P13a (`nop/Nguoi-4/`)", "không dùng"),
        ("`slides/sections/01a-nghiep-vu-yeu-cau.tex`", "trùng với TV1 (nguồn chính của Người 1)", "đối chiếu số; một số frame vào phụ lục"),
        ("Bảy slide `Giám sát ETL`, `etl_log`, nhật ký (99-du-phong)", "quá chi tiết", "phụ lục"),
        ("Bài nhỏ S1–S7 của `bai-hoc-nhap.md`", "để trả lời khi được hỏi", "ghi chú người nói / phụ lục"),
    ]:
        A("| %s | %s | %s |" % r)
    A("")
    A("## 3. Mục khung yêu cầu mà chưa ai gửi")
    A("")
    A("| Mục | Cách xử lý | Slide |")
    A("| --- | --- | --- |")
    todo_self = [
        ("Trường dữ liệu từng bảng", "tự làm từ `docs/DW_DESIGN.md` và kho", by(lambda s: s["bo_cuc"] == "bang_truong")),
        ("Quy mô chi tiết, dung lượng cập nhật mới", "tự làm từ `handoff/stats.md` và P5", by(lambda s: "Quy mô chi tiết" in s["tieu_de"] or "Dung lượng cập nhật" in s["tieu_de"])),
        ("Lựa chọn fact, thuộc tính dẫn xuất, dim_date", "tự làm từ `docs/DW_DESIGN.md`, `sql/40_dw`", by(lambda s: any(k in s["tieu_de"] for k in ("Lựa chọn fact", "Thuộc tính dẫn xuất", "dim_date")))),
        ("Cây KPI", "tự làm từ `powerbi/measures.md`", by(lambda s: s["bo_cuc"] == "cay_kpi")),
        ("Thời gian nạp dữ liệu", "tự làm từ `handoff/2026-11-19-etl-loi-va-api.md`", by(lambda s: "Thời gian nạp" in s["tieu_de"])),
        ("Pareto thứ ba (khung yêu cầu ≥ 3)", "tự làm từ kho (bang hoặc khách); hoặc Người 2", by(lambda s: "Pareto thứ ba" in s["tieu_de"])),
        ("DAX cảnh báo và thư viện measure", "đã có ở `nop/Nguoi-4/07`", by(lambda s: "07-dax" in s["nguon"])),
        ("Mapping nguồn → đích", "đã có ở Người 3 slide 10b và `docs/mapping.csv`", by(lambda s: "mapping" in s["bo_cuc"])),
        ("Lý thuyết lakehouse và API, bảng so sánh sáu tiêu chí", "viết ở bước 2 từ `handoff` P9, P10", by(lambda s: s["bo_cuc"] in ("ly_thuyet", "bang_so_sanh") and s["phan"] == 4 and s["trang_thai"] == "thieu")),
        ("Bảng đối chiếu barem", "làm ở bước 3 từ `attach/chamdiem.jpg`, `muctieu.jpg`", by(lambda s: s["bo_cuc"] == "bang_doi_chieu")),
    ]
    for a, b, ids in todo_self:
        A("| %s | %s | %s |" % (a, b, rng(ids) if ids else "-"))
    A("")
    A("Chỉ người nêu tên làm được (để `[__]`): họ tên và MSSV, tên nhóm, giảng viên (Phú); hình chủ điểm 5 (Người 1); nội dung chữ phần dữ liệu nguồn, ERD, khám phá dữ liệu, DB2 (Người 2); nguyên nhân MA giao chậm 02/2018 (Người 3); link Publish và QR (Phú); ảnh dashboard (người dựng từng DB).")
    A("")
    A("## 4. Số lệch giữa thành viên, tài liệu cũ và nguồn")
    A("")
    A("| Mục | Các giá trị | Chốt |")
    A("| --- | --- | --- |")
    for it, vals, note, ch in LECH:
        A("| %s | %s | %s |" % (it, vals, ch))
    A("")
    A("## 5. `[__]` theo người")
    A("")
    ph = defaultdict(list)
    for s in slides:
        txt = " ".join(str(s.get(k, "")) for k in ("ghi_chu", "ket_luan", "y", "hinh"))
        if "[__]" in txt:
            who = s["nguoi"]
            m = re.search(r"\[__\][^.;]*?(Người [1-4]|Phú|Nhi)", txt)
            if m:
                who = {"Người 1": "N1", "Người 2": "N2", "Người 3": "N3", "Người 4": "N4", "Phú": "P", "Nhi": "N4"}[m.group(1)]
            ph[who].append(s)
    A("| Người | Slide | Nội dung cần |")
    A("| --- | --- | --- |")
    for who in ("P", "N1", "N2", "N3", "N4"):
        for s in ph.get(who, []):
            note = s["ghi_chu"] or s["ket_luan"] or s["y"]
            note = re.sub(r"\s+", " ", note)[:120]
            A("| %s | %s | %s |" % (NGUOI[who], s["id"], note))
    A("")
    A("Ngoài `[__]` trong ô ghi chú: các slide `thieu` mà người nêu tên tự làm được (mục 3) chưa có nội dung; slide `cho_nguoi_2` chờ chữ của Người 2; slide `cho_anh` chờ ảnh chụp lại từ file tổng.")
    A("")
    return "\n".join(L_)


P13C_DROP = ['pl-083', 'pl-084', 'pl-085', 'pl-097']


def apply_p13b(slides):
    """P13b: statuses after merging Nguoi 2 text and writing the self-made slides."""
    done = {"s2-10", "s2-48", "s2-49", "s2-50", "s2-61", "s4-02", "s4-03", "s4-04", "s4-15", "s1-30", "s5-01"}
    for s in slides:
        if s["trang_thai"] == "cho_nguoi_2":
            s["trang_thai"] = "cho_anh" if "anh-dashboard" in s["hinh"] else "du"
        if s["id"] in done:
            s["trang_thai"] = "du"
        if s["id"] == "s2-10":
            s["ket_luan"] = ""
        if s["id"] == "s4-22":
            s["muc_nho"] = "5.3 Hướng mở rộng AI"
        if s["id"] == "s2-61":
            s["tieu_de"] = "Thời gian dựng lại theo bước: lô đầu 15,7 giây, tổng {REBUILD_SEC} giây"


def main():
    slides = build_slides()
    app = build_appendix()
    ch = apply_adjust(slides)
    apply_kl(slides)
    apply_p13b(slides)
    app = [s for s in app if s["id"] not in P13C_DROP]  # P13c: empty duplicates of the main DAX slides
    print("da ha muc:", ch)
    miss = resolve_images(slides)
    bad = check_codes(slides)
    assert not bad, bad

    # so-lieu-chot.xlsx
    wb = Workbook()
    ws = wb.active
    ws.title = "so_lieu"
    write_sheet(ws, ["Mã", "Giá trị", "Đơn vị", "Phạm vi", "Nguồn"], NUM, [20, 18, 40, 30, 70])
    ws2 = wb.create_sheet("lech")
    write_sheet(ws2, ["Mục", "Các giá trị", "Ghi chú", "Chốt"], LECH, [30, 70, 55, 55])
    wb.save(OUT / "so-lieu-chot.xlsx")
    (OUT / "ghep-bai.md").write_text(build_ghep(slides, app, miss), encoding="utf-8")

    # khung.yaml
    keep = ["id", "phan", "muc_nho", "tieu_de", "bo_cuc", "y", "hinh", "ket_luan", "ghi_chu", "nguoi", "cach", "giay", "muc_bc", "nguon", "trang_thai"]
    data = []
    for s in slides + app:
        d = OrderedDict((k, s.get(k, "")) for k in keep)
        d["cach"] = CACH.get(d["cach"], "Demo" if d["cach"] == "DEMO" else d["cach"])
        d["nguoi"] = NGUOI[d["nguoi"]] if d["nguoi"] in NGUOI else d["nguoi"]
        d["phu_luc"] = bool(s.get("phu_luc"))
        data.append(dict(d))
    # cach in yaml uses readable names
    with open(OUT / "khung.yaml", "w", encoding="utf-8") as f:
        f.write("# Khung slide P13 (sinh bởi scripts/p13_khung.py). Con số viết dạng {MA}, giá trị ở so-lieu-chot.xlsx.\n")
        f.write("# trang_thai: du / thieu / cho_nguoi_2 / cho_anh. Phụ lục (phu_luc: true) cách Lướt, không tính giờ.\n")
        yaml.safe_dump({"slides": data}, f, allow_unicode=True, sort_keys=False, width=200)

    # khung.xlsx
    wbk = Workbook()
    wk = wbk.active
    wk.title = "khung"
    hdr = ["STT", "ID", "Phần", "Mục nhỏ", "Tiêu đề", "Bố cục", "Cách", "Giây", "Người", "Mục BC", "Trạng thái", "Hình", "Nguồn", "Ghi chú", "Phụ lục", "Kết luận (đã thay số)"]
    rows = []
    for i, d in enumerate(data, 1):
        rows.append([i, d["id"], d["phan"], d["muc_nho"], resolve(d["tieu_de"]), d["bo_cuc"], d["cach"], 0 if d["phu_luc"] else d["giay"], d["nguoi"], d["muc_bc"],
                     d["trang_thai"], d["hinh"], d["nguon"], d["ghi_chu"], "x" if d["phu_luc"] else "", resolve(d["ket_luan"])])
    write_sheet(wk, hdr, rows, [6, 9, 6, 24, 62, 20, 9, 7, 10, 9, 12, 38, 48, 40, 8, 60])
    n = len(rows) + 1
    # summary sheet with formulas
    wt = wbk.create_sheet("tong_hop")
    wt.append(["Theo phần", "Số slide chính", "Giây", "Phút"])
    for c in wt[1]:
        c.font = HEAD
        c.fill = FILL
    r = 2
    for p, name in PHAN.items():
        wt.cell(r, 1, "%d. %s" % (p, name))
        wt.cell(r, 2, '=COUNTIFS(khung!C2:C%d,%d,khung!O2:O%d,"")' % (n, p, n))
        wt.cell(r, 3, "=SUMIFS(khung!H2:H%d,khung!C2:C%d,%d)" % (n, n, p))
        wt.cell(r, 4, "=C%d/60" % r)
        r += 1
    wt.cell(r, 1, "Cộng (không phụ lục)")
    wt.cell(r, 2, "=SUM(B2:B%d)" % (r - 1))
    wt.cell(r, 3, "=SUM(C2:C%d)" % (r - 1))
    wt.cell(r, 4, "=C%d/60" % r)
    total_row = r
    r += 2
    wt.cell(r, 1, "Theo người")
    wt.cell(r, 2, "Số slide")
    wt.cell(r, 3, "Giây")
    wt.cell(r, 4, "Phút")
    for c in wt[r]:
        c.font = HEAD
        c.fill = FILL
    r += 1
    for nm in ["Phú", "Người 1", "Người 2", "Người 3", "Người 4"]:
        wt.cell(r, 1, nm)
        wt.cell(r, 2, '=COUNTIFS(khung!I2:I%d,"%s",khung!O2:O%d,"")' % (n, nm, n))
        wt.cell(r, 3, '=SUMIFS(khung!H2:H%d,khung!I2:I%d,"%s")' % (n, n, nm))
        wt.cell(r, 4, "=C%d/60" % r)
        r += 1
    r += 1
    wt.cell(r, 1, "Theo mức (không phụ lục)")
    wt.cell(r, 2, "Số slide")
    wt.cell(r, 3, "Giây")
    for c in wt[r]:
        c.font = HEAD
        c.fill = FILL
    r += 1
    for nm in ["Nói kỹ", "Vừa", "Lướt", "Demo"]:
        wt.cell(r, 1, nm)
        wt.cell(r, 2, '=COUNTIFS(khung!G2:G%d,"%s",khung!O2:O%d,"")' % (n, nm, n))
        wt.cell(r, 3, '=SUMIFS(khung!H2:H%d,khung!G2:G%d,"%s")' % (n, n, nm))
        r += 1
    r += 1
    wt.cell(r, 1, "Mục tiêu: 30 đến 35 phút")
    wt.cell(r, 4, '=IF(AND(D%d>=30,D%d<=35),"đạt","ngoài khoảng")' % (total_row, total_row))
    for i, w in enumerate([34, 16, 12, 12], 1):
        wt.column_dimensions[get_column_letter(i)].width = w
    wbk.save(OUT / "khung.xlsx")

    # python-side stats for the report
    def agg(key):
        a = defaultdict(lambda: [0, 0])
        for d in data:
            if d["phu_luc"]:
                continue
            a[d[key]][0] += 1
            a[d[key]][1] += d["giay"] or 0
        return a

    longs = [(d["id"], len(resolve(d["tieu_de"])), resolve(d["tieu_de"])) for d in data if len(resolve(d["tieu_de"])) > 65]
    print("tieu de > 65:", len(longs))
    for x in longs:
        print("  ", x)
    main_rows = [d for d in data if not d["phu_luc"]]
    total = sum(d["giay"] or 0 for d in main_rows)
    print("slides chinh:", len(main_rows), "phu luc:", len(data) - len(main_rows), "tong giay:", total, "phut: %.1f" % (total / 60))
    for k in ("phan", "nguoi", "cach", "trang_thai"):
        print(k, {str(a): tuple(v) for a, v in agg(k).items()})
    print("anh thieu:", len(miss))
    for m in miss:
        print("  ", m)
    ph = defaultdict(int)
    for d in main_rows:
        for field in ("ghi_chu", "ket_luan", "y", "hinh"):
            if "[__]" in str(d[field]):
                ph[d["nguoi"]] += str(d[field]).count("[__]")
    print("[__] theo nguoi:", dict(ph))
    return data, miss


if __name__ == "__main__":
    main()
