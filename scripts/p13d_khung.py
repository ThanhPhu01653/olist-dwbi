"""P13d: edit slides-pptx/khung.yaml (titles in the style of group 5, new slides, removed slides, checklist moved to the appendix).

Idempotent: run again after restoring khung.yaml from git, never twice on its own output is also fine (ids are looked up).
Run order: python scripts/p13d_khung.py && python scripts/p13_noi_dung.py && python scripts/gen_pptx.py && python scripts/kiem_tra_pptx.py
"""
import sys
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
KHUNG = ROOT / "slides-pptx" / "khung.yaml"

# --------------------------------------------------------------------------- titles: short topic names, no numbers, no questions
TITLES = {
    "s0-02": "Thành viên nhóm", "s0-03": "Nội dung trình bày", "s0-04": "Mục tiêu đề tài", "s0-05": "Tổng quan hệ thống",
    "s1-02": "Giới thiệu Olist", "s1-03": "Business Model Canvas", "s1-04": "Liên kết BMC với dashboard", "s1-05": "Hệ thống hiện tại và hạn chế",
    "s1-06": "Yêu cầu hệ thống mới", "s1-07": "Quy trình nghiệp vụ tổng quát", "s1-08": "BPMN 1 – Xử lý đơn hàng", "s1-09": "Mô tả quy trình xử lý đơn",
    "s1-10": "BPMN 2 – Thu hút seller", "s1-11": "Mô tả quy trình thu hút seller", "s1-12": "Điểm phân tích trên quy trình", "s1-13": "Cây nghiệp vụ",
    "s1-14": "Phân tích chủ điểm", "s1-15": "Chủ điểm 1 – Bán hàng", "s1-16": "Chủ điểm 2 – Xử lý đơn", "s1-17": "Chủ điểm 3 – Thanh toán",
    "s1-18": "Chủ điểm 4 – Trải nghiệm khách", "s1-19": "Chủ điểm 5 – Seller", "s1-20": "Chủ điểm 6 – Thu hút seller", "s1-21": "Nhu cầu theo người dùng",
    "s1-22": "Cây yêu cầu phân tích", "s1-23": "Yêu cầu phi chức năng", "s1-24": "Giới hạn dữ liệu", "s1-25": "Bảng KPI",
    "s1-26": "Bảng KPI – Bán hàng", "s1-27": "Bảng KPI – Xử lý đơn", "s1-28": "Bảng KPI – Thanh toán và trải nghiệm", "s1-29": "Bảng KPI – Seller và thu hút",
    "s1-30": "Cây KPI", "s1-31": "Cây phân tích DB1", "s1-32": "Cây phân tích DB2", "s1-33": "Cây phân tích DB3", "s1-34": "Cây phân tích DB4",
    "s1-35": "Quy mô dữ liệu tổng quan", "s1-36": "Quy mô chi tiết (1/2)", "s1-37": "Quy mô chi tiết (2/2)", "s1-38": "Tần suất cập nhật dữ liệu",
    "s1-39": "Tần suất phát sinh theo bảng", "s1-40": "Bảng orders", "s1-41": "Bảng order_items và order_payments", "s1-42": "Bảng customers và sellers",
    "s1-43": "Bảng products và order_reviews", "s1-44": "Bảng geolocation và category_translation", "s1-45": "Bảng mql và closed_deals",
    "s1-46": "Cây phân loại dữ liệu", "s1-47": "Nhánh giao dịch", "s1-48": "Nhánh master", "s1-49": "Nhánh tham chiếu", "s1-50": "Nhánh tương tác",
    "s1-51": "Data flow hiện trạng", "s1-52": "Data flow đề xuất", "s1-53": "ERD OLTP tổng thể", "s1-54": "ERD OLTP và cột đi sang kho",
    "s1-55": "Nguồn nuôi dimension và fact", "s1-56": "Bảng quan hệ khoá",
    "s2-02": "Nội dung khám phá dữ liệu", "s2-03": "Bản đồ nhiệt giá trị thiếu", "s2-04": "Bảng lỗi dữ liệu", "s2-05": "Lỗi định dạng và lỗi logic",
    "s2-06": "Phân bố giá, phí và lead time", "s2-07": "Phân bố đơn hàng theo thời gian", "s2-08": "Pareto danh mục", "s2-09": "Pareto seller",
    "s2-10": "Pareto bang của khách", "s2-11": "Thống kê đặc trưng (Python)", "s2-12": "Thống kê bằng Excel ToolPak", "s2-13": "Giá trị ngoại lai",
    "s2-14": "Chọn phương pháp tương quan", "s2-15": "Tương quan fact–fact", "s2-16": "Tương quan dim–fact (1/2)", "s2-17": "Tương quan dim–fact (2/2)",
    "s2-18": "Tương quan dim–dim", "s2-19": "Tương quan funnel và bán hàng", "s2-20": "Phân rã STL", "s2-21": "Mùa vụ và Black Friday",
    "s2-22": "Kết luận khám phá dữ liệu",
    "s2-24": "Kiến trúc kho dữ liệu", "s2-25": "Vai trò từng lớp", "s2-26": "Công nghệ từng tầng", "s2-27": "Tầng staging", "s2-28": "Tổng hợp hoạt động ETL",
    "s2-29": "Làm sạch ở tầng ODS", "s2-30": "Sơ đồ job ETL", "s2-31": "Một đơn hàng qua các lớp", "s2-32": "Khoảng cách haversine",
    "s2-33": "Before – After: orders", "s2-34": "Before – After: geolocation", "s2-35": "Before – After: sản phẩm, seller, MQL",
    "s2-36": "Chuyển đổi OLTP sang OLAP", "s2-37": "Mapping bảng nguồn → bảng đích", "s2-38": "Công cụ ETL", "s2-39": "Số dòng trước và sau ETL",
    "s2-40": "Nạp tăng dần", "s2-41": "Kiểm thử ETL", "s2-42": "Thời gian dựng lại", "s2-43": "Số dòng từng dimension", "s2-44": "Nhóm dimension",
    "s2-45": "Hệ thống chiều khái niệm", "s2-46": "Phân cấp của chiều", "s2-47": "SCD2 địa chỉ khách", "s2-48": "Thuộc tính dẫn xuất và quy tắc",
    "s2-49": "Xây dựng dim_date", "s2-50": "Lựa chọn fact", "s2-51": "Bus matrix", "s2-52": "Constellation bốn mart", "s2-53": "Mô hình vật lý",
    "s2-54": "Mô hình lớp ODS", "s2-56": "Ba loại fact", "s2-57": "Data mart", "s2-58": "OLAP – Truy vấn roll-up, drill-down", "s2-59": "OLAP – Slice, dice và pivot",
    "s2-60": "Hiệu năng truy vấn", "s2-61": "Thời gian dựng lại theo bước",
    "s3-01": "Tổng quan bộ dashboard", "s3-02": "Thống kê bộ dashboard", "s3-03": "Mô hình Power BI", "s3-04": "Nguyên tắc thiết kế", "s3-05": "Màu và định dạng số",
    "s3-06": "Quan hệ ngày trong mô hình", "s3-07": "DB1 – Tổng quan doanh thu", "s3-08": "DB1 – Câu chuyện", "s3-09": "DB1 – Trang Sản phẩm",
    "s3-10": "DB1 – Phát hiện và khuyến nghị", "s3-11": "DB1 – DAX chính", "s3-12": "DB2 – Giao hàng và trải nghiệm", "s3-13": "DB2 – Câu chuyện",
    "s3-14": "DB2 – Key Influencers", "s3-15": "DB2 – Phát hiện và khuyến nghị", "s3-16": "DB2 – DAX chính", "s3-17": "DB2 – Tooltip",
    "s3-18": "DB3 – Địa lý và phí vận chuyển", "s3-19": "DB3 – Câu chuyện", "s3-20": "DB3 – Drill-through", "s3-21": "DB3 – Phát hiện và khuyến nghị",
    "s3-22": "DB3 – DAX chính", "s3-23": "DB4 – Thu hút và hiệu quả seller", "s3-24": "DB4 – Câu chuyện", "s3-25": "DB4 – Drill-through",
    "s3-26": "DB4 – Phát hiện và khuyến nghị", "s3-27": "DB4 – DAX chính", "s3-28": "OLAP – Roll-up và drill-down", "s3-29": "OLAP – Slice và dice",
    "s3-30": "Đi sâu – Phát hiện bất thường", "s3-31": "Đi sâu – Lọc bằng slicer", "s3-32": "Đi sâu – Drill-through", "s3-33": "Đi sâu – Nguyên nhân và hành động",
    "s3-34": "DAX cảnh báo", "s3-35": "DAX cảnh báo – Gắn màu vào visual", "s3-36": "Thư viện measure", "s3-37": "Publish dashboard lên web",
    "s3-38": "Link dashboard", "s3-40": "Demo dashboard",
    "s4-02": "Từ kho dữ liệu đến lakehouse", "s4-03": "Parquet, Iceberg và Medallion", "s4-04": "So sánh kho và lakehouse", "s4-05": "Kiến trúc lakehouse",
    "s4-06": "Hạ tầng lakehouse", "s4-07": "CDC bằng Debezium", "s4-08": "Tầng Silver", "s4-09": "Tầng Gold bằng dbt", "s4-10": "Đối soát Gold với kho",
    "s4-11": "Bài học Silver thiếu đơn", "s4-12": "Time travel và rollback", "s4-13": "DB1 trên Superset", "s4-14": "Tổng kết lakehouse",
    "s4-15": "Thu thập dữ liệu qua API", "s4-16": "Câu hỏi cần dữ liệu ngoài", "s4-17": "Ghép đô thị bốn tầng", "s4-18": "Làm giàu kho bằng API",
    "s4-19": "GMV theo dân số của bang", "s4-20": "GMV danh nghĩa, thực và USD", "s4-21": "Dashboard D8 – Thị trường Brazil", "s4-22": "Hướng mở rộng AI",
    "s5-02": "Bài học 1 – Chỉ số", "s5-03": "Bài học 2 – Dữ liệu và ETL", "s5-04": "Bài học 3 – Công cụ", "s5-05": "Kết quả đạt được",
    "s5-06": "Kiến thức nền tảng", "s5-07": "Hạn chế và hướng phát triển",
    # appendix
    "pl-001": "Fulfillment: accumulating snapshot", "pl-002": "ROLAP so với MOLAP", "pl-003": "SCD2 trong dim_customer", "pl-004": "Xử lý bảng geolocation",
    "pl-005": "Đúng hạn và điểm review", "pl-006": "Hiệu năng star schema", "pl-007": "Kiểm chứng nạp tăng dần", "pl-008": "GMV và tổng giá hàng",
    "pl-009": "Xử lý dòng mồ côi", "pl-010": "Ngày hứa giao và thực tế", "pl-011": "Kimball và Inmon", "pl-012": "Mô hình chiều và grain",
    "pl-013": "Ba loại fact, hai kiểu SCD", "pl-014": "ETL qua tầng ODS", "pl-015": "Năm thao tác OLAP", "pl-016": "MOLAP, ROLAP, HOLAP",
    "pl-018": "Container và healthcheck", "pl-019": "Minh chứng hạ tầng", "pl-020": "Bảng Iceberg trên MinIO", "pl-021": "Phát lại sự kiện", "pl-022": "Spark UI",
    "pl-023": "dbt test", "pl-024": "Lineage bốn tầng", "pl-025": "GMV theo dân số các bang", "pl-026": "Dung sai đối soát", "pl-027": "Thông lượng nạp bù",
    "pl-028": "RAM khi chạy liên tục", "pl-029": "Kiểm thử ba lớp", "pl-030": "Nguồn dữ liệu API", "pl-031": "Collector thử lại", "pl-032": "Landing zone của API",
    "pl-033": "Staging và ODS của API", "pl-034": "Ngưỡng ghép fuzzy", "pl-035": "Tỉ lệ ghép luỹ kế", "pl-036": "Ngày lễ và đơn hàng", "pl-037": "Mưa và giao trễ",
    "pl-038": "Kiểm thử mở rộng API", "pl-040": "Hai hệ thống nguồn rời nhau", "pl-041": "Kho phục vụ hai quy trình", "pl-042": "BPMN xử lý đơn hàng",
    "pl-058": "Phân rã STL theo tháng", "pl-064": "SCD2 bằng window function", "pl-065": "Nạp fact_order_fulfillment", "pl-066": "Thử lại dòng mồ côi",
    "pl-067": "Before – After: products, sellers", "pl-068": "Before – After: mql, closed_deals", "pl-069": "Nạp tăng dần theo đợt", "pl-072": "Giám sát ETL",
    "pl-078": "ERD fact_order_fulfillment", "pl-079": "ERD fact_lead_funnel", "pl-080": "ERD fact_seller_monthly", "pl-081": "Data mart: các view",
    "pl-086": "DB1 – Tình huống sử dụng", "pl-087": "DB2 – Tình huống sử dụng", "pl-088": "DB3 – Tình huống sử dụng", "pl-089": "DB4 – Tình huống sử dụng",
    "pl-091": "Lakehouse: Kafka và Bronze", "pl-092": "Lakehouse: Bronze và Silver", "pl-093": "Lineage fact_order_item", "pl-094": "Bài học lakehouse: trim()",
    "pl-095": "Độ trễ nguồn đến Silver", "pl-096": "Kiến trúc API collector", "pl-098": "Tương quan Spearman", "pl-099": "Kiểm định χ²", "pl-100": "MCA",
}

