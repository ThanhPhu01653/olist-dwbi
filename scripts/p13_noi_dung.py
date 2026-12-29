"""P13b: build slides-pptx/noi-dung.yaml (body text per slide) from member files.

Sources: Beamer frames (slides/sections), Nguoi 3 outline, TV1.docx (Nguoi 1), Nguoi-4 markdown,
bai-hoc markdown, and hand-written content for Nguoi 2 (docx Bao_cao_Nguoi_2_Olist.docx).
Run after scripts/p13_khung.py; scripts/gen_pptx.py reads khung.yaml + noi-dung.yaml.
Content keys per slide: bullets, table{head,rows,cols}, cards[{so,nhan}], right[], code, notes,
ket_luan, tieu_de, circles[{n,x,y}], steps[{t,d}], find[{nhan,so,y}], decision[], nguon_so.
"""
import re
import sys
import difflib
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "slides-pptx" / "noi-dung.yaml"
N4 = ROOT / "slides-pptx" / "nop" / "Nguoi-4"
N3MD = ROOT / "attach" / "Nguoi 3" / "goi-cho-Phu-nguoi3" / "noi-dung" / "DAN-Y-SLIDE-NGUOI-3.md"
TV1 = ROOT / "attach" / "Nguoi 1" / "TV1.docx"
BACKSLASH = chr(92)

SRC_TAG = re.compile(r"\s*\[(?:[^\]\[]*(?:DB\d|SQL|PBI|TV1|MEAS|GUI4|GEO|IMG2|TMDL|SUA-DB3|model|PBIP|§)[^\]\[]*)\]")


def cl(s):
    """Strip markdown and source tags."""
    s = SRC_TAG.sub("", s)
    s = s.replace("**", "").replace("`", "").replace("*", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ---------------------------------------------------------------- markdown helpers
def md_blocks(text):
    """Return list of dict(kind, head, rows|lines, h) in order; h = nearest heading."""
    out, h, buf, tab = [], "", [], []
    for ln in text.split("\n"):
        if ln.startswith("#"):
            h = ln.lstrip("#").strip()
        if ln.strip().startswith("|"):
            tab.append(ln.strip())
            continue
        if tab:
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in tab]
            rows = [r for r in rows if not all(re.fullmatch(r":?-+:?", c) or c == "" for c in r)]
            if rows:
                out.append(dict(kind="table", h=h, head=rows[0], rows=rows[1:]))
            tab = []
    if tab:
        rows = [[c.strip() for c in r.strip("|").split("|")] for r in tab]
        rows = [r for r in rows if not all(re.fullmatch(r":?-+:?", c) or c == "" for c in r)]
        if rows:
            out.append(dict(kind="table", h=h, head=rows[0], rows=rows[1:]))
    return out


def md_table(path, h_sub, nth=0, first=None):
    tx = Path(path).read_text(encoding="utf-8")
    c = [b for b in md_blocks(tx) if b["kind"] == "table" and h_sub.lower() in b["h"].lower()
         and (first is None or b["head"][0].lower().startswith(first.lower()))]
    return c[nth] if len(c) > nth else None


def md_codes(path, lang="dax"):
    tx = Path(path).read_text(encoding="utf-8")
    return re.findall(r"```" + lang + r"\n(.*?)```", tx, re.S)


def to_table(b, cols=None, maxc=None):
    if not b:
        return None
    head, rows = b["head"], b["rows"]
    idx = cols or list(range(len(head)))
    t = dict(head=[cl(head[i]) for i in idx if i < len(head)],
             rows=[[cl(r[i]) if i < len(r) else "" for i in idx] for r in rows])
    return t


