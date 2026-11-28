"""P13d: content of the slides added or rebuilt in P13d (called from p13_noi_dung.build).

- appendix slides: real content copied from the Beamer frames of slides/sections/99-du-phong.tex (frame k = slide pl-0k);
- new slides drawn with shapes (architecture, pipeline), the order that goes through the layers, staging cards, ETL summary table;
- the remaining nearly empty main slides (demo, lakehouse lesson, time travel);
- real data sources shown on a slide (nguon_hien_thi); internal file names stay in the notes.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRAME_RE = re.compile(r"\\begin\{frame\}(?:\[[^\]]*\])?\{(.*?)\}\s*\n(.*?)\\end\{frame\}", re.S)
TAB_RE = re.compile(r"\\begin\{(?:BangTC|tabular[x*]?)\}(?:\[[^\]]*\])?\{(?:[^{}]|\{[^{}]*\})*\}(.*?)\\end\{(?:BangTC|tabular[x*]?)\}", re.S)
H3 = "attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/"


def tab_rows(content, tex_clean):
    content = re.sub(r"\\(?:midrule|toprule|bottomrule|DongNhan)\b", "", content)
    rows = []
    for r in re.split(r"\\\\", content):
        r = re.sub(r"^\s*\[[^\]]*\]", "", r).strip()
        if not r:
            continue
        cells = [tex_clean(x) for x in re.split(r"(?<!\\)&", r)]
        if any(cells):
            rows.append(cells)
    return rows


def parse_phuluc(tex_clean):
    t = (ROOT / "slides" / "sections" / "99-du-phong.tex").read_text(encoding="utf-8")
    res = {}
    for k, (title, body) in enumerate(FRAME_RE.findall(t), 1):
        b = re.sub(r"\\note\{.*", "", body, flags=re.S)
        d = dict(title=tex_clean(title), bullets=[], tables=[], images=[], cards=[], ket="", note="")
        for it in re.findall(r"\\item\s+(.*)", b):
            x = tex_clean(it)
            if x and not x.startswith("Slide chính liên quan"):
                d["bullets"].append(x)
        for blk in TAB_RE.findall(b):
            rows = tab_rows(blk, tex_clean)
            if len(rows) < 2:
                continue
            for g in d["tables"]:
                if g["head"] == rows[0]:
                    g["rows"] += rows[1:]
                    break
            else:
                d["tables"].append(dict(head=rows[0], rows=rows[1:]))
        d["images"] = ["figures/" + x for x in re.findall(r"\{([^{}]+\.(?:png|jpg))\}", b)]
        for so, nhan in re.findall(r"\\So\{(.*?)\}\{(.*?)\}", b):
            d["cards"].append(dict(so=tex_clean(so), nhan=tex_clean(nhan)))
        m = re.search(r"\\KetLuan\{(.*)\}", b)
        if m:
            d["ket"] = tex_clean(m.group(1))
        m = re.search(r"\\note\{(.*)\}", body, re.S)
        if m:
            d["note"] = tex_clean(re.sub(r"^\[[^\]]*\]\s*", "", m.group(1)))
        res[k] = d
    return res


def qa_answer(n, cl):
    """Answer of question n in huong-dan/04-cau-hoi-van-dap.md as short bullets."""
    tx = (ROOT / "huong-dan" / "04-cau-hoi-van-dap.md").read_text(encoding="utf-8").split("\n")
    for i, ln in enumerate(tx):
        if ln.startswith("**%d." % n):
            j = i + 1
            while j < len(tx) and not tx[j].strip():
                j += 1
            para = cl(tx[j]).replace("…", "")
            para = re.sub(r"\s*Xem thêm:.*$", "", para)
            parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+(?=[A-ZĐÀ-Ỹ])", para) if p.strip()]
            return parts[:4]
    return []


def apply_phuluc(out, cl, tex_clean):
    fr = parse_phuluc(tex_clean)
    for k, d in fr.items():
        i = "pl-%03d" % k
        e = {}
        tabs, imgs = d["tables"], d["images"]
        bl = list(d["bullets"])
        if tabs:
            if len(tabs) == 1:
                e["table"] = tabs[0]
            else:
                e["tables"] = [dict(title="", head=g["head"], rows=g["rows"]) for g in tabs[:2]]
            if imgs:
                e["hinh"] = imgs[0]
                e["layout"] = "anh_tren_bang"
            if bl:
                if len(bl) == 1 and len(bl[0]) <= 95 and not d["ket"]:
                    d["ket"] = bl[0]
                else:
                    e["notes"] = " ".join(bl)
        else:
            if imgs:
                e["hinh"] = ", ".join(imgs[:2])
            if bl:
                e["bullets"] = bl
        if d["cards"]:
            e["cards"] = d["cards"]
        if d["ket"]:
            e["ket_luan"] = d["ket"]
        e["notes"] = (e.get("notes", "") + " " + d["note"]).strip()
        out[i] = e
    # frames with a short answer in the FAQ file: take the full answer
    for k, q in ((7, 13), (8, 23), (9, 15), (10, 34)):
        a = qa_answer(q, cl)
        if a:
            out["pl-%03d" % k] = dict(bullets=a, notes=out["pl-%03d" % k].get("notes", ""))
    out["pl-007"]["cards"] = [dict(so="16/16", nhan="bảng dim và fact khớp sau 11 đợt"), dict(so="0 / 0", nhan="dòng chèn / cập nhật khi chạy lại một đợt")]
    out["pl-008"]["cards"] = [dict(so="13.494.400,74", nhan="GMV: đơn không thuộc nhóm Failed"), dict(so="13.591.643,70", nhan="tổng giá hàng của mọi đơn"),
                              dict(so="97.242,96", nhan="chênh lệch: hàng của 1.234 đơn Failed")]
    out["pl-009"]["cards"] = [dict(so="3/3", nhan="kịch bản test thử lại dòng mồ côi đạt"), dict(so="0", nhan="dòng mồ côi trong 11 đợt thật")]
    out["pl-010"]["cards"] = [dict(so="24,4", nhan="ngày hứa giao trung bình"), dict(so="12,6", nhan="ngày giao thực tế"), dict(so="11,8", nhan="ngày giao sớm hơn lời hứa"),
                              dict(so="91,9%", nhan="đơn giao sớm hơn dự kiến")]
    # special frames
    out["pl-072"] = dict(cards=[dict(so="11 đợt", nhan="nạp tăng dần, mỗi đợt 21–28 giây"), dict(so="42", nhan="dòng bị loại: toạ độ ngoài Brazil"),
                                dict(so="0", nhan="dòng mồ côi còn lại")],
                         bullets=["Funnel lấp đầy dần: MQL 2.002 → 8.000, deal 3 → 842, seller có đơn 0 → 379"],
                         ket_luan="Dòng bị loại duy nhất là 42 điểm toạ độ ngoài Brazil", notes=out["pl-072"].get("notes", ""))
    out["pl-069"]["ket_luan"] = ""
    out["pl-094"] = dict(cards=[dict(so="40.950", nhan="review có bình luận ở Gold trước khi sửa (kho: 40.968)"), dict(so="40.968", nhan="sau khi sửa, bằng kho")],
                         bullets=["trim() của Trino bỏ cả xuống dòng và tab, của PostgreSQL chỉ bỏ dấu cách", "Sửa: model chỉ bỏ dấu cách hai đầu (regexp_replace)"],
                         ket_luan="Cùng câu hỏi, hai engine, khác ngữ nghĩa nhỏ: chỉ so từng giá trị mới thấy", notes=out["pl-094"].get("notes", ""))
    # ERD slides: one picture per fact
    for i, f in (("pl-078", "order_fulfillment"), ("pl-079", "lead_funnel"), ("pl-080", "seller_monthly"), ("pl-102", "order_item"), ("pl-103", "payment"), ("pl-104", "review")):
        e = out.get(i, {})
        e = dict(hinh=H3 + "3-3-4_erd_dw_fact_%s.png" % f, notes=e.get("notes", ""))
        out[i] = e


def apply_p13d(out, cl, tex_clean):
    def O(i):
        return out.setdefault(i, {})

    apply_phuluc(out, cl, tex_clean)
    if "s3-39" in out:
        out["pl-101"] = out.pop("s3-39")   # checklist moved to the appendix
    # --- architecture (shapes)
    O("s2-24a").update(
        cols=[dict(t="Nguồn", big="11 bảng", items=["oltp: 9 bảng", "crm: 2 bảng", "{SRC_ROWS} dòng"]),
              dict(t="Staging", big="stg_*", items=["bản sao thô", "gắn mã lô nạp", "không làm sạch"]),
              dict(t="ODS", big="18 bảng", items=["678.183 dòng", "làm sạch, cờ dq_flags", "42 dòng bị loại"]),
              dict(t="Data Warehouse", big="10 + 6", items=["10 dimension", "6 fact", "{TESTS_DW} phép kiểm thử"]),
              dict(t="Data mart", big="4 mart", items=["{MART_VIEWS} view", "4 materialized view", "khớp với fact"]),
              dict(t="Dashboard", big="4 BI", items=["Power BI", "45 file CSV", "DB1 đến DB4"])],
        strip="PostgreSQL · Python · Power BI · GitHub. Một lệnh python -m etl.run_pipeline chạy cả luồng; etl_log giám sát từng bước (6 bảng, 3 view).",
        ket_luan="Sáu lớp, mỗi lớp một việc và một cách kiểm tra riêng",
        notes="Số chốt: 11 bảng nguồn, {SRC_ROWS} dòng; ODS 18 bảng 678.183 dòng; 10 dimension, 6 fact; {MART_VIEWS} view mart; {TESTS_DW} phép kiểm thử; 45 file CSV cho Power BI (37 lõi + 8 của API).")
    # --- pipeline (5 cards)
    O("s2-27a").update(
        pipeline=[dict(t="Extract", items=["Nạp nguồn đến 31/12/2017: 45.430 đơn", "Mỗi đợt chỉ lấy dòng chưa có (watermark)", "11 đợt tăng dần, 286.144 bản ghi mới"]),
                  dict(t="Staging", items=["Chép nguyên vào stg_*", "Gắn mã lô nạp", "Nguồn {SRC_ROWS} = staging {SRC_ROWS}"]),
                  dict(t="ODS", items=["18 bảng, 678.183 dòng", "Chuẩn hoá zip, tên thành phố", "Cờ dq_flags; 42 dòng bị loại kèm lý do"]),
                  dict(t="Build DW + mart", items=["10 dimension, SCD2 cho khách", "6 fact", "{MART_VIEWS} view mart, 4 materialized", "Dựng lại từ đầu {REBUILD_SEC} giây"]),
                  dict(t="Validate", items=["{TESTS_DW} phép kiểm thử, ghi dq_check", "Đối soát số dòng và checksum", "16/16 bảng khớp", "Mỗi bước ghi etl_log.job_run"])],
        ket_luan="Một lệnh Python chạy năm bước; mỗi bước đều có số để đối soát",
        notes="Thứ tự trong pipeline: extract, ODS, dimension, fact, mart, kiểm thử, snapshot, export.")
    # --- staging: reconciliation cards
    O("s2-27").update(cards=[dict(so="{SRC_ROWS}", nhan="dòng ở nguồn"), dict(so="{SRC_ROWS}", nhan="dòng ở staging"), dict(so="1.559.722", nhan="dòng vào ODS"),
                             dict(so="42", nhan="dòng bị loại, có lý do")],
                      bullets=["Chép nguyên dữ liệu nguồn vào các bảng stg_*, gắn mã lô nạp", "Không làm sạch ở tầng này, giữ nguyên để đối soát với nguồn"],
                      ket_luan="Nguồn = staging = ODS + dòng bị loại")
    # --- ETL summary table
    O("s2-28").update(table=dict(head=["Bước", "Nội dung", "Công cụ"], rows=[
        ["Extract", "chỉ lấy dòng chưa có ở staging (đơn theo watermark thời gian)", "Python + SQL"],
        ["ODS", "làm sạch, chuẩn hoá, gắn cờ dq_flags, loại kèm lý do", "thủ tục PL/pgSQL"],
        ["Dimension", "nạp 10 dimension, SCD2 cho khách", "PL/pgSQL, window function"],
        ["Fact", "nạp 6 fact; khoảng thời gian âm thành NULL", "PL/pgSQL"],
        ["Mart", "{MART_VIEWS} view, 4 materialized view", "SQL"],
        ["Kiểm thử", "{TESTS_DW} phép kiểm thử ghi vào dq_check", "SQL + Python"],
        ["Snapshot và export", "fact_seller_monthly; xuất CSV cho Power BI", "Python"]]),
        ket_luan="Mỗi bước ghi một dòng vào etl_log.job_run; lỗi thì dừng và đánh dấu failed")
    O("s2-28").pop("bullets", None)
    # --- one order through the layers
    O("s2-31").update(steps=[
        dict(t="Staging", d="Đơn 19c36691…: 1 dòng stg_orders, delivered, mua 24/10/2017 14:33, lô nạp 2"),
        dict(t="ODS", d="zip '31930' (char 5), thành phố 'belo horizonte'; không có cờ lỗi"),
        dict(t="Chiều", d="Khách 570eb70f… có 2 phiên bản SCD2; đơn trỏ về phiên bản 15081 (zip 31930)"),
        dict(t="Fact", d="fact_order_item 3 dòng (43,00 BRL, phí 45,30 BRL); fulfillment giao sau 15,1 ngày"),
        dict(t="Power BI", d="đơn góp 43,00 BRL vào GMV của bang MG, vùng Sudeste")],
        notes="Khách ở Belo Horizonte (MG), 3 dòng hàng, trả boleto 88,30 BRL. Nguồn: dải Ví dụ của hình 3-3_etl_jobs.png.")
    O("s2-31").pop("bullets", None)
    # --- diagrams: picture first, explanation in the notes
    for i in ("s2-24",):
        e = O(i)
        e["notes"] = (e.get("notes", "") + " Ghi chú: giám sát etl_log gồm 6 bảng + 3 view, 2.637 dòng (phần lõi, chụp 14/11; không tính phần API của chương 5).").strip()
        e.pop("bullets", None)
    O("s2-30")["ket_luan"] = "Sáu giai đoạn; {TESTS_DW} phép kiểm thử của pipeline đạt 100%"
    O("s2-52a")["ket_luan"] = "Mỗi fact trỏ tới dimension bằng khoá thay thế; dòng Unknown −1 giữ khoá không rỗng"
    # --- tables moved to the appendix; the diagram stays on the main slide
    hier = O("s2-45").pop("table", None)
    if hier:
        O("pl-106")["table"] = hier
    O("s2-45").pop("bullets", None)
    mart = O("s2-57").pop("table", None)
    if mart:
        O("pl-105")["table"] = mart
    # --- nearly empty main slides
    O("s3-40").update(steps=[dict(t="DB1", d="Doanh số theo tháng, drill Vùng → Bang"), dict(t="DB2", d="Key Influencers và điểm review theo mức trễ"),
                             dict(t="DB3", d="Drill-through vào bang MA"), dict(t="DB4", d="Lọc theo kênh, drill-through vào seller")],
                      bullets=[], notes="Demo khoảng 2 phút trên link công khai và mã QR; link và QR nằm ở slide Link dashboard.")
    O("s4-11").update(steps=[dict(t="Triệu chứng", d="Silver thiếu {SILVER_MISSING} đơn so với kho; log từng lô không báo lỗi"),
                             dict(t="Nguyên nhân", d="Spark tính lại dữ liệu đã cache sau khi xoá đơn chờ cũ, mất phần đơn đến trước khách"),
                             dict(t="Cách sửa", d="localCheckpoint() thay cho persist(); đối soát với nguồn sau mỗi lần chạy")])
    O("s4-11").pop("bullets", None)
    O("s4-12").update(cards=[dict(so="31", nhan="snapshot của silver.orders"), dict(so="307", nhan="đơn ở bản đầu tiên"), dict(so="99.441", nhan="đơn ở bản mới nhất"),
                             dict(so="0,11–0,16 s", nhan="đọc một phiên bản cũ")],
                      bullets=["FOR VERSION AS OF và FOR TIMESTAMP AS OF đọc đúng phiên bản", "Thêm và bớt cột chỉ đổi metadata"])
    O("s4-22")["table"] = dict(head=["Hướng", "Hiện trạng", "Việc tiếp theo"], rows=[
        ["Key Influencers (DB2)", "đã dùng: yếu tố đi kèm review tiêu cực", "Desktop; bản publish thay bằng biểu đồ cột"],
        ["Forecast (DB1)", "đã dùng: GMV 3 tháng tới", "giữ"],
        ["Copilot", "cần Fabric trả phí; sinh viên không có", "chỉ nêu hướng"],
        ["Khai phá dữ liệu", "RFM là mart v_customer_rfm trong kho", "k-means; luật kết hợp"]])
    O("s4-22")["notes"] = (O("s4-22").get("notes", "") + " Key Influencers dùng trên Desktop; Publish to web không hỗ trợ nên bản publish thay bằng biểu đồ cột tỷ lệ tiêu cực theo mức trễ. RFM là mart v_customer_rfm trong kho, chưa có trên trang DB2 của file tổng.").strip()
    # --- real sources shown to the audience
    src_olist = "Olist (Kaggle): bộ Brazilian E-Commerce và Marketing Funnel"
    for i in ("s1-02", "s1-35", "s1-36", "s1-37", "s1-38", "s1-39"):
        O(i)["nguon_hien_thi"] = src_olist
    for i in ["s2-%02d" % k for k in range(3, 22)]:
        O(i)["nguon_hien_thi"] = "Olist (Kaggle), phân tích trên olist_full"
    for i in ("s3-08", "s3-10", "s3-13", "s3-15", "s3-19", "s3-21", "s3-24", "s3-26"):
        O(i)["nguon_hien_thi"] = "kho olist_dw, 01/2017–08/2018"
    for i in ["s4-%02d" % k for k in range(15, 21)]:
        O(i)["nguon_hien_thi"] = "IBGE, Banco Central do Brasil, BrasilAPI, Open-Meteo"
    return out