# slides removed: internal checks, duplicates of main slides, empty placeholders ("CHÈN HÌNH" frames of the Beamer draft)
DELETE = ["s5-01", "s2-23", "s2-55"] + ["pl-%03d" % i for i in (17, 39, 43, 64, 65, 66, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 59, 60, 61, 62, 63, 70, 71, 73, 74, 75, 76, 77, 82, 90)]

BASE = dict(y="", hinh="-", ket_luan="", ghi_chu="", muc_bc="", nguon="", trang_thai="du", phu_luc=False)


def entry(i, phan, muc, title, bo_cuc, nguoi, cach="Lướt", giay=4, **kw):
    d = dict(id=i, phan=phan, muc_nho=muc, tieu_de=title, bo_cuc=bo_cuc, nguoi=nguoi, cach=cach, giay=giay)
    for k, v in BASE.items():
        d.setdefault(k, v)
    d.update(kw)
    ordered = ["id", "phan", "muc_nho", "tieu_de", "bo_cuc", "y", "hinh", "ket_luan", "ghi_chu", "nguoi", "cach", "giay", "muc_bc", "nguon", "trang_thai", "phu_luc"]
    return {k: d[k] for k in ordered}


def app(i, title, bo_cuc="phu_luc", nguoi="Người 3", hinh="-", muc="Phụ lục"):
    return entry(i, 9, muc, title, bo_cuc, nguoi, cach="Lướt", giay=0, hinh=hinh, phu_luc=True)