# ---------------------------------------------------------------- Nguoi 3 outline
def parse_n3():
    tx = N3MD.read_text(encoding="utf-8")
    parts = re.split(r"^### Slide (\S+) – (.*)$", tx, flags=re.M)
    res = {}
    for i in range(1, len(parts), 3):
        num, title, body = parts[i], parts[i + 1], parts[i + 2]
        body = body.split("\n## ")[0]
        bl, notes, ket, tab = [], [], "", None
        tl = []
        for ln in body.split("\n"):
            s = ln.strip()
            if s.startswith("|"):
                tl.append(s)
            elif s.startswith("- "):
                x = s[2:].strip()
                m = re.match(r"(Thông điệp|Lời nói|Giới hạn|Lý do chọn|Kiểm chứng|Hình minh hoạ.*?|Hình|Cách làm)\s*:\s*(.*)", x)
                if m:
                    k = m.group(1)
                    if k == "Thông điệp":
                        ket = cl(m.group(2))
                    elif k.startswith("Hình"):
                        pass
                    else:
                        notes.append(k + ": " + cl(m.group(2)))
                else:
                    bl.append(cl(x))
        if tl:
            rows = [[c.strip().replace(BACKSLASH + "_", "_") for c in r.strip("|").split("|")] for r in tl]
            rows = [r for r in rows if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            tab = dict(head=[cl(c) for c in rows[0]], rows=[[cl(c) for c in r] for r in rows[1:]])
        res[num] = dict(title=title, bullets=bl, notes=notes, ket=ket, table=tab)
    return res


# ---------------------------------------------------------------- Beamer
def tex_clean(s):
    s = re.sub(r"\\note\{.*", "", s)
    for a, b in [(r"\\textbf\{([^{}]*)\}", r"\1"), (r"\\texttt\{([^{}]*)\}", r"\1"), (r"\\emph\{([^{}]*)\}", r"\1")]:
        for _ in range(3):
            s = re.sub(a, b, s)
    s = s.replace(BACKSLASH + "_", "_").replace(BACKSLASH + "%", "%").replace(BACKSLASH + "&", "&")
    s = s.replace(BACKSLASH + "allowbreak{}", "").replace(BACKSLASH + "allowbreak", "")
    s = s.replace("$" + BACKSLASH + "approx$", "≈").replace("$" + BACKSLASH + "rightarrow$", "→").replace("$" + BACKSLASH + "times$", "×")
    s = s.replace(BACKSLASH + "rightarrow", "→").replace(BACKSLASH + "times", "×").replace(BACKSLASH + "cdot", "·")
    s = s.replace(BACKSLASH + "ding{51}", "✓").replace(BACKSLASH + "ding{55}", "✗")
    s = s.replace(BACKSLASH + "chi", "χ").replace(BACKSLASH + "eta", "η").replace("^2", "²").replace(BACKSLASH + "dagger", "†").replace(BACKSLASH + "ge", "≥").replace(BACKSLASH + "le", "≤")
    s = s.replace("--", "–").replace("~", " ").replace("$", "").replace("{", "").replace("}", "")
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", s)
    return re.sub(r"\s+", " ", s).strip()


def parse_beamer():
    frames = {}
    for f in sorted((ROOT / "slides" / "sections").glob("*.tex")):
        t = f.read_text(encoding="utf-8")
        for m in re.finditer(r"\\begin\{frame\}(?:\[[^\]]*\])?\{(.*?)\}\s*\n(.*?)\\end\{frame\}", t, re.S):
            title, body = m.group(1), m.group(2)
            d = dict(file=f.name, title=title, bullets=[], table=None, cards=[], ket="", notes="")
            for it in re.findall(r"\\item\s+(.*)", body):
                d["bullets"].append(tex_clean(it))
            tm = re.search(r"\\begin\{(?:BangTC|tabular[x*]?)\}.*?\n(.*?)\\end\{(?:BangTC|tabular[x*]?)\}", body, re.S)
            if tm:
                rows = []
                for ln in tm.group(1).split("\n"):
                    ln = ln.strip()
                    if not ln or ln.startswith("\\midrule") or ln.startswith("\\toprule") or ln.startswith("\\bottomrule"):
                        continue
                    ln = re.sub(r"^\\DongNhan", "", ln)
                    ln = ln.replace(BACKSLASH + "midrule", "").split(BACKSLASH * 2)[0].strip()
                    if "&" in ln or ln:
                        rows.append([tex_clean(c) for c in ln.split("&")])
                if rows:
                    d["table"] = dict(head=rows[0], rows=rows[1:])
            for so, nhan in re.findall(r"\\So\{(.*?)\}\{(.*?)\}", body):
                d["cards"].append(dict(so=tex_clean(so), nhan=tex_clean(nhan)))
            k = re.search(r"\\KetLuan\{(.*)\}", body)
            if k:
                d["ket"] = tex_clean(k.group(1))
            n = re.search(r"\\note\{(.*)\}\s*$", body.strip().split("\\end{frame}")[0], re.S)
            if n:
                d["notes"] = tex_clean(re.sub(r"^\[[^\]]*\]\s*", "", n.group(1)))
            frames[(f.name, title)] = d
    return frames


def match_frame(frames, title, thr=0.8):
    best, r = None, 0
    for (fn, ti), d in frames.items():
        rr = difflib.SequenceMatcher(None, ti.lower(), title.lower()).ratio()
        if rr > r:
            best, r = d, rr
    return best if r >= thr else None


# ---------------------------------------------------------------- TV1
def parse_tv1():
    from docx import Document
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    d = Document(str(TV1))
    items, h = [], ""
    for el in d.element.body.iterchildren():
        if el.tag.endswith("}p"):
            p = Paragraph(el, d)
            if not p.text.strip():
                continue
            st = p.style.name
            if st.startswith("Heading"):
                h = p.text.strip()
            items.append(("p", h, p.text.strip(), st))
        elif el.tag.endswith("}tbl"):
            t = Table(el, d)
            rows = []
            for r in t.rows:
                cells = []
                for c in r.cells:
                    x = c.text.strip().replace("\n", " / ")
                    if not cells or cells[-1] != x:
                        cells.append(x)
                rows.append(cells)
            items.append(("t", h, rows, ""))
    return items


def tv1_table(items, h_sub, nth=0, cols=None):
    c = [x for x in items if x[0] == "t" and h_sub.lower() in x[1].lower()]
    if len(c) <= nth:
        return None
    rows = c[nth][2]
    idx = cols or list(range(len(rows[0])))
    return dict(head=[cl(rows[0][i]) for i in idx], rows=[[cl(r[i]) if i < len(r) else "" for i in idx] for r in rows[1:]])


def tv1_bullets(items, h_sub):
    out = []
    for x in items:
        if x[0] == "p" and h_sub.lower() in x[1].lower() and not x[3].startswith("Heading"):
            out.append(cl(x[2]))
    return out


# ---------------------------------------------------------------- hand content: Nguoi 2
SRC2 = "Báo cáo Người 2 (docx)"
N2 = {
    "s1-35": dict(cards=[dict(so="{SRC_TABLES}", nhan="bảng nguồn: 9 OLTP + 2 CRM"), dict(so="{SRC_MB} MB", nhan="dung lượng dữ liệu"),
                         dict(so="{SRC_ROWS}", nhan="dòng"), dict(so="64%", nhan="số dòng là bảng toạ độ")],
                  bullets=["Hai bộ Olist công khai: Brazilian E-Commerce và Marketing Funnel",
                           "OLTP bán hàng: 9 bảng, 1.550.922 dòng; CRM marketing: 2 bảng, 8.842 dòng",
                           "Hai nguồn gặp nhau ở seller_id: từ thu hút seller đến bán hàng"],
                  notes="Bảng geolocation có 1.000.163 dòng nhưng chỉ 19.015 mã bưu chính; cần chú ý khi chuẩn hoá và nối dữ liệu."),
    "s1-38": dict(bullets=["608 ngày (01/2017–08/2018) chiếm 99,6% số đơn", "Trung bình 163 đơn/ngày; đỉnh 1.176 đơn ngày 24/11/2017",
                           "Lô hằng ngày bằng thủ tục PostgreSQL là đủ; CDC và Kafka chỉ khi cần gần thời gian thực"],
                  ket_luan="Quy mô hiện tại phù hợp nạp theo lô hằng ngày",
                  notes="Thực nghiệm của nhóm mô phỏng nạp đầu 45.430 đơn và 11 đợt cập nhật theo tháng; không đồng nghĩa với lịch vận hành thực tế."),
    "s1-46": dict(right=["Master: customers, sellers, products", "Transaction: orders, order_items, order_payments",
                         "Interaction: order_reviews, mql, closed_deals", "Reference: geolocation, category translation"],
                  ket_luan="Bốn nhóm theo vai trò: master, giao dịch, tương tác, tham chiếu"),
    "s1-47": dict(right=["orders, order_items, order_payments", "Ví dụ: trạng thái delivered; giá 74,99 BRL", "Ghi nhận từng giao dịch, tăng theo thời gian"]),
    "s1-48": dict(right=["customers, sellers, products", "Ví dụ: bang SP; mã sản phẩm", "Ít thay đổi, làm chiều phân tích"]),
    "s1-49": dict(right=["geolocation, category translation", "Ví dụ: são paulo; health_beauty", "Bảng tra cứu, nạp khi thay đổi hoặc theo quý"]),
    "s1-50": dict(right=["order_reviews, mql, closed_deals", "Ví dụ: điểm 5; nguồn lead", "Ghi nhận phản hồi của khách và kết quả chốt deal"]),
    "s1-51": dict(right=["Hệ thống bán hàng ghi đơn, thanh toán, trạng thái giao, đánh giá", "CRM ghi lead và hợp đồng", "Hai nguồn tách biệt, nối qua seller_id"],
                  ket_luan="Hiện trạng mô hình hoá từ hai bộ dữ liệu, không phải kiến trúc nội bộ Olist"),
    "s1-52": dict(ket_luan="OLTP và CRM → Staging → ODS → DW → Data Mart → Power BI; nhãn mũi tên ghi thông tin truyền",
                  notes="Bảng tần suất đề xuất: nguồn → staging hằng ngày; staging → ODS, ODS → DW theo lô; DW → mart sau nạp kho; mart → BI sau làm mới. Staging bảo toàn dữ liệu nguồn; ODS chuẩn hoá kiểu, mã, thời gian và xử lý lỗi."),
    "s1-53": dict(right=["9 bảng OLTP và 2 bảng CRM", "7 quan hệ khoá ngoại (FK), 4 quan hệ logic: địa lý, danh mục, seller giữa hai hệ thống",
                         "order_items: khoá ghép (order_id, order_item_id)"],
                  ket_luan="Orders ở trung tâm: nối khách, dòng hàng, thanh toán, đánh giá"),
    "s1-54": dict(right=["65 trên 71 cột (91,5%) dùng trong mô hình phân tích", "Sáu cột không chuyển: geolocation.id, ba cột độ dài tên hoặc mô tả và số ảnh sản phẩm, hai cột declared_* của CRM"],
                  ket_luan="65 trường gạch chân là các cột đi sang kho"),
    "s1-55": dict(right=["Mỗi bảng nguồn nuôi một hoặc nhiều dimension và fact", "Giữ đúng grain của mỗi fact để tránh nhân đôi doanh thu khi nối dòng hàng, thanh toán, review"]),
    "s1-56": dict(table=dict(head=["Bảng cha", "Bảng con", "Khoá liên kết", "Bội số / loại"], rows=[
        ["customers", "orders", "customer_id", "1 : 0..N / FK"], ["orders", "order_items", "order_id", "1 : 0..N / FK"],
        ["orders", "order_payments", "order_id", "1 : 0..N / FK"], ["orders", "order_reviews", "order_id", "1 : 0..N / FK"],
        ["products", "order_items", "product_id", "1 : 0..N / FK"], ["sellers", "order_items", "seller_id", "1 : 0..N / FK"],
        ["customers", "geolocation", "zip prefix", "0..N : 0..N / logic"], ["sellers", "geolocation", "zip prefix", "0..N : 0..N / logic"],
        ["category_translation", "products", "product_category_name", "0..1 : 0..N / logic"], ["sellers", "closed_deals", "seller_id", "1 : 0..1 / logic"],
        ["mql", "closed_deals", "mql_id", "1 : 0..1 / FK"]]), ket_luan="", bo_hinh=True,
        notes="7 quan hệ FK và 4 quan hệ logic; liên kết seller giữa hai hệ thống không bảo đảm toàn vẹn tham chiếu vật lý."),
    "s2-02": dict(cards=[dict(so="1", nhan="Chất lượng dữ liệu"), dict(so="2", nhan="Phân bố và Pareto"), dict(so="3", nhan="Thống kê đặc trưng, ngoại lai"),
                         dict(so="4", nhan="Tương quan"), dict(so="5", nhan="Khuynh hướng và mùa vụ")],
                  notes="EDA nhận diện đặc điểm, lỗi, phân phối và mối liên hệ trước khi xây kho; kết quả quyết định quy tắc làm sạch, chiều phân tích và chỉ tiêu."),
    "s2-03": dict(right=["NULL có nghĩa: review thiếu tiêu đề 88,3%, thiếu nội dung 58,7%", "NULL là lỗi: 8 đơn delivered thiếu ngày giao",
                         "Không loại dữ liệu thiếu đồng loạt; quy tắc dựa vào vai trò nghiệp vụ"]),
    "s2-04": dict(table=dict(head=["Vấn đề", "Kết quả kiểm tra", "Hướng xử lý"], rows=[
        ["Toạ độ ngoài Brazil", "42 / 1.000.163 dòng", "Loại khỏi tính median"], ["Nhiều toạ độ mỗi zip", "17.781 / 19.015 zip (93,5%)", "Median lat/lng theo zip"],
        ["Trùng toạ độ hoàn toàn", "261.831 dòng (26,2%)", "Gom theo zip"], ["Tên thành phố lệch chuẩn", "73.440 dòng (7,3%)", "lower, unaccent, trim"],
        ["Bàn giao trước duyệt", "1.359 đơn (1,4%)", "Khoảng thời gian âm → NULL"], ["Review thiếu tiêu đề", "87.656 dòng (88,3%)", "Giữ NULL"],
        ["Deal chưa có seller trong OLTP", "462 / 842 (54,9%)", "Vẫn tạo dim_seller"]]), bo_hinh=True,
        ket_luan="45 loại kiểm tra lỗi và bất thường; xử lý và ghi nhận tại ODS", notes="Bảy dòng tiêu biểu; còn: 278 zip khách không toạ độ (0,28%), 610 sản phẩm danh mục rỗng, 4 sản phẩm nặng 0 g, 8 đơn delivered thiếu ngày giao, 775 đơn không có dòng hàng, 58.247 review thiếu nội dung."),
    "s2-05": dict(tieu_de="Lỗi định dạng và lỗi logic: số dòng và cách xử lý",
                  table=dict(head=["Lỗi", "Số dòng", "Cách xử lý"], rows=[
                      ["Tên thành phố lệch chuẩn (8.011 → 5.968 cách viết)", "73.440 (7,3%)", "lower, unaccent, trim"], ["Danh mục sản phẩm rỗng", "610 (1,9%)", "Gán unknown"],
                      ["Đơn delivered thiếu ngày giao", "8", "Gắn cờ, khoá ngày −1"], ["Bàn giao trước duyệt (thời gian âm)", "1.359 (1,4%)", "Khoảng thời gian → NULL"],
                      ["Zip khách không có toạ độ", "278 (0,28%)", "Giữ địa lý, lat/lng NULL"], ["Sản phẩm nặng 0 g", "4", "Gắn cờ; cỡ hàng Unknown"]]),
                  ket_luan="Không bỏ dữ liệu âm thầm: mỗi dòng xử lý đều có lý do"),
    "s2-06": dict(right=["Giá, phí vận chuyển, lead time lệch phải, đuôi dài", "Giá trung bình 120,65 BRL, trung vị 74,99", "Lead time trung bình 12,56 ngày, trung vị 10,22, lớn nhất 209,63"],
                  ket_luan="Trung vị mô tả giao dịch điển hình tốt hơn trung bình"),
    "s2-07": dict(right=["608 ngày trong khung 01/2017–08/2018, chiếm 99,6% số đơn", "Tăng rõ trong 2017, đi ngang từ đầu 2018", "2016 thưa (329 đơn); 09/2018 chỉ 16 đơn, 10/2018 chỉ 4 đơn"],
                  ket_luan="Dashboard dùng cửa sổ 01/2017–08/2018"),
    "s2-08": dict(right=["18/74 danh mục (24,3%) tạo 80% GMV trong 13,49 triệu BRL", "health_beauty dẫn đầu với 9,3%", "Năm danh mục đầu chiếm 39,8%"]),
    "s2-09": dict(right=["540/3.053 seller có đơn hợp lệ (17,7%) tạo 80% GMV", "Năm seller lớn nhất chỉ chiếm 7,7%", "Doanh thu không phụ thuộc một seller"]),
    "s2-11": dict(tieu_de="Thống kê đặc trưng (Python): lệch phải mạnh, review lệch trái",
                  table=dict(head=["Biến", "n", "Độ lệch chuẩn", "Độ lệch (skew)", "Độ nhọn (kurtosis)"], rows=[
                      ["Giá", "112.650", "183,63", "7,92", "120,83"], ["Phí vận chuyển", "112.650", "15,81", "5,64", "59,79"], ["Cân nặng", "112.632", "3.751,60", "3,60", "16,26"],
                      ["Thanh toán", "103.886", "217,49", "9,25", "241,83"], ["Lead time", "96.476", "9,55", "3,83", "39,31"], ["Ngày trễ", "96.476", "10,18", "2,01", "28,05"],
                      ["Điểm review", "98.673", "1,35", "−1,36", "0,51"]]),
                  ket_luan="Biến tiền và thời gian lệch phải mạnh; review lệch trái, trung vị 5",
                  notes="Từ điển nguồn gồm 71 cột, 22 cột có NULL, 7 cột có tỷ lệ rỗng trên 5%."),
    "s2-12": dict(layout="anh_tren_bang", table=dict(head=["Chỉ số", "Excel ToolPak (ảnh)", "Python (đối chiếu)"], rows=[
        ["price_total: mean / median / std", "138,219 / 85 / 204,062", "138,22 / 85,00 / 204,06"], ["lead_days: mean / std", "12,429 / 8,855", "12,43 / 8,86"],
        ["review_score: mean / std", "4,1452 / 1,2920", "4,15 / 1,29"]]),
        ket_luan="Excel ToolPak khớp Python ở cả tám chỉ số đối chiếu", notes="Mẫu 5.000 đơn trong eda_sample.xlsx, sheet du_lieu. Ảnh Excel do Người 2 gửi (3-1_toolpak_descriptive.png), đã đọc và so từng số với bảng python_doi_chieu."),
    "s2-13": dict(right=["IQR đánh dấu 45.568 lượt, Isolation Forest 26.212 lượt (200 cây, contamination 0,05)", "12.134 dòng phí vận chuyển ngoại lai; 4.899 đơn lead time ngoại lai, 76,9% giao trễ",
                         "Giữ ngoại lai hợp lệ; chỉ gắn cờ lỗi vật lý (4 sản phẩm nặng 0 g)"],
                  ket_luan="Ngoại lai phản ánh giao chậm hoặc hàng nặng thật: giữ, không xoá"),
    "s2-14": dict(table=dict(head=["Loại cặp biến", "Phương pháp", "Ví dụ kết quả"], rows=[
        ["Số – số (lệch phải)", "Spearman, dùng thứ hạng", "giá – phí vận chuyển 0,43"],
        ["Phân loại – phân loại", "χ², Cramér's V (hiệu chỉnh Bergsma), Theil's U", "cờ giao trễ – nhóm review: V = 0,403"],
        ["Phân loại – số", "Tỷ số tương quan η", "lead time – cờ giao trễ: η = 0,604"]]),
        ket_luan="Dùng Spearman, không dùng Pearson; hệ số không chứng minh nhân quả"),
    "s2-15": dict(right=["Khoảng cách – phí vận chuyển: Spearman 0,632", "Khoảng cách – lead time: Spearman 0,539", "Giá – phí vận chuyển: Spearman 0,43"],
                  ket_luan="Xa hơn thì phí và thời gian giao đều tăng, nhưng khoảng cách đi kèm vùng, loại hàng, cân nặng"),
    "s2-16": dict(right=["Điểm theo mức trễ: 4,29 (giao sớm) · 4,03 (đúng ngày) · 3,29 (trễ 1–3) · 2,10 (trễ 4–7) · 1,70 (trên 7 ngày)",
                         "Spearman: ngày trễ – review −0,176; lead time – review −0,235", "η² của review theo cờ giao trễ = 0,154: 15,4% phương sai"]),
    "s2-17": dict(right=["Nordeste trễ nhiều nhất: 12,8%; Sudeste 6,1%", "Norte có lead time dài nhất: 22,6 ngày so với 10,7 ngày ở Sudeste", "Bang MA trễ cao hơn mặt bằng chung"],
                  ket_luan="Giao trễ tập trung ở Nordeste và Norte"),
    "s2-18": dict(right=["Cờ giao trễ – nhóm review: V = 0,403, liên hệ nổi bật nhất", "Trạng thái – nhóm review: 0,221; vùng khách – vùng seller: 0,072",
                         "V và η không có dấu, không chứng minh nhân quả"]),
    "s2-19": dict(right=["8.000 MQL → 842 deal chốt → 379 seller có đơn", "462 là số deal có seller chỉ xuất hiện trong CRM, không có trong OLTP (462/842, 54,9%)",
                         "463 là số deal đã chốt nhưng chưa có đơn đầu: hai đại lượng khác nhau"],
                  ket_luan="Funnel và bán hàng chỉ giao nhau một phần: không phải lỗi cần xoá"),
    "s2-20": dict(right=["Số đơn/ngày: xu hướng 0,734, mùa vụ tuần 0,223", "Số đơn/tháng (20 tháng): xu hướng 0,948, mùa vụ 0,800", "Chỉ 20 tháng dữ liệu nên không kết luận mùa vụ theo năm"],
                  ket_luan="Xu hướng tăng rõ hơn mùa vụ; STL dùng robust=True"),
    "s2-21": dict(right=["24/11/2017: 1.176 đơn, gấp 6,6 lần trung bình 23 ngày đầu tháng 11 (178 đơn/ngày)", "GMV một ngày 152.654 BRL", "Giờ cao điểm 16h; thứ Hai nhiều đơn nhất, thứ Bảy ít nhất"],
                  notes="Cơ sở so sánh: trung bình 23 ngày đầu tháng 11/2017 (178 đơn/ngày). Nếu so với trung bình toàn kỳ (163 đơn/ngày) thì gấp 7,2 lần."),
    "s2-22": dict(table=dict(head=["Phát hiện khi khám phá", "Quyết định thiết kế"], rows=[
        ["93,5% mã bưu chính có nhiều toạ độ", "Gom toạ độ median theo zip"], ["Ngày hứa giao rộng hơn thời gian giao thực", "Thêm KPI hứa so với thực tế"],
        ["Ngoại lai hợp lệ về giá, phí, thời gian", "Giữ lại, chỉ gắn cờ lỗi vật lý"], ["NULL có nghĩa (review, ngày)", "Giữ NULL, không loại đồng loạt"],
        ["Nối dòng hàng, thanh toán, review dễ nhân doanh thu", "Đặt grain rõ cho từng fact"], ["Chỉ 20 tháng dữ liệu", "Không kết luận mùa vụ năm; dự báo chỉ chỉ hướng"]]),
        ket_luan="Sáu quyết định thiết kế đi thẳng vào ODS, dimension và fact"),
}
STATUS_N2 = "du"

# headline numbers of Nguoi 2 text go through the numbers sheet (codes in so-lieu-chot.xlsx)
CODE_SWAP = [("1.176", "{BF_ORDERS}"), ("gấp 6,6 lần", "gấp {BF_MULT} lần"), ("V = 0,403", "V = {V_LATE_REV}"), ("η = 0,604", "η = {ETA_LEAD}"),
             ("Spearman 0,632", "Spearman {RHO_DIST_FREIGHT}"), ("Spearman 0,539", "Spearman {RHO_DIST_LEAD}"), ("540/3.053", "{PARETO_SELLER}")]


def swap_codes(o):
    if isinstance(o, str):
        for a, b in CODE_SWAP:
            o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [swap_codes(x) for x in o]
    if isinstance(o, dict):
        return {k: swap_codes(v) for k, v in o.items()}
    return o


N2 = swap_codes(N2)
N2["s2-10"] = dict(
    tieu_de="Pareto bang của khách: {PARETO_STATE} bang tạo 80% GMV", hinh="figures/slide/3-3-1_pareto_bang_khach.png",
    right=["{PARETO_STATE} bang tạo 80% GMV (tích lũy 81,5%): SP, RJ, MG, RS, PR, SC, BA", "SP một mình chiếm {SP_STATE_SHARE}; ba bang đầu (SP, RJ, MG) chiếm {TOP3_STATE_SHARE}",
           "Phạm vi: đơn không Failed, 01/2017–08/2018, GMV 13.449.529,68 BRL"],
    ket_luan="Doanh thu tập trung vào bảy bang, riêng SP chiếm {SP_STATE_SHARE}",
    notes="Pareto thứ ba tính từ kho olist_dw ngày 28/11/2026: sum(price) của dw.fact_order_item, bỏ nhóm trạng thái Failed, purchase_date_key từ 20170101 đến 20180831, "
          "nối dim_customer và dim_geography lấy state_code. Mã: scripts/p13b_pareto_bang.py.")

# ---------------------------------------------------------------- hand content: Phu and self-made slides
SELF = {
    "s0-04": dict(bullets=["Mục tiêu tổng quát: xây kho dữ liệu chủ đề Quản lý đơn hàng trên bộ Olist, chạy được từ đầu đến cuối và phục vụ phân tích bằng dashboard"],
                  cards=[dict(so="1", nhan="Kho PostgreSQL, 10 dim, 6 fact"), dict(so="2", nhan="ETL một lệnh, có kiểm thử"),
                         dict(so="3", nhan="Bốn dashboard Power BI"), dict(so="4", nhan="Lakehouse và dữ liệu API"), dict(so="5", nhan="Số liệu đối chiếu được")]),
    "s0-05": dict(cards=[dict(so="{SRC_ROWS}", nhan="dòng nguồn từ hai hệ thống"), dict(so="{FACT_N}", nhan="bảng fact (cộng {DIM_N} dimension)"),
                         dict(so="{MART_VIEWS}", nhan="view ở bốn data mart"), dict(so="4", nhan="dashboard Power BI (và D8)")],
                  ket_luan="Số của kho dùng toàn bộ dữ liệu"),
    "s1-30": dict(layout="cay_kpi"),
    "s5-01": dict(table=dict(head=["Mục chấm điểm", "Nhóm đáp ứng bằng", "Slide"], rows=[['Nghiệp vụ: quy trình, điểm phân tích', 'BPMN hai quy trình, điểm phân tích A1–A10, mô hình kinh doanh, cây nghiệp vụ', '{#s1-07}, {#s1-08}, {#s1-12}, {#s1-13}'], ['Yêu cầu phân tích', 'sáu chủ điểm, mindmap, cây phân tích từng dashboard, bảng KPI', '{#s1-14}, {#s1-22}, {#s1-25}, {#s1-31}'], ['Nguồn dữ liệu', 'quy mô, tần suất cập nhật và công nghệ nạp, taxonomy, data flow (nhãn là thông tin)', '{#s1-35}, {#s1-38}, {#s1-46}, {#s1-51}, {#s1-52}'], ['ERD OLTP', 'bố cục, màu theo nhóm, gạch chân trường dùng cho OLAP', '{#s1-53}, {#s1-54}'], ['Khám phá dữ liệu', 'chất lượng, histogram và Pareto, thống kê đặc trưng, ToolPak, tương quan, khuynh hướng và mùa vụ', '{#s2-03}, {#s2-06}, {#s2-09}, {#s2-12}, {#s2-16}, {#s2-20}'], ['Kiến trúc', 'hình có logo công nghệ, vẽ theo luồng xếp tầng', '{#s2-24}, {#s2-26}'], ['ETL', 'tóm tắt hoạt động, pipeline job, before–after, SQL + Python + Power Query, ví dụ minh hoạ', '{#s2-28}, {#s2-30}, {#s2-33}, {#s2-38}, {#s2-31}'], ['Dimension', 'thống kê số dòng, phân nhóm dimension, hệ thống chiều khái niệm', '{#s2-43}, {#s2-44}, {#s2-45}'], ['Data model OLAP', 'logic (bus matrix), vật lý, màu phân biệt fact và dim', '{#s2-51}, {#s2-53}'], ['Dashboard', 'bốn dashboard, DAX cảnh báo, OLAP, dự báo, drill-through, tooltip, định dạng số; chờ chụp lại ảnh và link Publish', '{#s3-07}, {#s3-28}, {#s3-34}, {#s3-39}, {#s3-37}'], ['Hướng mở rộng', 'data lake và lakehouse, thu thập dữ liệu API, AI trong Power BI', '{#s4-05}, {#s4-16}, {#s4-22}']]), ket_luan="Đủ các mục của barem; còn chờ ảnh dashboard chụp lại và link Publish",
                  notes="Bảng đối chiếu theo nhận xét chấm điểm của thầy (attach/muctieu.jpg, chamdiem.jpg): khảo sát, ERD, khám phá dữ liệu, kiến trúc, ETL, dimension, data model, dashboard, hướng mở rộng."),
    "s2-48": dict(table=dict(head=["Thuộc tính dẫn xuất", "Nguồn", "Quy tắc"], rows=[
        ["lead_days, transit_days, approval_hours", "mốc thời gian của đơn", "chênh lệch giữa hai mốc; âm thì NULL"], ["is_late", "ngày giao thực, ngày hứa", "1 khi giao sau ngày hứa; chỉ tính đơn đã giao"],
        ["category_group", "bảng dịch danh mục", "gom 71 danh mục vào nhóm ngành (seeds)"], ["size_group (cỡ hàng)", "cân nặng, kích thước", "chia S, M, L, XL; thiếu thì Unknown"],
        ["distance_km", "toạ độ seller và khách", "công thức haversine bằng SQL"]]), ket_luan="Thuộc tính dẫn xuất tính ở tầng ODS và dim, không tính lại ở Power BI",
        notes="Nội dung tổng hợp từ docs/DW_DESIGN.md và sql/40_dw; Người 3 kiểm lại tên thuộc tính trước khi nói."),
    "s2-49": dict(table=dict(head=["Thuộc tính", "Ví dụ", "Cách sinh"], rows=[
        ["date_key", "20171124", "số nguyên yyyymmdd; -1 là Unknown"], ["Năm, quý, tháng, tuần", "2017, Q4, 11", "thủ tục SQL sinh từ lịch"], ["Thứ trong tuần, cuối tuần", "Friday", "tính từ ngày"],
        ["Ngày lễ Brazil", "Black Friday, Natal", "thư viện holidays và API BrasilAPI"], ["InWindow", "1 nếu trong 01/2017–08/2018", "cờ lọc cửa sổ dashboard"]]),
        ket_luan="dim_date có {DIM_DATE} ngày, sinh một lần bằng SQL"),
    "s2-50": dict(table=dict(head=["Fact ứng viên", "Grain", "Quyết định"], rows=[
        ["fact_order_item", "một dòng hàng của đơn", "Chọn: tính GMV, phí, sản phẩm"], ["fact_order_fulfillment", "một đơn", "Chọn: thời gian từng chặng, đúng hạn"],
        ["fact_payment", "một lần thanh toán của đơn", "Chọn: hình thức, trả góp"], ["fact_review", "một đánh giá", "Chọn: điểm, tiêu cực"],
        ["fact_lead_funnel", "một MQL", "Chọn: funnel thu hút seller"], ["fact_seller_monthly", "một seller mỗi tháng", "Chọn: hiệu suất seller, snapshot"],
        ["Fact vận chuyển theo kiện", "một kiện hàng", "Bỏ: nguồn không có dữ liệu kiện"]]), ket_luan="Sáu fact, mỗi fact một grain rõ, không nhân đôi doanh thu"),
    "s2-61": dict(layout="chart_nap", notes="Thời gian lô đầu và các đợt tăng dần lấy từ handoff/2026-11-19-etl-loi-va-api.md và bảng đợt của replay_increments."),
    "s4-02": dict(table=dict(head=["Mô hình", "Dữ liệu", "Điểm mạnh", "Điểm yếu"], rows=[
        ["Kho dữ liệu (DW)", "có cấu trúc, đã làm sạch", "truy vấn nhanh, số nhất quán", "khó mở rộng kiểu dữ liệu, tốn công mô hình"],
        ["Data lake", "mọi định dạng, giữ nguyên", "rẻ, linh hoạt", "dễ thành bãi dữ liệu, khó đảm bảo chất lượng"],
        ["Lakehouse", "lake có lớp bảng và giao dịch", "một nơi lưu, có ACID và time travel", "nhiều thành phần cần vận hành"]]),
        ket_luan="Lakehouse giữ ưu điểm lưu trữ của lake và độ tin cậy của kho"),
    "s4-03": dict(table=dict(head=["Khái niệm", "Vai trò"], rows=[
        ["Parquet", "định dạng cột, nén tốt, đọc nhanh cho phân tích"], ["Apache Iceberg", "định dạng bảng: giao dịch ACID, schema evolution, time travel"],
        ["Bronze", "dữ liệu thô từ nguồn, giữ nguyên"], ["Silver", "đã làm sạch, khử trùng, đối soát với nguồn"], ["Gold", "mô hình sao phục vụ phân tích (dbt)"]]),
        ket_luan="Bronze → Silver → Gold: mỗi tầng một mức chất lượng"),
    "s4-04": dict(table=dict(head=["Tiêu chí", "Kho PostgreSQL", "Lakehouse"], rows=[
        ["Độ trễ dữ liệu", "theo lô hằng ngày", "gần thời gian thực qua CDC"], ["Chi phí và vận hành", "một dịch vụ, nhẹ", "bảy dịch vụ, cần 4 GB RAM"],
        ["Độ tin cậy dữ liệu", "ACID, 136 kiểm thử", "ACID của Iceberg, đối soát 16/16 bảng"], ["Truy vấn", "nhanh, index và materialized view", "Trino, chậm hơn ở dữ liệu nhỏ"],
        ["Mở rộng quy mô", "giới hạn một máy", "tách lưu trữ và tính toán"], ["Lịch sử và quay lui", "SCD2 theo thiết kế", "time travel và rollback"]]),
        ket_luan="Cùng số liệu ở hai đường: với 1,56 triệu dòng, kho PostgreSQL là đủ"),
    "s4-15": dict(table=dict(head=["Khái niệm", "Vai trò"], rows=[
        ["API REST công khai", "lấy dữ liệu ngoài: dân số, lạm phát, tỷ giá, ngày lễ, thời tiết"], ["Thử lại và giới hạn tốc độ", "chịu lỗi mạng; không gọi quá mức"],
        ["Landing zone", "lưu nguyên phản hồi JSON, để dựng lại không cần gọi API"], ["Staging api", "nạp bản ghi có mã lô, rồi ODS và ghép đô thị"]]),
        ket_luan="Dữ liệu ngoài vào kho qua landing zone, staging, ODS như dữ liệu nguồn"),
}

N1_CD = {"s1-15": 0, "s1-16": 1, "s1-17": 2, "s1-18": 3, "s1-19": 4, "s1-20": 5}


def n4_circles(path, nth=0):
    b = md_table(path, "", nth, first="Vòng")
    if not b:
        return None
    circ, find = [], []
    for r in b["rows"]:
        n = r[0].strip()
        pos = r[2].replace("%", "")
        xs, ys = (pos.split("×") + ["50"])[:2]
        xl = [float(x) for x in re.findall(r"[\d.]+", xs)]
        yl = [float(y) for y in re.findall(r"[\d.]+", ys)] or [50.0]
        for x in xl:
            circ.append(dict(n=n, x=x, y=yl[0]))
            break
        find.append(dict(n=n, nhan=cl(r[1]), y=cl(r[3])))
    return dict(circles=circ, find=find)


def n4_findings(path):
    tx = Path(path).read_text(encoding="utf-8")
    b = md_table(path, "", 0, first="Nhãn")
    dec = []
    m = re.search(r"Hộp \*?Quyết định\*?.*?\n((?:\d\..*\n?)+)", tx)
    if m:
        dec = [cl(re.sub(r"^\d\.\s*", "", x)) for x in m.group(1).strip().split("\n")]
    f = [dict(nhan=cl(r[0]), so=cl(r[1]), y=cl(r[2])) for r in b["rows"]] if b else []
    return dict(find=f, decision=dec)


def n4_dax(path, nth=0):
    codes = md_codes(path, "dax")
    tx = Path(path).read_text(encoding="utf-8")
    code = codes[nth].strip() if len(codes) > nth else None
    bl = [cl(x[2:]) for x in re.findall(r"^- `[^\n]*", tx, re.M)]
    return dict(code=code, bullets=bl[:3] if bl else [])


def parse_baihoc():
    tx = (N4.parent / "bai-hoc" / "bai-hoc-slide.md").read_text(encoding="utf-8")
    parts = re.split(r"^## Slide (\d) – .*$", tx, flags=re.M)
    res = {}
    for i in range(1, len(parts), 2):
        k, body = int(parts[i]), parts[i + 1].split("## Ghi chú")[0]
        blocks = md_blocks(body)
        notes = re.search(r"\*Ghi chú người nói:\*\s*(.*)", body)
        res[k] = dict(table=blocks[0] if blocks else None, notes=cl(notes.group(1)) if notes else "")
    return res


TITLES_13C = {
 "s0-02": "Thành viên nhóm 19",
 "s0-04": "Mục tiêu: kho chạy được, 4 dashboard, 1 chủ đề mở rộng",
 "s0-05": "{SRC_ROWS} dòng nguồn → {FACT_N} fact, {MART_VIEWS} view mart, 4 dashboard",
 "s1-36": "Quy mô chi tiết (1/2): đơn, dòng hàng, thanh toán, review",
 "s2-11": "Thống kê đặc trưng (Python): giá lệch phải, review lệch trái",
 "s2-16": "Tương quan dim–fact: trễ kéo review từ {REVIEW_EARLY} xuống {REVIEW_L7}",
 "s2-21": "Mùa vụ: đỉnh Black Friday {BF_DAY} BRL một ngày",
 "s2-46": "Chiều khái niệm: phân cấp và số giá trị mỗi cấp",
 "s2-60": "Hiệu năng: star nhanh hơn OLTP {BENCH_STAR}, tra cứu {BENCH_LOOKUP}",
 "s2-61": "Dựng lại theo bước: lô đầu 15,7 giây, tổng {REBUILD_SEC} giây",
 "s3-03": "Mô hình Power BI: một mô hình sao cho 4 dashboard",
 "s3-06": "Mô hình: ngày giao, ngày chốt dùng USERELATIONSHIP",
 "s3-08": "DB1 – Câu chuyện: GMV đỉnh 11/2017, đúng hạn tụt",
 "s3-10": "DB1 – Phát hiện và quyết định: Black Friday, Sudeste",
 "s3-13": "DB2 – Câu chuyện: hứa 24,3 ngày, giao 12,5 ngày",
 "s3-14": "DB2 – Key Influencers: giao trễ đứng đầu yếu tố tiêu cực",
 "s3-19": "DB3 – Câu chuyện: Norte, Nordeste chịu phí 22–23%",
 "s3-21": "DB3 – Phát hiện và quyết định: Norte, Nordeste, hàng nhỏ",
 "s3-24": "DB4 – Câu chuyện: 8.000 MQL, 842 deal, 379 seller có đơn",
 "s3-27": "DB4 – DAX chính: tỷ lệ chốt, seller trễ, cảnh báo mẫu nhỏ",
 "s4-11": "Bài học: Silver thiếu {SILVER_MISSING} đơn mà log không báo",
 "s3-29": "OLAP – Slice và dice: theo vùng, rồi vùng và cỡ hàng",
 "s3-37": "Publish to web: bốn bước ra một liên kết công khai",
 "s3-39": "Checklist dashboard: dự báo, Key Influencers, drill-through",
 "s4-07": "Lakehouse: CDC bằng Debezium, {LAKE_SNAPSHOT} dòng snapshot",
 "s4-15": "Lý thuyết: thu thập dữ liệu qua API và landing zone",
 "s4-22": "Hướng mở rộng AI: đã dùng, Copilot, khai phá",
 "s5-02": "Bài học 1/3 – Chỉ số: mỗi KPI một định nghĩa",
 "pl-013": "Ba loại fact và hai kiểu SCD đủ cho bài toán",
 "pl-018": "Hạ tầng: bảy container có healthcheck, Iceberg REST",
 "pl-019": "Minh chứng hạ tầng: 7/7 dịch vụ khoẻ, kiểm bằng truy vấn",
 "pl-020": "Bảng Iceberg: tệp Parquet cộng metadata JSON trên MinIO",
 "pl-024": "Lineage bốn tầng: 18 nguồn, 10 dimension, 6 fact, 4 mart",
 "pl-025": "Đủ 27 bang: GMV/1.000 dân từ 53,90 (RJ) xuống 2,58 (AM)",
 "pl-027": "Thông lượng: nạp bù 2.100 sự kiện/giây, MERGE chỉ 241",
 "pl-028": "RAM đỉnh khi chạy liên tục: Spark 1.534 trên 1.536 MiB",
 "pl-029": "Kiểm thử ba lớp: 18 pytest, 71 dbt, đối soát 16 bảng",
 "pl-033": "Staging giữ giá trị API; ODS ép kiểu, ghi dòng bị loại",
 "pl-035": "Ghép luỹ kế: zip lên 96,3%, GMV lên 99,5% sau bốn tầng",
}


HAVE_CODE = """CREATE FUNCTION dw.haversine_km(lat1, lng1, lat2, lng2)
RETURNS double precision LANGUAGE sql IMMUTABLE AS $$
  SELECT 2 * 6371.0088 * asin(sqrt(least(1.0,
         power(sin(radians(lat2 - lat1) / 2), 2)
       + cos(radians(lat1)) * cos(radians(lat2))
         * power(sin(radians(lng2 - lng1) / 2), 2))))
$$;"""


def apply_p13c(out):
    """P13c: rewrite text that used to be cut with an ellipsis, move speaker scripts to the notes, fix content found while reviewing."""
    def O(i):
        return out.setdefault(i, {})

    def setf(i, key, idx, field, new):
        e = O(i)[key][idx]
        e.setdefault(field + "_full", e[field])
        e[field] = new

    for k, v in TITLES_13C.items():
        O(k)["tieu_de"] = v
    # --- stories and findings (find / decision): shorter text on the slide, the full text stays in the notes
    setf("s3-08", "find", 0, "nhan", "Hàng thẻ KPI: GMV, Orders, AOV")
    setf("s3-08", "find", 1, "y", "GMV đỉnh 1.003.862 BRL (11/2017), +52,1% so với tháng trước; từ 03/2018 đi ngang 0,85–0,99 triệu")
    setf("s3-08", "find", 3, "y", "Đúng hạn 93,2%, dưới mục tiêu 95%; 11/2017 còn 87,6%, 03/2018 còn 81,0%")
    setf("s3-10", "find", 0, "so", "1.003.862 BRL tháng 11/2017, +52,1% so với tháng trước; ngày 24/11/2017 một ngày 152.654 BRL, gấp {BF_GMV_MULT} lần GMV TB các ngày còn lại của tháng")
    O("s3-10")["decision_full"] = list(O("s3-10")["decision"])
    O("s3-10")["decision"][0] = "Chuẩn bị tồn kho và vận chuyển trước Black Friday: một ngày gấp {BF_GMV_MULT} lần GMV TB các ngày còn lại của tháng."
    setf("s3-13", "find", 0, "y", "Đúng hạn 93,2%; giao TB 12,5 ngày; review 4,09; tiêu cực {NEG_WINDOW}; khách quay lại 3,11%")
    setf("s3-13", "find", 1, "y", "Olist hứa TB 24,3 ngày, giao 12,5 ngày; đúng hạn tụt 87,6% (11/2017) và 81,0% (03/2018)")
    setf("s3-13", "find", 2, "y", "Điểm review 4,29 (giao sớm) → 1,70 (trễ trên 7 ngày); % tiêu cực 9,2% → 79,2%")
    setf("s3-13", "find", 3, "y", "Giao trễ đứng đầu: khi tình trạng giao trễ = 1, khả năng review tiêu cực tăng 5,56 lần")
    setf("s3-15", "find", 1, "so", "4,29 → 1,70 theo mức trễ; trễ chỉ 6,5% số review nhưng tạo 27,4% review tiêu cực (4.000 / 14.575, toàn bộ dữ liệu)")
    setf("s3-15", "find", 2, "so", "9,3 ngày vận chuyển, 2,9 ngày seller bàn giao, 10,3 giờ duyệt đơn (toàn bộ dữ liệu)")
    setf("s3-19", "find", 0, "y", "GMV 13,45 triệu BRL; phí 2,23 triệu, tức 16,6% giá hàng; giao TB 12,5 ngày; trễ 6,8%")
    setf("s3-19", "find", 1, "y", "10 bang phí cao nhất đều thuộc Norte hoặc Nordeste: RR 27,8%, MA 26,2%; SP thấp nhất 13,8%")
    setf("s3-19", "find", 2, "y", "Seller dồn về Đông Nam hơn khách: Sudeste khách 8,8 triệu BRL, seller 10,5 triệu")
    setf("s3-21", "find", 2, "so", "dưới 100 km → trên 1.000 km: phí TB 11,75 → 31,65 BRL, lead time 6,5 → 19,0 ngày (111.552 dòng hàng có toạ độ, không tính đơn Failed)")
    O("s3-21")["decision_full"] = list(O("s3-21")["decision"])
    O("s3-21")["decision"][0] = "Ưu tiên giao hàng và đàm phán phí ở Norte, Nordeste, bắt đầu từ MA (phí 26,2%) và RR (27,8%)."
    O("s3-21")["decision"][1] = "Cân nhắc đưa seller (hoặc kho) gần các bang xa: seller Norte chỉ tạo 5.939 BRL GMV, khách Norte mua 332.614 BRL."
    setf("s3-24", "find", 0, "y", "8.000 MQL → 842 deal (10,5%) → 379 seller có đơn (4,74% MQL)")
    setf("s3-24", "find", 1, "y", "Chốt cao nhất: unknown 16,7%, paid_search 12,3%; thấp nhất: email 3,0%, other 2,7%")
    setf("s3-24", "find", 2, "y", "Chốt TB 48,5 ngày (Social 61,0, Organic 45,9); từ chốt đến đơn đầu TB 51,9 ngày")
    setf("s3-24", "find", 3, "y", "GMV/seller: Unknown 2.526 BRL (85 seller), Organic 1.613; Email và Other là mẫu nhỏ")
    setf("s3-26", "find", 3, "so", "seller từ funnel tạo 4,99% GMV (674.005 / 13.494.401 BRL, toàn giai đoạn)")
    O("s3-26")["decision_full"] = list(O("s3-26")["decision"])
    O("s3-26")["decision"][2] = "Theo dõi seller GMV cao nhưng hay trễ (ví dụ 7d13fca1…, trễ 11,5%); 50/380 seller từ funnel trễ trên 10%."
    # --- steps of the how-to slides
    O("s3-32")["steps"] = [
        dict(t="1", d="Tạo trang DB3 Chi tiết bang, Type = Drillthrough; kéo state_code vào ô Drill through, bật Keep all filters"),
        dict(t="2", d="Đặt 5 thẻ, bảng thành phố, cột GMV theo tháng, đường thời gian giao; thêm nút Quay lại; visual tự lọc theo bang"),
        dict(t="3", d="Chuột phải một cột hoặc bong bóng của MA → Drill through; trang chi tiết MA mở ra, bộ lọc giữ nguyên")]
    O("s3-35")["steps"] = [
        dict(t="1", d="Viết measure trả mã màu, đặt trong thư mục Cảnh báo màu"),
        dict(t="2", d="Chọn visual → Format visual → ô màu cần đổi → bấm fx"),
        dict(t="3", d="Format style = Field value; chọn measure Color tương ứng → OK"),
        dict(t="4", d="Lặp lại cho mọi visual cùng chỉ số; kiểm bằng số thật")]
    O("s3-37")["steps"] = [
        dict(t="1", d="Lưu báo cáo; kiểm mọi trang không còn lỗi, giá trị khớp tài liệu measure"),
        dict(t="2", d="Home → Publish → đăng nhập Power BI → chọn My workspace"),
        dict(t="3", d="Mở app.powerbi.com → File → Embed report → Publish to web → Create embed code"),
        dict(t="4", d="Mở link trong Edge → ⋯ → Share → Create QR code, lưu ảnh QR")]
    O("s3-37")["notes"] = "Tài liệu measure: powerbi/measures.md. Ảnh QR lưu thành figures/4_qr_dashboard.png. Bước 3 đầy đủ: Embed report → Publish to web (public) → xác nhận cảnh báo → Create embed code → sao chép link."
    for r in O("s3-39")["table"]["rows"]:
        r[0] = r[0].replace("(Color …)", "(measure Color)")
    # --- ellipsis in lists
    tb = O("s3-04")["table"]
    tb["rows"][1][2] = "3–4 slicer (thời gian, vùng / bang, nhóm ngành, cỡ hàng, kênh)"
    tb["rows"][0][2] = "tên dashboard, logo, nút D1–D4 và D8, nút Đặt lại bộ lọc"
    tb["rows"][4][2] = "ghi chú dữ liệu 01/2017 – 08/2018 và đơn vị BRL, GMV không gồm đơn huỷ"
    O("s3-04")["notes"] = O("s3-04").get("notes", "") + " Vị trí các vùng theo % chiều rộng × chiều cao: " + "; ".join("%s %s" % (r[0], r[1]) for r in tb["rows"]) + "."
    full27 = list(O("s3-27")["bullets"])
    O("s3-27")["bullets"] = ["MQL to won rate: deal chốt chia số MQL (10,5% toàn funnel)", "Seller late rate: đơn trễ chia đơn đã giao của seller (6,7% toàn sàn)",
                             "Small sample warning: cảnh báo khi dưới 30 seller; có trong mô hình, chưa gắn vào trang nào của file tổng"]
    O("s3-27")["notes"] = (O("s3-27").get("notes", "") + " Bản đầy đủ: " + " | ".join(full27)).strip()
    for r in O("s1-11")["table"]["rows"]:
        r[1] = r[1].replace("email…)", "email)")
    # --- measure-group table (whole measure names, no cut)
    EX = {"DB2": "On-time rate, Late rate, Avg lead days, Avg promised days, Promised vs actual", "DB4": "MQLs, Won deals, MQL to won rate, Avg days to close",
          "Cảnh báo màu": "8 measure Color (thêm Color Late rate) và Alert text", "D8": "Population, GMV per 1000 pop, GMV USD, GMV real",
          "Chưa xếp": "thẻ KPI DB1, Orders last month, AOV last month, Seller orders"}
    for r in O("s3-36")["table"]["rows"]:
        for key, ex in EX.items():
            if r[0].startswith(key):
                r[2] = ex
    # --- right panels of the analysis-area slides (whole items)
    full = {k: list(O(k)["right"]) for k in ("s1-31", "s1-32", "s1-33", "s1-34") if "right" in O(k)}
    O("s1-31")["right"] = ["Quy mô và tăng trưởng: GMV, Orders, AOV, so tháng trước (MoM)", "Dự báo: GMV 3 tháng tới (tin cậy 95%)", "Ngành hàng: GMV, AOV, tăng trưởng YoY, Pareto A/B/C",
                           "Thị trường: GMV, tỷ trọng GMV", "Cỡ hàng và phí vận chuyển: tỷ trọng GMV, Freight ratio, AOV", "Sức khỏe vận hành: On-time rate (mục tiêu 95%), Cancel rate, Avg review"]
    O("s1-32")["right"] = ["Thời gian từng chặng: duyệt, bàn giao, vận chuyển, lead time", "Đúng hạn và lời hứa: On-time rate, Late rate, ngày hứa so với thực tế", "Hủy đơn: Cancel rate, số đơn qua từng giai đoạn",
                           "Đánh giá: Avg review, % negative, điểm khi trễ / đúng hạn", "Yếu tố đi kèm đánh giá tiêu cực: Key Influencers", "Thanh toán: Payment value, Payment share, Avg installments"]
    O("s1-33")["right"] = ["Phân bố doanh số: GMV, Orders, GMV theo bang seller", "Phí vận chuyển: Freight, Freight ratio", "Khoảng cách và thời gian giao: Avg lead days, Late rate, khoảng cách (km)",
                           "Chi tiết bang (drill-through): GMV, Orders, Freight ratio, Avg lead days, Late rate"]
    O("s1-34")["right"] = ["Funnel theo kênh: MQLs, Won deals, MQL to won rate", "Tốc độ chuyển đổi: Avg days to close, Avg days won to first sale", "Hiệu quả seller theo kênh: GMV 90 ngày đầu mỗi seller",
                           "Scorecard seller: GMV, Orders, Seller late rate, điểm đánh giá", "Chi tiết seller (drill-through): GMV, số đơn và đơn trễ theo tháng"]
    for k in ("s1-31", "s1-32", "s1-33", "s1-34"):
        O(k)["notes"] = (O(k).get("notes", "") + " Danh sách đầy đủ: " + " | ".join(full.get(k, []))).strip()
    # --- one-line conclusions
    O("s2-15")["ket_luan"] = "Xa hơn thì phí và thời gian giao đều tăng, đi kèm vùng và loại hàng"
    O("s2-15")["notes"] = O("s2-15").get("notes", "") + " Kết luận đầy đủ: xa hơn thì phí và thời gian giao đều tăng, nhưng khoảng cách đi kèm vùng, loại hàng, cân nặng."
    # --- speaker scripts moved to the notes; pictures instead of file names
    O("s2-32")["bullets"] = ["112.095 dòng hàng có khoảng cách", "555 dòng thiếu toạ độ (0,49%), vẫn giữ, khoảng cách để trống", "São Paulo – Rio de Janeiro: 360,9 km"]
    O("s2-32")["code"] = HAVE_CODE
    O("s2-32")["notes"] = O("s2-32").get("notes", "") + " Đoạn mã rút gọn từ sql/70_geo/010_geo.sql."
    O("s2-52")["bullets"] = ["Hình: bán hàng, giao hàng, trải nghiệm khách (mart_sales, mart_fulfillment, mart_cx)", "Thu hút seller (mart_acquisition) vẽ riêng, dùng chung chiều seller và ngày",
                             "Ngày, khách, seller là chiều dùng chung nên vẽ thành thanh ngang"]
    O("s2-52")["notes"] = O("s2-52").get("notes", "") + " Hình trang 2 (thu hút seller): attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/3-3-4_constellation_b.png; bản báo cáo: 3-5_data_model_logic.png, 3-5_data_mart.png."
    H = "attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/3-3-4_erd_dw_fact_"
    O("s2-55").pop("bullets", None)
    O("s2-55")["hinh"] = H + "order_item.png"
    O("s2-55")["notes"] = O("s2-55").get("notes", "") + " Hình tiêu biểu trên slide: fact_order_item. Năm hình còn lại cùng thư mục: fact_order_fulfillment, fact_payment, fact_review, fact_lead_funnel, fact_seller_monthly; mở nếu được hỏi."
    O("s2-60").pop("bullets", None)
    O("s2-60")["notes"] = O("s2-60").get("notes", "") + " Lời nói (không phóng đại): lợi ích chính của mô hình chiều là truy vấn đơn giản và số liệu nhất quán; tốc độ lớn đến từ materialized view và index chứ không từ bản thân star schema."
    O("s2-42")["table"]["head"][0] = "Bước dựng lại"
    O("s2-61").pop("layout", None)
    O("s2-61")["hinh"] = "figures/slide/3-5-3_thoi_gian_dung_lai.png"
    O("s2-61")["ket_luan"] = "Tổng {REBUILD_SEC} giây không gọi API; 11 đợt tăng dần chiếm 298,9 giây"
    # --- video demo dropped; demo is live on the published link
    O("s3-40")["bullets"] = ["Khoảng 2 phút trên link công khai và mã QR", "Thứ tự: DB1 → DB2 → DB3 → DB4, mỗi dashboard một thao tác lọc hoặc drill-through"]
    O("s3-40")["notes"] = "Link Publish to web và mã QR nằm ở slide Publish và QR."
    # --- Nguoi 4: line about teamwork
    O("s5-04")["steps"][2]["d"] = "Chia việc theo tầng (nghiệp vụ, nguồn, kho, dashboard), trao đổi qua Git: 45 CSV, hơn 50 file handoff. Khó nhất là khớp số giữa các thành viên, nên chốt một bảng số liệu chung làm chuẩn."
    O("s5-04")["notes"] = O("s5-04").get("notes", "") + " Gợi ý nội dung dòng thứ ba: xem mau-gop-y.md."
    # --- reviewed slides written by Claude Code (P13c, 4c)
    O("s2-48")["table"] = dict(head=["Thuộc tính", "Bảng", "Tính từ", "Quy tắc"], rows=[
        ["lead_days, transit_days, approval_hours", "fact_order_fulfillment", "mốc thời gian của đơn", "chênh lệch giữa hai mốc; âm thì NULL"],
        ["is_late", "fact_order_fulfillment", "ngày giao thực, ngày hứa", "1 khi đã giao và giao sau ngày hứa"],
        ["category_group", "dim_product", "danh mục sản phẩm", "gom 74 giá trị danh mục (71 từ bảng dịch nguồn, 2 bổ sung, 1 unknown) vào 13 nhóm ngành (seed)"],
        ["size_class (cỡ hàng)", "dim_product", "cân nặng (g)", "S dưới 500 g, M dưới 2 kg, L dưới 10 kg, XL từ 10 kg; thiếu hoặc 0 thì Unknown"],
        ["distance_km", "v_shipping_distance (mart)", "toạ độ seller và khách", "công thức haversine bằng SQL"]])
    O("s2-48")["ket_luan"] = "Thuộc tính dẫn xuất tính trong kho (fact, dim, view mart), không tính lại ở Power BI"
    O("s2-48")["notes"] = "Đối chiếu với sql/40_dw/030_dim_procs.sql (size_class, category_group), docs/DW_DESIGN.md và sql/70_geo/010_geo.sql. 74 giá trị danh mục gồm 71 dòng của bảng dịch nguồn, 2 dòng bổ sung (pc_gamer, portateis_cozinha_e_preparadores_de_alimentos) và giá trị unknown."
    rows = O("s2-49")["table"]["rows"]
    rows[3][0] = "Ngày lễ Brazil, Black Friday"
    rows[3][1] = "Natal; 24/11/2017"
    rows[4] = ["InWindow (chỉ trong Power BI)", "1 nếu trong 01/2017–08/2018", "cột thêm ở Power BI làm bộ lọc trang; trong kho có cờ in_window ở view mart"]
    O("s2-49")["notes"] = "Trong dw.dim_date có is_weekend, is_holiday_br, holiday_name, is_black_friday. Cột InWindow do Power BI thêm (docs/DW_DESIGN.md, mục 05/11); mart_sales có cờ in_window."
    for row in O("s4-04")["table"]["rows"]:
        row[1] = row[1].replace("136 kiểm thử", "{TESTS_DW} kiểm thử")
        row[2] = row[2].replace("bảy dịch vụ, cần 4 GB RAM", "bảy dịch vụ, chạy trong 4 GB RAM (cấu hình WSL)")
    O("s4-22")["table"]["rows"][0][2] = "dùng trên Desktop; Publish to web không hỗ trợ, bản publish thay bằng cột tỷ lệ tiêu cực theo mức trễ"
    O("s4-22")["table"]["rows"][3][1] = "RFM là mart v_customer_rfm trong kho, chưa có trên trang DB2"
    O("s4-22")["ket_luan"] = "Hai tính năng AI đã dùng; Copilot và khai phá là hướng tiếp"
    O("s4-22")["notes"] = O("s4-22").get("notes", "") + " Tài liệu Copilot: microsoft.com/power-bi/create-reports/copilot-introduction."
    return out



def build():
    frames = parse_beamer()
    n3 = parse_n3()
    items = parse_tv1()
    bh = parse_baihoc()
    slides = yaml.safe_load((ROOT / "slides-pptx" / "khung.yaml").read_text(encoding="utf-8"))["slides"]
    out, src = {}, {}

    def put(i, d, how):
        e = out.setdefault(i, {})
        for k, v in d.items():
            if v not in (None, [], "", {}) or k in ("ket_luan", "bo_hinh"):
                e[k] = v
        src[i] = how

    for s in slides:
        f = match_frame(frames, s.get("tieu_de_goc", s["tieu_de"]), 0.8 if not s["phu_luc"] else 0.95)
        if f:
            put(s["id"], dict(bullets=f["bullets"], table=f["table"], cards=f["cards"], notes=f["notes"], ket_luan=f["ket"]), "beamer")
    for s in slides:
        m = re.search(r"N3 slide (\S+?)(?:;|$)", s["nguon"])
        if m and m.group(1) in n3:
            d = n3[m.group(1)]
            put(s["id"], dict(bullets=d["bullets"], table=d["table"], notes=" ".join(d["notes"]), ket_luan=d["ket"]), "n3")
    # Nguoi 1 / TV1
    T = lambda *a, **k: tv1_table(items, *a, **k)
    tv = {
        "s1-02": dict(table=T("2.1.1")),
        "s1-04": dict(table=T("2.1.2", cols=[0, 1, 2, 4])),
        "s1-05": dict(table=T("2.1.3")),
        "s1-06": dict(table=T("2.1.4")),
        "s1-09": dict(table=T("Quy trình xử lý đơn", 0, cols=[0, 1, 3, 4])),
        "s1-11": dict(table=T("Quy trình thu hút seller", 0, cols=[0, 1, 3, 4])),
        "s1-12": dict(table=T("2.1.6", cols=[0, 1, 2, 3])),
        "s1-14": dict(table=T("2.2.1", cols=[0, 1, 2, 4])),
        "s1-21": dict(table=T("2.2.4", cols=[0, 1, 2, 4, 5])),
        "s1-23": dict(table=T("2.2.5")),
        "s1-24": dict(table=T("2.2.6")),
        "s1-26": dict(table=T("KPI bán hàng", 0, cols=[0, 2, 3, 4])),
        "s1-27": dict(table=T("KPI xử lý đơn", 0, cols=[0, 2, 3, 4])),
        "s1-28": dict(table=T("KPI thanh toán", 0, cols=[0, 2, 3, 4])),
        "s1-29": dict(table=T("KPI seller", 0, cols=[0, 2, 3, 4])),
    }
    for i, d in tv.items():
        if d["table"]:
            put(i, d, "tv1")
    cd = tv1_table(items, "2.2.1", cols=[0, 1, 2, 3, 4])
    for i, k in N1_CD.items():
        if cd and k < len(cd["rows"]):
            r = cd["rows"][k]
            put(i, dict(right=["Mục tiêu: " + r[1], "Chỉ số chính: " + r[2], "Khía cạnh: " + r[3], "Dashboard: " + r[4]]), "tv1")
    # Nguoi 2
    for i, d in N2.items():
        put(i, d, "n2")
    for i, d in SELF.items():
        put(i, d, "tay")
    # Nguoi 4
    P = lambda f: N4 / f
    for s in slides:
        m = re.search(r"Nguoi-4/(\S+\.md) \(slide (\d+)\)", s["nguon"])
        if not m:
            continue
        fn, k = m.group(1), int(m.group(2))
        i, bc = s["id"], s["bo_cuc"]
        if bc == "cau_chuyen_dashboard":
            c = n4_circles(P(fn), 0)
            if c:
                put(i, c, "n4")
        elif bc == "phat_hien_khuyen_nghi" and fn[:2] in ("02", "03", "04", "05"):
            put(i, n4_findings(P(fn)), "n4")
        elif bc == "hop_code_dax" and fn[:2] in ("02", "03", "04", "05"):
            put(i, n4_dax(P(fn)), "n4")
    f1 = P("01-tong-quan-dashboard.md")
    f6 = P("06-olap-di-sau.md")
    f7 = P("07-dax-canh-bao-measure.md")
    f8 = P("08-publish-checklist.md")
    put("s3-01", dict(table=to_table(md_table(f1, "B.", 0, first="Khối"), cols=[0, 1, 3, 4])), "n4")
    put("s3-02", dict(table=to_table(md_table(f1, "A.", 0, first="DB"), cols=[0, 2, 3, 4, 5, 6])), "n4")
    put("s3-04", dict(table=to_table(md_table(f1, "C1", 0, first="Vùng"), cols=[0, 1, 2])), "n4")
    put("s3-05", dict(bullets=["Màu: không có đỏ trong màu dữ liệu; đỏ chỉ để cảnh báo qua measure Color (xanh tốt, vàng cần chú ý, đỏ vượt ngưỡng, xám thiếu dữ liệu)",
                               "Định dạng số: rút gọn bằng Display units (13,5 triệu; 98,2K; 93,2%), luôn ghi đơn vị ở tiêu đề",
                               "Bộ lọc mức báo cáo InWindow: chỉ giữ 01/2017–08/2018 (20 tháng) cho mọi trang"],
                      cards=[dict(so="#2E9E6B", nhan="tốt"), dict(so="#E0A100", nhan="chú ý"), dict(so="#D64545", nhan="cảnh báo")]), "n4")
    cod = md_codes(f1, "dax")
    put("s3-06", dict(code=cod[0].strip() if cod else None, bullets=["Mỗi fact có một quan hệ ngày hoạt động (ngày mua)", "Các quan hệ không hoạt động (ngày giao, ngày chốt, hạn giao) bật bằng USERELATIONSHIP",
                                                                  "10 quan hệ không hoạt động chính là các ngày thứ hai, nên không có đường đi mơ hồ"]), "n4")
    OLAP_LAY = dict(layout="anh_tren_bang")
    put("s3-28", dict(layout="anh_tren_bang", table=to_table(md_table(f6, "A.", 0, first="Thao tác"), cols=[0, 3]).__class__ and
                      {"head": ["Thao tác", "Kết quả có số"], "rows": [[cl(r[0]), cl(r[3])] for r in md_table(f6, "A.", 0, first="Thao tác")["rows"][:2]]}), "n4")
    put("s3-29", dict(layout="anh_tren_bang", table={"head": ["Thao tác", "Kết quả có số"], "rows": [[cl(r[0]), cl(r[3])] for r in md_table(f6, "A.", 0, first="Thao tác")["rows"][2:4]]}), "n4")
    t6 = md_table(f6, "Slide 5", 0, first="Bước")
    put("s3-32", dict(steps=[dict(t=cl(r[0]), d=cl(r[1]) + " → " + cl(r[2])) for r in t6["rows"]] if t6 else None), "n4")
    put("s3-33", dict(table=to_table(md_table(f6, "Slide 6", 0, first="Phát hiện"), cols=[0, 1, 2])), "n4")
    put("s3-34", dict(table=to_table(md_table(f7, "A1", 0, first="Measure"), cols=[0, 1, 2])), "n4")
    t7 = md_table(f7, "A3", 0, first="Bước")
    put("s3-35", dict(steps=[dict(t=cl(r[0]), d=cl(r[1])) for r in t7["rows"]] if t7 else None), "n4")
    tb = md_table(f7, "B.", 0, first="Thư mục")
    if tb:
        grp = {}
        for r in tb["rows"]:
            if r[0].startswith("**"):
                continue
            key = cl(r[0]).split("\\")[0].strip()
            g = grp.setdefault(key, [0, cl(r[2])])
            g[0] += int(re.findall(r"\d+", r[1])[0])
        put("s3-36", dict(table=dict(head=["Nhóm", "Số measure", "Ví dụ"], rows=[[k, str(v[0]), v[1]] for k, v in grp.items()])), "n4")
    ta = md_table(f8, "A1", 0, first="Bước")
    put("s3-37", dict(steps=[dict(t=cl(r[0]), d=cl(r[1])) for r in ta["rows"]] if ta else None), "n4")
    tc = md_table(f8, "B.", 0, first="Mục checklist")
    if tc:
        drop = ("số lượng", "thanh tiêu đề", "theme", "bộ lọc inwindow", "tiêu đề mỗi đồ thị", "menu")
        rows = [[cl(r[0])] + [cl(x) for x in r[1:5]] for r in tc["rows"] if not any(r[0].lower().startswith(d) for d in drop)]
        put("s3-39", dict(table=dict(head=["Mục checklist", "DB1", "DB2", "DB3", "DB4"], rows=rows[:12]), cols_center=True), "n4")

    # source dictionary tables (huong-dan/06) for the six "Trường dữ liệu" slides
    dtx = (ROOT / "huong-dan" / "06-tu-dien-du-lieu-nguon.md").read_text(encoding="utf-8")
    dparts = re.split(r"^## `(\S+)` \(.*\)$", dtx, flags=re.M)
    dic = {}
    for k in range(1, len(dparts), 2):
        bl = [b for b in md_blocks(dparts[k + 1]) if b["kind"] == "table"]
        if bl:
            dic[dparts[k].split(".")[-1]] = bl[0]

    def dtab(name, short=False):
        b = dic[name]
        cols = [0, 1, 4] if short else [0, 1, 3, 4]
        rows = [[cl(r[i]).replace("không dùng", "không chuyển sang kho") for i in cols] for r in b["rows"]]
        head = ["Cột", "Kiểu", "Vai trò trong kho"] if short else ["Cột", "Kiểu", "% rỗng", "Vai trò trong kho"]
        extra = ""
        if len(rows) > 9 and short:
            extra = "Còn %d cột: %s." % (len(rows) - 9, ", ".join(r[0] for r in rows[9:]))
            rows = rows[:9]
        if short:
            rows = [[r[0], r[1], r[2].split(",")[0].strip()] for r in rows]   # whole text, never cut
            pre = []
            for r in rows:
                mm = re.match(r"^(\w+)\.(\w+)$", r[2])
                if mm:
                    r[2] = mm.group(2)
                    if mm.group(1) not in pre:
                        pre.append(mm.group(1))
            if pre:
                name = name + " " + chr(8594) + " " + ", ".join(pre)
        return dict(title=name, head=head, rows=rows), extra

    TF = {"s1-40": ["orders"], "s1-41": ["order_items", "order_payments"], "s1-42": ["customers", "sellers"], "s1-43": ["products", "order_reviews"],
          "s1-44": ["geolocation", "product_category_name_translation"], "s1-45": ["closed_deals", "mql"]}
    for i, names in TF.items():
        tabs, ex = [], []
        for nm in names:
            tt, e = dtab(nm, short=True)
            tabs.append(tt)
            if e:
                ex.append(nm + ": " + e)
        put(i, dict(tables=tabs, notes=" ".join(ex) + " Nguồn: huong-dan/06-tu-dien-du-lieu-nguon.md (sinh từ olist_full)."), "dict")
    # source volume tables (Beamer 01b: two overlays of one table)
    tx01b = (ROOT / "slides" / "sections" / "01b-du-lieu-nguon-erd.tex").read_text(encoding="utf-8")
    vrows = {}
    for ln in tx01b.split("\n"):
        m = re.match(r"^(?:\d+-)?((?:oltp|crm)\.[^ &]+) & .*? & ([\d.]+) & (\d+) & ([\d,]+) ", ln)
        if m:
            vrows[tex_clean(m.group(1))] = [tex_clean(m.group(1)), m.group(2), m.group(3), m.group(4)]
    order = ["oltp.orders", "oltp.order_items", "oltp.order_payments", "oltp.order_reviews", "oltp.customers", "oltp.sellers", "oltp.products",
             "oltp.geolocation", "oltp.product_category_name_translation", "crm.mql", "crm.closed_deals"]
    body = [vrows[k] for k in order if k in vrows]
    vh = ["Bảng nguồn", "Số dòng", "Số cột", "MB"]
    if len(body) == 11:
        put("s1-36", dict(table=dict(head=vh, rows=body[:4]), ket_luan="Bốn bảng giao dịch quanh đơn hàng"), "beamer-01b")
        put("s1-37", dict(table=dict(head=vh, rows=body[4:] + [["Tổng (11 bảng)", "1.559.764", "", "121,18"]]), ket_luan="Bảng toạ độ chiếm 64% số dòng nhưng chỉ có 19.015 mã bưu chính"), "beamer-01b")
    else:
        print("WARN volume rows", len(body))
    put("s1-39", dict(tieu_de="Tần suất phát sinh theo bảng và cách nạp đề xuất",
                      table=dict(head=["Bảng", "TB/ngày", "Đỉnh/ngày", "Cách nạp đề xuất"], rows=[
                          ["orders", "163,0", "1.176", "Batch tăng dần"], ["order_items", "184,7", "1.366", "Batch theo khoá ghép"], ["order_payments", "170,3", "1.214", "Batch cùng đơn"],
                          ["order_reviews", "162,7", "463", "Batch, thử lại dòng mồ côi"], ["customers", "157,5", "1.143", "Batch, SCD2"], ["sellers", "4,9", "24", "Batch"],
                          ["products", "53,7", "374", "Batch"], ["mql", "13,2", "93", "Batch"], ["closed_deals", "1,3", "22", "Batch"]]),
                      ket_luan="geolocation nạp theo quý, category_translation khi có thay đổi; còn lại hằng ngày",
                      notes="Tần suất ước lượng từ dữ liệu lịch sử (docx Người 2, mục 2.4.2); không phải lịch vận hành thực tế."), "n2")
    put("s2-27", dict(bullets=["Chép nguyên dữ liệu nguồn vào các bảng stg_* và gắn mã lô nạp", "Không làm sạch ở tầng này: giữ nguyên để đối soát với nguồn",
                               "Đối soát số dòng: nguồn 1.559.764 = staging 1.559.764 = ODS 1.559.722 cộng 42 dòng bị loại"]), "n3")
    put("s2-35", dict(right=["610 sản phẩm không có danh mục (1,9%) → gán unknown", "4 sản phẩm nặng 0 g → gắn cờ, cỡ hàng Unknown",
                             "462/842 deal chưa có seller trong OLTP → vẫn tạo dim_seller"], ket_luan="Bốn bảng before–after: sản phẩm, seller, MQL, deal"), "n2")
    put("s1-08", dict(ket_luan="Ô vàng trên BPMN: đặt, duyệt, bàn giao, giao, đánh giá, hủy, thanh toán"), "tay")
    put("s1-22", dict(ket_luan="Sáu chủ điểm, mỗi chủ điểm một nhóm câu hỏi và chiều phân tích"), "tay")
    for k, db in enumerate(("DB1", "DB2", "DB3", "DB4")):
        tb = [x for x in items if x[0] == "t" and x[1].startswith(db + " –") and x[2][0][0].startswith("Nhánh")]
        if tb:
            rows = tb[0][2][1:]
            put("s1-%d" % (31 + k), dict(right=[cl(r[0]) + ": " + cl(r[1])[:70] for r in rows[:6]]), "tv1")
    put("s3-03", dict(cards=[dict(so="{MODEL_TABLES}", nhan="bảng trong mô hình"), dict(so="{MODEL_REL}", nhan="quan hệ (25 hoạt động, 10 không hoạt động)"),
                             dict(so="{MODEL_MEAS}", nhan="measure có công thức")],
                      bullets=["Một mô hình sao dùng chung cho bốn dashboard và trang D8", "Mô hình gốc: 46 bảng, 33 quan hệ, 76 measure; file tổng thêm DimState và 24 measure"]), "n4")
    put("s3-38", dict(bullets=["Link Publish to web: [__ Phú]", "Quét mã QR để xem bốn dashboard công khai", "Khung chờ: figures/4_qr_dashboard.png"], hinh="figures/4_qr_dashboard.png"), "tay")
    put("s3-40", dict(bullets=["Khoảng 2 phút trên link công khai; có video dự phòng", "Thứ tự: DB1 → DB2 → DB3 → DB4, mỗi dashboard một thao tác lọc hoặc drill-through"],
                      notes="Link Publish to web và video dự phòng: [__ Phú]"), "tay")
    put("s5-08", dict(bullets=["Hỏi đáp"]), "tay")
    # bai hoc
    for k, i in ((1, "s5-02"), (2, "s5-03"), (3, "s5-04")):
        b = bh.get(k)
        if b and b["table"]:
            st = []
            for r in b["table"]["rows"]:
                t = cl(re.sub(r"^\d+\s+", "", r[0]))
                st.append(dict(t=t, d=cl(r[1])))
            put(i, dict(steps=st, notes=b["notes"]), "baihoc")
    b = bh.get(4)
    if b and b["table"]:
        put("s5-05", dict(cards=[dict(so=cl(r[0]), nhan=cl(r[1]).split(" (")[0]) for r in b["table"]["rows"]], notes=b["notes"]), "baihoc")
    b = bh.get(5)
    if b and b["table"]:
        put("s5-06", dict(table=dict(head=["Mảng", "Nội dung"], rows=[[cl(r[0]), cl(r[1])] for r in b["table"]["rows"]]), notes=b["notes"]), "baihoc")
    apply_p13c(out)
    from p13d_noi_dung import apply_p13d
    apply_p13d(out, cl, tex_clean)
    from p13e_noi_dung import apply_p13e
    for x in apply_p13e(out):
        print("ảnh:", x[0], "|", x[1], "->", x[2])
    for v in out.values():
        v.pop("tieu_de", None)   # titles live in khung.yaml (P13d)
    return slides, out, src


if __name__ == "__main__":
    slides, out, src = build()
    for k in list(out):
        for kk in ("table",):
            if kk in out[k] and out[k][kk] is None:
                del out[k][kk]
    yaml.SafeDumper.ignore_aliases = lambda *a: True
    OUT.write_text(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    cnt = {}
    for v in src.values():
        cnt[v] = cnt.get(v, 0) + 1
    print("ghi", OUT.name, len(out), cnt)
    miss = [s for s in slides if not s["phu_luc"] and s["id"] not in out]
    print("main slide chưa có nội dung riêng:", len(miss))
    for s in miss:
        print(" ", s["id"], s["bo_cuc"], s["trang_thai"], "|", s["tieu_de"][:55])