H3 = "attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/"
# (after_id, entry)
INSERT = [
    ("s2-22", entry("s2-24a", 2, "3.2 Kiến trúc", "Kiến trúc Data Warehouse", "kien_truc_shape", "Người 3", nguon="vẽ bằng shape theo số chốt")),
    ("s2-27", entry("s2-27a", 2, "3.3 ETL", "Data pipeline", "pipeline_5the", "Người 3", nguon="vẽ bằng shape theo số chốt")),
    ("s2-52", entry("s2-52a", 2, "3.5 Data model OLAP", "Mô hình logic", "erd", "Người 3", hinh="figures/3-5_data_model_logic.png")),
    ("s2-54", None),
    ("s2-44", None),
    ("s3-40", None),
    ("pl-080", app("pl-102", "ERD fact_order_item", "erd", hinh=H3 + "3-3-4_erd_dw_fact_order_item.png")),
    ("pl-102", app("pl-103", "ERD fact_payment", "erd", hinh=H3 + "3-3-4_erd_dw_fact_payment.png")),
    ("pl-103", app("pl-104", "ERD fact_review", "erd", hinh=H3 + "3-3-4_erd_dw_fact_review.png")),
    ("pl-081", app("pl-105", "Data mart: câu hỏi và dashboard", "bang")),
    ("pl-105", app("pl-106", "Bảng phân cấp của chiều", "bang")),
]
CHUYEN = {"s1-01": ("Khảo sát", "Nghiệp vụ, yêu cầu phân tích, dữ liệu nguồn, ERD"),
          "s2-01": ("Phân tích và thiết kế", "Khám phá dữ liệu, kiến trúc, ETL, OLTP → OLAP, chiều"),
          "s3-00": ("Xây dựng hệ thống", "Bốn dashboard, DAX cảnh báo, phân tích đi sâu, publish"),
          "s4-01": ("Chủ đề mở rộng", "Lakehouse, thu thập dữ liệu qua API, dashboard D8"),
          "s5-00": ("Tổng kết", "Bài học, kết quả đạt được, hướng phát triển")}


def main():
    data = yaml.safe_load(KHUNG.read_text(encoding="utf-8"))
    slides = data["slides"]
    by = {s["id"]: s for s in slides}
    # titles
    for i, t in TITLES.items():
        if i in by:
            by[i].setdefault("tieu_de_goc", by[i]["tieu_de"])   # old title: p13_noi_dung.py matches the Beamer frames by it
            by[i]["tieu_de"] = t
    # section dividers for parts 3 and 5 (group 5 has one per part)
    ch3 = entry("s3-00", 3, "Phần 3", "Xây dựng hệ thống", "chuyen_phan", "Người 4", y=CHUYEN["s3-00"][1])
    ch5 = entry("s5-00", 5, "Phần 5", "Tổng kết", "chuyen_phan", "Phú", y=CHUYEN["s5-00"][1])
    for i, (head, sub) in CHUYEN.items():
        if i in by:
            by[i].setdefault("tieu_de_goc", by[i]["tieu_de"])
            by[i]["tieu_de"], by[i]["y"] = head, sub
    # checklist moves to the appendix
    chk = by.get("s3-39")
    if chk is not None:
        slides.remove(chk)
        chk.setdefault("tieu_de_goc", chk["tieu_de"])
        chk.update(id="pl-101", phan=9, muc_nho="Phụ lục", tieu_de="Checklist dashboard", phu_luc=True, cach="Lướt", giay=0, nguoi="Người 4")
        slides.append(chk)
    for i in DELETE:
        if i in by:
            slides.remove(by[i])
    ids = [s["id"] for s in slides]
    for after, e in INSERT:
        if e is None or e["id"] in ids:
            continue
        idx = [s["id"] for s in slides].index(after)
        slides.insert(idx + 1, e)
        ids.append(e["id"])
    for e, before in ((ch3, "s3-01"), (ch5, "s5-02")):
        if e["id"] not in ids:
            idx = [s["id"] for s in slides].index(before)
            slides.insert(idx, e)
    # titles of the new entries
    for s in slides:
        if s["id"] in TITLES:
            s["tieu_de"] = TITLES[s["id"]]
    KHUNG.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    main_s = [s for s in slides if not s["phu_luc"]]
    print("khung.yaml: %d slide (%d chính + %d phụ lục)" % (len(slides), len(main_s), len(slides) - len(main_s)))


if __name__ == "__main__":
    main()
