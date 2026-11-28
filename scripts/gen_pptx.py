"""P13 step 2: build slides-pptx/Olist_Nhom19.pptx from khung.yaml + noi-dung.yaml + so-lieu-chot.xlsx.

Content (khung.yaml, noi-dung.yaml, so-lieu-chot.xlsx) is separate from drawing (this file).
Re-run after changing text, adding dashboard images to slides-pptx/anh-dashboard/, or editing the numbers sheet.
Writes slides-pptx/Olist_Nhom19.pptx and slides-pptx/_gen_report.json (used by scripts/kiem_tra_pptx.py).
"""
import json
import os
import re
import sys
from pathlib import Path

import openpyxl
import yaml
from PIL import Image, ImageChops, ImageFont
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SP = ROOT / "slides-pptx"
TEMPLATE = SP / "template" / "Olist_Nhom19_template.pptx"
OUT = Path(os.environ["PPTX_OUT"]) if os.environ.get("PPTX_OUT") else SP / "Olist_Nhom19.pptx"   # PPTX_OUT: write elsewhere while PowerPoint holds the file open
CACHE = SP / "_cache"
SPEC = json.loads((SP / "template" / "layout_spec.json").read_text(encoding="utf-8"))
FONT = "Arial"
TITLE_W = 11.0   # usable width (in) of the title placeholder (11.6 in minus insets, with a safety margin); titles wider than this wrap to two lines
MONO = "Consolas"

C = {k: RGBColor.from_string(v) for k, v in SPEC["mau"].items()}
WHITE = RGBColor(255, 255, 255)
GREY = C["chu_phu"]
PHAN = {0: "Mở đầu", 1: "Khảo sát", 2: "Phân tích và thiết kế", 3: "Xây dựng hệ thống", 4: "Chủ đề mở rộng", 5: "Tổng kết"}
DBCOL = {"DB1": "1F6FB2", "DB2": "F28E2B", "DB3": "2E9E6B", "DB4": "6B57A6"}

_fp = None


def fnt(pt, bold=False):
    path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(path, int(pt * 10))


def text_lines(text, width_in, pt, bold=False):
    """Greedy word wrap using real Arial metrics. Returns number of lines."""
    f = fnt(pt, bold)
    maxw = width_in * 72 * 10
    n = 0
    for para in str(text).split("\n"):
        words = para.split(" ")
        cur = ""
        lines = 1
        for w in words:
            t = (cur + " " + w).strip()
            if f.getlength(t) <= maxw or not cur:
                cur = t
            else:
                lines += 1
                cur = w
        n += lines
    return n


def text_h(text, width_in, pt, bold=False, spacing=1.2):
    return text_lines(text, width_in, pt, bold) * pt * spacing / 72


# ------------------------------------------------------------------ numbers
def load_numbers():
    ws = openpyxl.load_workbook(SP / "so-lieu-chot.xlsx")["so_lieu"]
    return {r[0]: str(r[1]) for r in ws.iter_rows(min_row=2, values_only=True) if r[0]}


NUM = load_numbers()
UNRESOLVED = []
OVERFLOWS = []


def R(s, sid=""):
    if not isinstance(s, str):
        return s
    s = s.replace("$" + chr(92) + "chi^2$", "χ²")

    def f(m):
        k = m.group(1)
        if k in NUM:
            return NUM[k]
        UNRESOLVED.append((sid, k))
        return m.group(0)
    return re.sub(r"\{([A-Z0-9_]+)\}", f, s)


# ------------------------------------------------------------------ pptx helpers
def rgb(h):
    return RGBColor.from_string(h) if isinstance(h, str) else h


def set_run(r, pt, bold=False, color=None, font=FONT, italic=False):
    r.font.size = Pt(pt)
    r.font.bold = bold
    r.font.italic = italic
    r.font.name = font
    if color is not None:
        r.font.color.rgb = rgb(color)


def add_text(sl, x, y, w, h, text, pt=18, bold=False, color=None, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=FONT,
             italic=False, name=None, bullet=False, space_after=4):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = anchor
    lines = text if isinstance(text, list) else [text]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        txt = ("•  " + ln) if bullet else ln
        if isinstance(ln, tuple):
            txt = ln[0]
        r = p.add_run()
        r.text = txt
        set_run(r, pt, bold, color if color is not None else C["chu"], font, italic)
    return tb


def add_rich(sl, x, y, w, h, parts, pt=18, color=None, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=6):
    """parts: list of paragraphs, each a list of (text, bold) runs."""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = anchor
    for i, runs in enumerate(parts):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        for t, b in runs:
            r = p.add_run()
            r.text = t
            set_run(r, pt, b, color if color is not None else C["chu"])
    return tb


def add_box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, lw=1.0, dash=False):
    s = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(lw)
        if dash:
            from pptx.enum.dml import MSO_LINE
            s.line.dash_style = MSO_LINE.DASH
    s.shadow.inherit = False
    return s


def box_text(s, text, pt=18, bold=False, color=None, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font=FONT):
    tf = s.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.04)
    tf.vertical_anchor = anchor
    lines = text if isinstance(text, list) else [text]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = ln
        set_run(r, pt, bold, color if color is not None else C["chu"], font)


def arrow(sl, x1, y1, x2, y2, color="6F55A8", w=1.75):
    c = sl.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)
    return c


def circle_num(sl, cx, cy, n, d=0.4, fill="6F55A8", pt=14):
    s = add_box(sl, cx - d / 2, cy - d / 2, d, d, fill=fill, line="FFFFFF", shape=MSO_SHAPE.OVAL, lw=1.5)
    box_text(s, str(n), pt, True, "FFFFFF")
    s.text_frame.margin_left = s.text_frame.margin_right = 0
    return s


# ------------------------------------------------------------------ tables
def set_cell(cell, text, pt=14, bold=False, color=None, fill=None, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE):
    cell.margin_left = cell.margin_right = Inches(0.08)
    cell.margin_top = cell.margin_bottom = Inches(0.03)
    cell.vertical_anchor = anchor
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = str(text)
    set_run(r, pt, bold, color if color is not None else C["chu"])
    if fill is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(fill)
    else:
        cell.fill.background()


def cell_border(cell, color="E2D9F3", w=9525):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for e in tcPr.findall(qn(tag)):
            tcPr.remove(e)
    for tag in ("a:lnL", "a:lnR"):
        ln = tcPr.makeelement(qn(tag), {"w": "0"})
        ln.append(ln.makeelement(qn("a:noFill"), {}))
        tcPr.insert(0, ln)
    for tag in ("a:lnT", "a:lnB"):
        ln = tcPr.makeelement(qn(tag), {"w": str(w)})
        sf = ln.makeelement(qn("a:solidFill"), {})
        sf.append(sf.makeelement(qn("a:srgbClr"), {"val": color}))
        ln.append(sf)
        tcPr.insert(0, ln)


def column_min_widths(head, rows, pt):
    """Smallest width (in) per column so that no word is split: header bold, first column bold, other cells regular."""
    fb, fr = fnt(pt, True), fnt(pt, False)
    req = []
    for j in range(len(head)):
        body = [r[j] if j < len(r) else "" for r in rows]
        lw = max([fb.getlength(w) for w in str(head[j]).split(" ")] + [(fb if j == 0 else fr).getlength(w) for c_ in body for w in str(c_).split(" ")] + [0]) / 720
        req.append(max(0.9, lw + 0.2))
    return req


def col_widths(head, rows, total, pt):
    n = len(head)
    wts = []
    for j in range(n):
        longest = max([len(str(head[j]))] + [len(str(r[j])) if j < len(r) else 0 for r in rows])
        wts.append(max(6, min(longest, 46)) ** 0.85)
    s = sum(wts)
    ws = [total * w / s for w in wts]
    req = column_min_widths(head, rows, pt)
    for _ in range(6):
        ws = [max(a, b) for a, b in zip(ws, req)]
        extra = sum(ws) - total
        if extra <= 0.001:
            break
        free = [j for j in range(n) if ws[j] > req[j] + 0.01]
        if not free:
            break
        room = sum(ws[j] - req[j] for j in free)
        for j in free:
            ws[j] -= extra * (ws[j] - req[j]) / room
    k = total / sum(ws)
    return [w * k for w in ws]


def row_heights(head, rows, ws, pt):
    def rh(cells, bold=False):
        hh = max(text_h(str(c), w - 0.2, pt, bold) for c, w in zip(cells, ws))
        return max(0.36, hh + 0.12)
    return rh(head, True), [rh(r) for r in rows]


def split_rows(head, rows, ws, pt, max_h):
    hh, rhs = row_heights(head, rows, ws, pt)
    chunks, cur, tot = [], [], hh
    for r, h in zip(rows, rhs):
        if cur and tot + h > max_h:
            chunks.append(cur)
            cur, tot = [], hh
        cur.append(r)
        tot += h
    if cur:
        chunks.append(cur)
    return chunks or [[]]


def draw_table(sl, x, y, w, head, rows, pt=14, hl_first_col=False, center_cols=(), col_fill=None, name="Bảng", sid="", stretch_to=None, cell_fill=None):
    ws = col_widths(head, rows, w, pt)
    hh, rhs = row_heights(head, rows, ws, pt)
    if stretch_to and rows:
        extra = min(max(0.0, stretch_to - hh - sum(rhs)) / (len(rows) + 1), 0.5)
        hh, rhs = hh + extra, [r_ + extra for r_ in rhs]
    gf = sl.shapes.add_table(len(rows) + 1, len(head), Inches(x), Inches(y), Inches(w), Inches(hh + sum(rhs)))
    gf.name = name
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    for a in ("bandRow", "firstRow"):
        tblPr.set(a, "0")
    sid_el = tblPr.find(qn("a:tableStyleId"))
    if sid_el is not None:
        sid_el.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for j, wj in enumerate(ws):
        tbl.columns[j].width = Inches(wj)
    tbl.rows[0].height = Inches(hh)
    for j, h in enumerate(head):
        set_cell(tbl.cell(0, j), R(h, sid), pt, True, "FFFFFF", fill=C["chu_dam"], align=PP_ALIGN.CENTER if j in center_cols else PP_ALIGN.LEFT)
    for i, r in enumerate(rows, 1):
        tbl.rows[i].height = Inches(rhs[i - 1])
        for j in range(len(head)):
            v = r[j] if j < len(r) else ""
            fill = "FDF0DA" if i % 2 == 0 else None
            if col_fill and j in col_fill:
                fill = col_fill[j]
            if cell_fill and (i - 1, j) in cell_fill:
                fill = cell_fill[(i - 1, j)]
            set_cell(tbl.cell(i, j), R(v, sid), pt, bold=(j == 0 and hl_first_col), fill=fill, align=PP_ALIGN.CENTER if j in center_cols else PP_ALIGN.LEFT)
            cell_border(tbl.cell(i, j))
    return gf, hh + sum(rhs)


# ------------------------------------------------------------------ images
IMG_REPORT = []


def find_image(tok):
    tok = tok.strip()
    if not tok or tok == "-" or tok.startswith("[__]"):
        return None
    for base in (ROOT, SP, ROOT / "figures"):
        p = base / tok
        if p.exists():
            return p
    return None


def split_hinh(h):
    if not h or h == "-":
        return []
    parts = re.split(r",\s+(?=attach/|figures/|anh-dashboard/|report/|\[__\])", h)
    return [x.strip() for x in parts if x.strip()]


def want_name(tok):
    tok = tok.replace("[__]", "").strip()
    return Path(tok).name


def trim_white(p):
    """Crop the near-white border of a picture (kept in _cache) so the content, not the margin, fills the box. Returns the path to use."""
    try:
        im = Image.open(p)
        if im.mode in ("RGBA", "LA", "P"):
            rgba = im.convert("RGBA")
            bgim = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
            bgim.alpha_composite(rgba)
            rgb_ = bgim.convert("RGB")
        else:
            rgb_ = im.convert("RGB")
        diff = ImageChops.difference(rgb_, Image.new("RGB", rgb_.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 14 else 0)
        box = diff.getbbox()
        if not box:
            return p
        w, h = rgb_.size
        mx, my = int(w * 0.012) + 2, int(h * 0.012) + 2
        box = (max(0, box[0] - mx), max(0, box[1] - my), min(w, box[2] + mx), min(h, box[3] + my))
        if (box[2] - box[0]) > w * 0.94 and (box[3] - box[1]) > h * 0.94:
            return p
        CACHE.mkdir(exist_ok=True)
        q_ = CACHE / ("trim_" + re.sub(r"[^A-Za-z0-9_.-]", "_", p.stem)[:50] + "_%d.png" % int(p.stat().st_mtime))
        if not q_.exists():
            rgb_.crop(box).save(q_, optimize=True)
        return q_
    except Exception:
        return p


def put_image(sl, tok, bx, by, bw, bh, sid, place_name=None):
    """Fit image into the box; draw a waiting frame if file is missing. Returns (x,y,w,h) used."""
    p = find_image(tok)
    if p is None:
        nm = want_name(tok)
        if ("anh-dashboard" in tok or nm.startswith("4_")) and "qr" not in nm:
            ww, hh = min(bw, bh * 16 / 9), min(bh, bw * 9 / 16)
            bx, by, bw, bh = bx + (bw - ww) / 2, by + (bh - hh) / 2, ww, hh
        s = add_box(sl, bx, by, bw, bh, fill="F4F0FB", line="6F55A8", dash=True, lw=1.5)
        s.name = "KHUNG CHỜ " + nm
        box_text(s, ["Khung chờ ảnh", nm, "Thả file đúng tên vào slides-pptx/anh-dashboard/ rồi chạy lại gen_pptx.py"], 18, False, "6F55A8")
        s.text_frame.paragraphs[1].runs[0].font.bold = True
        s.text_frame.paragraphs[2].runs[0].font.size = Pt(14)
        IMG_REPORT.append(dict(id=sid, file=nm, status="cho"))
        return bx, by, bw, bh
    p0 = p
    p = trim_white(p)
    im = Image.open(p)
    iw, ih = im.size
    sc = min(bw / (iw / 100), bh / (ih / 100))  # inches per 100 px
    w, h = iw / 100 * sc, ih / 100 * sc
    ppi = iw / w
    src = p
    if ppi > 320:
        CACHE.mkdir(exist_ok=True)
        tw = int(w * 300)
        q = CACHE / (re.sub(r"[^A-Za-z0-9_.-]", "_", p.stem)[:60] + "_%d.png" % tw)
        if not q.exists():
            im2 = im.convert("RGBA" if im.mode in ("RGBA", "P", "LA") else "RGB")
            im2 = im2.resize((tw, int(tw * ih / iw)), Image.LANCZOS)
            im2.save(q, optimize=True)
        src = q
        ppi = 300
    x, y = bx + (bw - w) / 2, by + (bh - h) / 2
    pic = sl.shapes.add_picture(str(src), Inches(x), Inches(y), Inches(w), Inches(h))
    pic.name = "Ảnh " + p0.name
    IMG_REPORT.append(dict(id=sid, file=p0.name, status="co", ppi=round(ppi), px=[iw, ih], in_w=round(w, 2)))
    return x, y, w, h


# ------------------------------------------------------------------ slide scaffolding
class Deck:
    def __init__(self):
        self.prs = Presentation(str(TEMPLATE))
        self.L = {l.name: l for l in self.prs.slide_layouts}
        self.items = []  # (slide, meta)
        self.total = 0

    def new(self, layout, meta):
        sl = self.prs.slides.add_slide(self.L[layout])
        ph = {p.placeholder_format.idx: p for p in sl.placeholders}
        names = {d["ten"]: ph.get(d["idx"]) for d in SPEC["layouts"][layout]}
        self.items.append((sl, meta))
        return sl, names


def fill_ph(ph, text, pt=None, bold=None):
    if ph is None:
        return
    ph.text_frame.text = text
    if pt or bold is not None:
        for p in ph.text_frame.paragraphs:
            for r in p.runs:
                if pt:
                    r.font.size = Pt(pt)
                if bold is not None:
                    r.font.bold = bold


def drop_ph(names, *keys):
    for k in keys:
        ph = names.get(k)
        if ph is not None:
            ph._element.getparent().remove(ph._element)


def short_nguon(s):
    s = re.sub(r"\[[^\]]*\]", "", s).replace("`", "")
    s = re.sub(r";?\s*số:\s*", "; ", s).replace("(chờ Người 2)", "")
    s = s.replace("slides-pptx/nop/Nguoi-4/", "").replace("slides-pptx/nop/bai-hoc/", "")
    s = re.sub(r"\(slide \d+\)", "", s)
    s = re.sub(r"[;,]\s*[;,]", ";", s)
    s = re.sub(r"[;,]\s*(?:figures|hinh)/?\s*$", "", s.strip())
    s = re.sub(r"\s+", " ", s).strip(" ;,.")
    if len(s) > 150:
        cut = s[:150]
        s = cut[:cut.rfind("; ")] if "; " in cut else cut[:cut.rfind(" ")]
    return s


def cont_title(title):
    """Title of a continuation slide: full title + (tiếp) when it fits one line, else the part before the colon, else whole words."""
    def ok(x):
        return fnt(28, True).getlength(x) / 720 <= TITLE_W
    if ok(title + " (tiếp)"):
        return title + " (tiếp)"
    head = title.split(":")[0].strip()
    if ":" in title and ok(head + " (tiếp)"):
        return head + " (tiếp)"
    words = head.split(" ")
    while len(words) > 3 and not ok(" ".join(words) + " (tiếp)"):
        words.pop()
    return " ".join(words) + " (tiếp)"


def frame(deck, s, c, layout, has_kl, kind="noi_dung"):
    """Create slide with common placeholders (muc, tieu_de, phan, ket_luan). Returns (slide, names)."""
    sid = s["id"]
    title = R(c.get("tieu_de", s["tieu_de"]), sid)
    if s.get("_parts", 1) > 1 and not re.search(r"\(\d+/\d+\)\s*$", title):
        title = "%s (%d/%d)" % (title, s["_k"] + 1, s["_parts"])
    sl, names = deck.new(layout, dict(s=s, title=title))
    fill_ph(names.get("muc"), s["muc_nho"] if not s["phu_luc"] else s["muc_nho"])
    fill_ph(names.get("tieu_de"), title)
    fill_ph(names.get("phan"), "Phụ lục" if s["phu_luc"] else "Phần %d · %s" % (s["phan"], PHAN[s["phan"]]))
    kl = R(c.get("ket_luan_final", ""), sid)
    if has_kl and kl:
        fill_ph(names.get("ket_luan"), kl)
    else:
        drop_ph(names, "ket_luan")
    return sl, names


def add_source_and_notes(deck, sl, s, c, y=6.78):
    src = R(c.get("nguon_hien_thi", ""), s["id"])   # only a real data/document source for the audience, never an internal file name
    if src and not s["phu_luc"]:
        add_text(sl, 0.6, y, 11.0, 0.24, "Nguồn: " + src, pt=11, color=GREY, name="Nguồn")
    notes = []
    if c.get("notes"):
        notes.append(R(c["notes"], s["id"]))
    if c.get("situation"):
        notes.append("Tình huống: " + c["situation"])
    if s.get("ghi_chu"):
        notes.append(R(s["ghi_chu"], s["id"]))
    if s.get("y") and not s["phu_luc"]:
        notes.append("Ý chính: " + R(s["y"], s["id"]))
    if s.get("nguon"):
        notes.append("Nguồn nội bộ: " + short_nguon(s["nguon"]))
    notes.append("Người nói: %s · mức %s · %s giây" % (s["nguoi"], s["cach"], s["giay"]))
    sl.notes_slide.notes_text_frame.text = "\n".join(notes)


def area(has_kl, kind="noi_dung"):
    if kind == "hinh":
        return (0.6, 1.6, 12.133, 4.1 if has_kl else 4.95)
    return (0.6, 1.65, 12.133, 4.35 if has_kl else 5.0)


# ------------------------------------------------------------------ renderers
def r_bia(deck, s, c):
    sl, n = deck.new("BIA", dict(s=s, title=s["tieu_de"]))
    fill_ph(n["mon_hoc"], "Kho dữ liệu và Kinh doanh thông minh · MI4214 · Mã lớp 174394")
    fill_ph(n["tieu_de"], "OLIST")
    fill_ph(n["phu_de"], "Xây dựng kho dữ liệu Quản lý đơn hàng: từ hai hệ thống nguồn đến bộ dashboard Power BI")
    fill_ph(n["nhom"], "Nhóm 19")
    fill_ph(n["giang_vien"], "ThS. Nguyễn Danh Tú")
    sl.notes_slide.notes_text_frame.text = "Chủ đề: " + R(s["tieu_de"], s["id"]) + "\nNgười nói: Phú"
    return sl


MEMBERS = [("Phạm Thị Phương Anh", "20237414"), ("Nguyễn Thị Thanh Hiền", "20237433"), ("Đỗ Thị Hồng Lê", "20237454"),
           ("Lương Hồng Phúc", "20237474"), ("Trần Thanh Phú", "20237473")]
ROLES = ["Phú: mở đầu, chủ đề mở rộng (Lakehouse, API, D8), kết luận", "Người 1: khảo sát 2.1–2.3 (nghiệp vụ, yêu cầu, KPI)",
         "Người 2: dữ liệu nguồn, ERD, khám phá dữ liệu", "Người 3: kiến trúc, ETL, chiều, data model", "Người 4: dashboard DB1–DB4, OLAP, bài học"]


def r_thanh_vien(deck, s, c):
    sl, n = frame(deck, s, c, "NOI_DUNG", False)
    drop_ph(n, "noi_dung")
    bw, x0 = 9.4, (13.333 - 9.4) / 2
    for i, (nm, mssv) in enumerate(MEMBERS):
        y = 1.85 + i * 0.98
        add_box(sl, x0, y, bw, 0.8, fill="F4F0FB")
        circle_num(sl, x0 + 0.5, y + 0.4, i + 1, 0.5, "F2C46D" if i == 4 else "6F55A8", 18)
        add_text(sl, x0 + 1.05, y, bw - 1.2, 0.8, "%s – %s" % (nm, mssv), 22, True, C["chu_dam"], anchor=MSO_ANCHOR.MIDDLE)
    add_source_and_notes(deck, sl, s, c)
    return sl


def r_muc_luc(deck, s, c):
    sl, n = frame(deck, s, c, "NOI_DUNG", False)
    drop_ph(n, "noi_dung")
    items = [("01", "Khảo sát", "Nghiệp vụ, yêu cầu phân tích, hệ thống dữ liệu, ERD"), ("02", "Phân tích & thiết kế", "EDA, kiến trúc, ETL, OLTP → OLAP, mô hình"),
             ("03", "Xây dựng hệ thống", "DB1–DB4, DAX, OLAP, publish"), ("04", "Chủ đề mở rộng", "Lakehouse, thu thập API, D8"),
             ("05", "Tổng kết", "Đối chiếu yêu cầu, bài học, hướng phát triển")]
    for i, (no, t, d) in enumerate(items):
        x = 0.6 + i * 2.475
        add_box(sl, x, 1.75, 2.23, 4.6, fill="6B57A6" if i == 0 else "F4F0FB")
        fg = "FFFFFF" if i == 0 else C["chu_dam"]
        add_text(sl, x, 2.1, 2.23, 0.9, no, 44, True, "F2C46D" if i == 0 else C["tim_chu"], PP_ALIGN.CENTER)
        add_text(sl, x + 0.1, 3.15, 2.03, 0.9, t, 20, True, fg, PP_ALIGN.CENTER)
        add_text(sl, x + 0.1, 4.2, 2.03, 2.0, d, 18, False, "FFFFFF" if i == 0 else GREY, PP_ALIGN.CENTER)
    add_source_and_notes(deck, sl, s, c)
    return sl


def r_chuyen_phan(deck, s, c):
    sl, n = deck.new("CHUYEN_PHAN", dict(s=s, title=s["tieu_de"]))
    t = R(c.get("tieu_de", s["tieu_de"]), s["id"])
    head, _, rest = t.partition(":")
    head = head.strip()
    pt = 40
    while pt > 28 and fnt(pt, True).getlength(head) / 720 > 5.8:
        pt -= 2
    fill_ph(n["so_phan"], "PHẦN %d" % s["phan"] if s["phan"] else "MỞ ĐẦU")
    fill_ph(n["tieu_de"], head, pt=pt)
    sub = rest.strip() or R(s["y"], s["id"])
    fill_ph(n["noi_dung"], "→ " + sub if sub else "")
    sl.notes_slide.notes_text_frame.text = "Người nói: %s · %s giây" % (s["nguoi"], s["giay"])
    return sl


def r_cam_on(deck, s, c):
    sl, n = deck.new("CAM_ON", dict(s=s, title=s["tieu_de"]))
    fill_ph(n["tieu_de"], "Cảm ơn thầy và các bạn đã lắng nghe")
    fill_ph(n["noi_dung"], "Hỏi đáp")
    sl.notes_slide.notes_text_frame.text = "Người nói: Phú"
    return sl


def bullets_block(sl, x, y, w, h, items, pt=18, color=None, bold_nums=False, space_pt=8):
    """Draw bullets; returns height used."""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_pt)
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(int(Inches(0.28))))
        pPr.set("indent", str(-int(Inches(0.28))))
        bu = pPr.makeelement(qn("a:buChar"), {"char": "•"})
        pPr.append(bu)
        pieces = re.split(r"(\d[\d.,/]*%?)", it) if bold_nums else [it]
        for k_, piece in enumerate(pieces):
            if not piece:
                continue
            r = p.add_run()
            r.text = piece
            set_run(r, pt, bool(bold_nums and k_ % 2 == 1), color if color is not None else C["chu"])
    used = sum(text_h(it, w - 0.4, pt) + 8 / 72 for it in items)
    if used > h + 0.05:
        OVERFLOWS.append("danh sách gạch đầu dòng cần %.2f in > %.2f in: %s" % (used, h, items[0][:50]))
    return used


def chunk_bullets(items, w, pt, max_h):
    chunks, cur, tot = [], [], 0
    for it in items:
        h = text_h(it, w - 0.4, pt) + 8 / 72
        if cur and tot + h > max_h:
            chunks.append(cur)
            cur, tot = [], 0
        cur.append(it)
        tot += h
    if cur:
        chunks.append(cur)
    return chunks


def r_text(deck, s, c, bullets, tail_kl=True):
    has_kl = bool(c.get("ket_luan_final"))
    lay = "PHU_LUC" if s["phu_luc"] else ("NOI_DUNG_KL" if has_kl else "NOI_DUNG")
    x, y, w, h = area(has_kl and not s["phu_luc"])
    pt = 18
    for cand in (24, 22, 20):
        if len(chunk_bullets(bullets, w, cand, h * 0.8)) == 1:
            pt = cand
            break
    chunks = chunk_bullets(bullets, w, pt, h - 0.2) or [[]]
    out = []
    for k, ch in enumerate(chunks):
        sx = dict(s)
        sx["_cont"] = k > 0
        sx["_parts"], sx["_k"] = len(chunks), k
        sl, n = frame(deck, sx, c, lay, has_kl)
        drop_ph(n, "noi_dung")
        used_text = sum(text_h(it, w - 0.4, pt) for it in ch)
        sp = max(8, min(30, (0.64 * h - used_text) / max(1, len(ch)) * 72)) if len(chunks) == 1 else 8   # spread so the block covers about two thirds
        bullets_block(sl, x, y + 0.1, w, h, ch, pt, space_pt=sp)
        add_source_and_notes(deck, sl, s, c)
        out.append(sl)
    return out


def right_panel(sl, x, y, w, h, items, pt=18):
    box = add_box(sl, x, y, w, h, fill="F4F0FB")
    bullets_block(sl, x + 0.15, y + 0.12, w - 0.3, h - 0.2, items, pt, bold_nums=True)
    return box


DENSE = ("kien_truc", "erd", "erd_mapping", "so_do", "heatmap", "chieu_khai_niem", "pipeline", "bpmn", "mindmap", "hinh", "anh_cong_cu", "nhanh_taxonomy", "cay_taxonomy")


def img_mode(s, text):
    """Picture layout from the amount of text: full width (dense diagram or at most one short sentence), light (text about 31%), heavy (about 36%)."""
    if not text:
        return "full"
    total = sum(len(x) for x in text)
    if s["bo_cuc"] in DENSE:
        return "full"
    if len(text) <= 1 and total <= 110:
        return "full"
    if len(text) <= 3 and total <= 240:
        return "light"
    return "heavy"


def r_image(deck, s, c, toks, right=None, mode="full"):
    has_kl = bool(c.get("ket_luan_final"))
    if right:
        sl, n = frame(deck, s, c, "HAI_COT_KL" if has_kl else "NOI_DUNG", has_kl)
        drop_ph(n, "cot_trai", "noi_dung")
        H = 4.35 if has_kl else 5.0
        tw = 3.75 if mode == "light" else 4.4
        right_panel(sl, 0.6, 1.65, tw, H, right, 18)
        ix = 0.6 + tw + 0.25
        iw, ih, iy = 12.733 - ix, H, 1.65
        if len(toks) >= 2:
            half = (iw - 0.2) / 2
            for j, t_ in enumerate(toks[:2]):
                put_image(sl, t_, ix + j * (half + 0.2), iy, half, ih, s["id"])
        elif toks:
            put_image(sl, toks[0], ix, iy, iw, ih, s["id"])
    else:
        lay = "HINH_KL" if has_kl else "HINH"
        sl, n = frame(deck, s, c, lay, has_kl, "hinh")
        bx, by, bw, bh = 0.6, 1.55, 12.133, (4.5 if has_kl else 5.15)
        if len(toks) >= 2:
            half = (bw - 0.2) / 2
            for j, t_ in enumerate(toks[:2]):
                put_image(sl, t_, bx + j * (half + 0.2), by, half, bh, s["id"])
        elif toks:
            put_image(sl, toks[0], bx, by, bw, bh, s["id"])
        if c.get("caption"):
            fill_ph(n.get("chu_thich"), c["caption"])
        else:
            drop_ph(n, "chu_thich")
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_cards(deck, s, c, cards, bullets=None):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    k = len(cards)
    gap = 0.3
    w = (12.133 - gap * (k - 1)) / k
    tall = not bullets
    big = (54 if tall else 44) if k <= 4 else 36
    ch = 3.5 if tall else 2.15
    for i, cd in enumerate(cards):
        x = 0.6 + i * (w + gap)
        add_box(sl, x, 1.8, w, ch, fill="F4F0FB")
        add_box(sl, x + 0.35, 1.8, w - 0.7, 0.07, fill="F2C46D" if i % 2 else "6F55A8", shape=MSO_SHAPE.RECTANGLE)
        so = R(cd["so"], s["id"])
        add_text(sl, x, 2.0, w, 0.85 + (0.8 if tall else 0), so, (big if len(so) <= 5 or not tall else (44 if len(so) <= 8 else 32)) if len(so) < 9 else 32, True, C["chu_dam"], PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
        add_text(sl, x + 0.1, 2.95 + (0.95 if tall else 0), w - 0.2, 0.95 + (0.5 if tall else 0), R(cd["nhan"], s["id"]), 20 if tall else 18, False, GREY, PP_ALIGN.CENTER)
    if bullets:
        bullets_block(sl, 0.6, 4.15, 12.133, 1.9 if has_kl else 2.6, [R(b, s["id"]) for b in bullets])
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_table(deck, s, c, t, img_tok=None):
    has_kl = bool(c.get("ket_luan_final"))
    head = [R(h, s["id"]) for h in t["head"]]
    rows = [[R(x, s["id"]) for x in r] for r in t["rows"]]
    lay = "PHU_LUC" if s["phu_luc"] else ("NOI_DUNG_KL" if has_kl else "NOI_DUNG")
    x, y, w, h = area(has_kl and not s["phu_luc"])
    pt = 14
    ws = col_widths(head, rows, w, 14)
    chunks = split_rows(head, rows, ws, 14, h - 0.15)
    if len(chunks) == 1:
        for cand in (18, 16):
            ws_ = col_widths(head, rows, w, cand)
            if len(split_rows(head, rows, ws_, cand, h - 0.3)) == 1 and sum(row_heights(head, rows, ws_, cand)[1]) + row_heights(head, rows, ws_, cand)[0] <= h - 0.35:
                pt = cand
                break
    else:
        relaxed = split_rows(head, rows, ws, 14, h + (0.15 if has_kl else 0.45) - 0.15)
        if len(relaxed) < len(chunks):
            chunks = relaxed
        elif len(chunks) == 2:
            half = (len(rows) + 1) // 2
            chunks = [rows[:half], rows[half:]]
    out = []
    for k, ch in enumerate(chunks):
        sx = dict(s)
        sx["_cont"] = k > 0
        sx["_parts"], sx["_k"] = len(chunks), k
        sl, n = frame(deck, sx, c, lay, has_kl)
        drop_ph(n, "noi_dung")
        draw_table(sl, x, y + 0.05, w, head, ch, pt, hl_first_col=True, center_cols=(1, 2, 3, 4) if c.get("cols_center") else (), sid=s["id"],
                   stretch_to=0.72 * h)
        add_source_and_notes(deck, sl, s, c)
        out.append(sl)
    return out


def min_table_width(head, rows, pt=14):
    """Smallest width (in) at which no word of the table is split."""
    return sum(column_min_widths(head, rows, pt))


def r_tables2(deck, s, c, tabs):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    total = 12.133 - 0.3
    if len(tabs) == 2:
        need = [min_table_width(t["head"], t["rows"]) for t in tabs]
        if sum(need) <= total:
            spare = (total - sum(need)) / 2
            ws = [need[0] + spare, need[1] + spare]
        else:
            ws = [total * need[0] / sum(need), total * need[1] / sum(need)]
            OVERFLOWS.append("%s: hai bảng cần %.2f in > %.2f in" % (s["id"], sum(need), total))
    else:
        ws = [12.133]
    x = 0.6
    for j, t in enumerate(tabs):
        w = ws[j]
        add_text(sl, x, 1.62, w, 0.34, t.get("title", ""), 14, True, C["tim_chu"], name="Tên bảng")
        draw_table(sl, x, 1.98, w, t["head"], t["rows"], 14, hl_first_col=True, sid=s["id"], stretch_to=3.0)
        x += w + 0.3
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_steps_rows(deck, s, c, steps):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    k = len(steps)
    H = (4.25 if has_kl else 4.9)
    rh = H / k - 0.12
    for i, st in enumerate(steps):
        y = 1.7 + i * (rh + 0.12)
        add_box(sl, 0.6, y, 12.133, rh, fill="F4F0FB")
        circle_num(sl, 1.05, y + rh / 2, i + 1, 0.5, "6F55A8", 18)
        add_text(sl, 1.5, y, 3.3, rh, R(st["t"], s["id"]), 18, True, C["chu_dam"], anchor=MSO_ANCHOR.MIDDLE)
        add_text(sl, 4.9, y, 7.7, rh, R(st["d"], s["id"]), 18, anchor=MSO_ANCHOR.MIDDLE)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_steps_boxes(deck, s, c, steps, toks=None):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    k = len(steps)
    gap = 0.45
    w = (12.133 - gap * (k - 1)) / k
    y0, bh = (1.85, 3.8 if not has_kl else 3.6)
    if toks:
        put_image(sl, toks[0], 0.6, 1.65, 12.133, 2.35, s["id"])
        y0, bh = (4.1, 1.95 if has_kl else 2.5)
    for i, st in enumerate(steps):
        x = 0.6 + i * (w + gap)
        add_box(sl, x, y0, w, bh, fill="F4F0FB", line="E2D9F3")
        circle_num(sl, x + 0.4, y0 + 0.3, i + 1, 0.46, "F2C46D" if i == k - 1 else "6F55A8", 16)
        t_ = R(st["t"], s["id"])
        if re.fullmatch(r"\d+", t_.strip()):
            add_text(sl, x + 0.1, y0 + 0.65, w - 0.2, bh - 0.7, fit(R(st["d"], s["id"]), w - 0.3, 18, bh - 0.72, s["id"], "bước %d" % (i + 1)), 18, False)
        else:
            add_text(sl, x + 0.75, y0 + 0.1, w - 0.85, 0.5, t_, 18, True, C["chu_dam"], anchor=MSO_ANCHOR.MIDDLE)
            add_text(sl, x + 0.1, y0 + 0.8, w - 0.2, bh - 0.85, fit(R(st["d"], s["id"]), w - 0.3, 18, bh - 0.87, s["id"], "bước %d" % (i + 1)), 18, False)
        if i < k - 1:
            arrow(sl, x + w + 0.04, y0 + bh / 2, x + w + gap - 0.04, y0 + bh / 2)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def code_lines_fit(code, w, pt, max_h):
    lines = code.split("\n")
    lh = pt * 1.25 / 72
    cap = int(max_h / lh)
    return lines[:cap], len(lines) > cap


def r_code(deck, s, c, code, bullets):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "HAI_COT_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "cot_trai", "noi_dung")
    H = 4.35 if has_kl else 5.0
    bullets_block(sl, 0.6, 1.7, 4.75, H, bullets or ["Công thức chép từ _Measures.tmdl"], 18)
    add_box(sl, 5.6, 1.7, 7.133, H, fill=C["nen_code"])
    lines, cut = code_lines_fit(code, 6.7, 14, H - 0.3)
    if cut:
        lines = lines[:-1] + ["… (đủ công thức: powerbi/measures.md)"]
    add_text(sl, 5.8, 1.82, 6.8, H - 0.2, lines, 14, False, "F4F0FB", font=MONO, space_after=0, name="Code DAX")
    add_source_and_notes(deck, sl, s, c)
    return [sl]


FIG = {}


def fig_caption(s, c):
    if c.get("caption"):
        return c["caption"]
    k = FIG[s["phan"]] = FIG.get(s["phan"], 0) + 1
    t = R(c.get("tieu_de", s["tieu_de"]), s["id"])
    return "Hình %d.%d. %s" % (s["phan"], k, t[:95])




def fit(t, inner_w, pt, max_h, sid, where=""):
    """Never cut text. Returns t unchanged and records an overflow when it does not fit (rewrite the content or split the slide)."""
    t = re.sub(r"\s+", " ", t).strip()
    h = text_h(t, inner_w, pt)
    if h > max_h + 0.02:
        OVERFLOWS.append("%s %s: cần %.2f in > %.2f in: %s" % (sid, where, h, max_h, t[:70]))
    return t


def r_story(deck, s, c, circles, find, toks):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "HAI_COT_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "cot_trai", "noi_dung")
    ix, iy, iw, ih = 0.6, 1.65, 7.0, 3.94 if has_kl else 4.5
    x0, y0, w0, h0 = put_image(sl, toks[0] if toks else "-", ix, iy, iw, ih, s["id"])
    for ci in circles:
        n_ = {"①": 1, "②": 2, "③": 3, "④": 4}.get(ci["n"], ci["n"])
        circle_num(sl, x0 + w0 * ci["x"] / 100, y0 + h0 * ci["y"] / 100, n_, 0.42, "D64545" if False else "6F55A8", 14)
    yy = 1.65
    avail = 4.35 if has_kl else 4.9
    texts = [fit(R(f["y"], s["id"]), 4.3, 18, 99, s["id"]) for f in find]
    need = [max(0.62, text_h(x_, 4.3, 18) + 0.1) for x_ in texts]
    if sum(need) > avail + 0.02:
        OVERFLOWS.append("%s: cột phải cần %.2f in > %.2f in" % (s["id"], sum(need), avail))
    extra = max(0.0, avail - sum(need)) / max(1, len(find))
    for i, f in enumerate(find):
        rowh = need[i] + extra
        circle_num(sl, 7.95, yy + 0.3, {"①": 1, "②": 2, "③": 3, "④": 4}.get(f["n"], i + 1), 0.4, "6F55A8", 14)
        add_rich(sl, 8.25, yy, 4.5, rowh, [[(texts[i], False)]], 18, space_after=0)
        yy += rowh
    c["notes"] = (c.get("notes", "") + " Câu trả lời đầy đủ theo vòng số: " + " | ".join("%s %s" % (f["n"], f.get("y_full", f["y"])) for f in find)).strip()
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_findings(deck, s, c, find, decision):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    add_text(sl, 0.6, 1.6, 7.3, 0.35, "Kết luận từ dashboard", 18, True, C["tim_chu"])
    avail = 4.2 if has_kl else 4.7
    lab = [R(f["nhan"], s["id"]) + ": " for f in find]
    sos = [fit(R(f["so"], s["id"]), 6.9, 18, 99, s["id"]) for f in find]
    need = [max(0.62, text_h(lab[i] + sos[i], 6.9, 18) + 0.1) for i in range(len(find))]
    if sum(need) > avail + 0.02:
        OVERFLOWS.append("%s: cột trái cần %.2f in > %.2f in" % (s["id"], sum(need), avail))
    extra = max(0.0, avail - sum(need)) / max(1, len(find))
    y = 2.0
    for i, f in enumerate(find):
        rh = need[i] + extra
        parts = [[(lab[i], True), (sos[i], False)]]
        add_box(sl, 0.6, y, 0.07, rh - 0.12, fill="F2C46D", shape=MSO_SHAPE.RECTANGLE)
        add_rich(sl, 0.8, y, 7.1, rh - 0.1, parts, 18, space_after=0)
        y += rh
    add_box(sl, 8.2, 1.65, 4.53, 4.35 if has_kl else 4.9, fill="6B57A6")
    add_text(sl, 8.4, 1.75, 4.1, 0.4, "Quyết định", 20, True, "F2C46D")
    dec = decision[:3] if decision else []
    yy = 2.25
    for i, d in enumerate(dec):
        d = re.sub(r"^\d+\.\s*", "", d)
        t = fit(R(d, s["id"]), 3.5, 18, 99, s["id"], "quyết định")
        h = text_h(t, 3.5, 18) + 0.15
        circle_num(sl, 8.6, yy + 0.22, i + 1, 0.36, "F2C46D", 14)
        sl.shapes[-1].text_frame.paragraphs[0].runs[0].font.color.rgb = rgb("3A2C5E")
        add_text(sl, 8.9, yy, 3.7, h, t, 18, False, "FFFFFF")
        yy += h + 0.1
    if yy > (6.1 if has_kl else 6.6):
        OVERFLOWS.append("%s: khung Quyết định cần đến %.2f in" % (s["id"], yy))
    c["notes"] = (c.get("notes", "") + " Kết luận đầy đủ: " + " | ".join("%s: %s" % (f["nhan"], f.get("so_full", f["so"])) for f in find) + " Quyết định: " + " | ".join(c.get("decision_full") or decision)).strip()
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_flow(deck, s, c, rows, link=None):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    y = 1.85
    for lab, steps, tag in rows:
        add_text(sl, 0.6, y, 12.1, 0.35, lab, 18, True, C["tim_chu"])
        k = len(steps)
        gap = 0.4
        w = (12.133 - gap * (k - 1)) / k
        for i, st in enumerate(steps):
            x = 0.6 + i * (w + gap)
            b = add_box(sl, x, y + 0.45, w, 1.15, fill="FDF0DA" if i >= k - 2 and tag else "F4F0FB", line="6F55A8" if not (i >= k - 2 and tag) else "F2C46D")
            box_text(b, st, 18, True, C["chu_dam"])
            if i < k - 1:
                arrow(sl, x + w + 0.03, y + 1.02, x + w + gap - 0.03, y + 1.02)
        y += 2.2
    if link:
        add_text(sl, 0.6, y - 0.1, 12.1, 0.4, link, 18, False, GREY, PP_ALIGN.CENTER, italic=True)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_kpi_tree(deck, s, c):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    root = add_box(sl, 5.3, 1.75, 2.7, 0.8, fill="6B57A6")
    box_text(root, "GMV", 24, True, "FFFFFF")
    kids = [("Orders", "đếm đơn, bỏ Failed"), ("AOV", "GMV chia Orders"), ("Freight ratio", "phí chia GMV"), ("GMV MoM %", "so tháng trước"), ("GMV YoY %", "so cùng kỳ")]
    w = 2.2
    gap = (12.133 - 5 * w) / 4
    for i, (t, d) in enumerate(kids):
        x = 0.6 + i * (w + gap)
        arrow(sl, 6.65, 2.55, x + w / 2, 3.15, "6F55A8", 1.5)
        b = add_box(sl, x, 3.15, w, 1.05, fill="F4F0FB", line="6F55A8")
        box_text(b, [t, d], 18, True, C["chu_dam"])
        b.text_frame.paragraphs[1].runs[0].font.bold = False
        b.text_frame.paragraphs[1].runs[0].font.size = Pt(14)
    add_text(sl, 0.6, 4.45, 12.133, 0.35, "Khía cạnh phân tích", 18, True, C["tim_chu"])
    for i, t in enumerate(["Tháng", "Vùng → bang", "Ngành hàng", "Kích cỡ hàng", "Phương thức thanh toán"]):
        x = 0.6 + i * (w + gap)
        b = add_box(sl, x, 4.85, w, 0.7, fill="FDF0DA", line="F2C46D")
        box_text(b, t, 18, False, C["chu_dam"])
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_khuon_trang(deck, s, c, table):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    X, Y, W, H = 0.6, 1.75, 6.4, 3.6
    add_box(sl, X, Y, W, H, fill="FFFFFF", line="6F55A8", shape=MSO_SHAPE.RECTANGLE)
    parts = [(0, 0, 1, 0.1, "Thanh tiêu đề", "6B57A6", "FFFFFF"), (0, 0.11, 0.15, 0.86, "Slicer", "E2D9F3", "3A2C5E"), (0.16, 0.11, 0.84, 0.12, "Thẻ KPI", "FDF0DA", "3A2C5E"),
             (0.16, 0.24, 0.84, 0.73, "Hai hàng biểu đồ (6 biểu đồ)", "F4F0FB", "3A2C5E"), (0, 0.97, 1, 0.03, "", "6B57A6", "FFFFFF")]
    for px, py, pw, ph_, t, f, fg in parts:
        b = add_box(sl, X + px * W, Y + py * H, pw * W, ph_ * H, fill=f, line="FFFFFF", shape=MSO_SHAPE.RECTANGLE)
        if t:
            box_text(b, t, 14, True, fg)
    bl = [(r[0] + ": " + r[2]) if len(r) > 2 else " · ".join(r) for r in table["rows"]] if table else []
    bullets_block(sl, 7.3, 1.7, 5.4, 4.3, [R(x, s["id"]) for x in bl[:5]], 18)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_map4(deck, s, c, t):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    cols = ["1F6FB2", "F28E2B", "2E9E6B", "6B57A6"]
    for i, r in enumerate(t["rows"][:4]):
        x = 0.6 + (i % 2) * 6.15
        y = 1.7 + (i // 2) * 2.3
        add_box(sl, x, y, 5.98, 2.15, fill="F4F0FB")
        add_box(sl, x, y, 0.1, 2.15, fill=cols[i], shape=MSO_SHAPE.RECTANGLE)
        name = re.sub(r"\s*\(.*?\)", "", r[0]) + " · " + r[1]
        add_text(sl, x + 0.2, y + 0.05, 5.7, 0.4, name, 18, True, C["chu_dam"])
        add_text(sl, x + 0.2, y + 0.5, 5.7, 0.7, fit(r[2], 5.5, 18, 0.62, s["id"], "map4 mô tả"), 18, False, GREY, italic=True)
        add_text(sl, x + 0.2, y + 1.2, 5.7, 0.9, fit(r[3], 5.5, 18, 0.92, s["id"], "map4 chi tiết"), 18, False)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_chart_nap(deck, s, c, table):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    cd = CategoryChartData()
    cats, vals = [], []
    for r in table["rows"]:
        try:
            v = float(r[1].replace(".", "").replace(",", "."))
        except ValueError:
            continue
        cats.append(re.sub(r"\(.*?\)", "", r[0]).strip()[:40])
        vals.append(v)
    cd.categories = cats
    cd.add_series("Không API (giây)", vals)
    gf = sl.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.7), Inches(12.133), Inches(4.2), cd)
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = False
    pl = ch.plots[0]
    pl.gap_width = 60
    pl.has_data_labels = True
    pl.data_labels.font.size = Pt(14)
    pl.data_labels.number_format = '0.0'
    pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    pl.series[0].format.fill.solid()
    pl.series[0].format.fill.fore_color.rgb = C["tim_chu"]
    ch.category_axis.tick_labels.font.size = Pt(14)
    ch.category_axis.reverse_order = True
    ch.value_axis.tick_labels.font.size = Pt(14)
    ch.value_axis.has_major_gridlines = False
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_img_table(deck, s, c, toks, t):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    toks = toks or ["-"]
    k = min(2, len(toks))
    half = (12.133 - 0.3 * (k - 1)) / k
    for j in range(k):
        put_image(sl, toks[j], 0.6 + j * (half + 0.3), 1.65, half, 2.3, s["id"])
    draw_table(sl, 0.6, 4.1, 12.133, t["head"], t["rows"], 14, hl_first_col=True, sid=s["id"])
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_truoc_sau(deck, s, c, tabs):
    """Before table above, after table below; cells of the after table that changed are highlighted."""
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    y = 1.6
    before = tabs[0]
    for j, t in enumerate(tabs[:2]):
        add_text(sl, 0.6, y, 12.1, 0.36, t.get("title", ""), 16, True, C["tim_chu"], name="Tên bảng")
        cf = None
        if j == 1:
            cf = {}
            nb = len(before["head"])
            for ri, r_a in enumerate(t["rows"]):
                for ci in range(len(t["head"])):
                    new_col = ci >= nb
                    if new_col or (ri < len(before["rows"]) and r_a[ci] != before["rows"][ri][ci]):
                        cf[(ri, ci)] = "FFF2CC"
        gf, hgt = draw_table(sl, 0.6, y + 0.4, 12.133, t["head"], t["rows"], 14, hl_first_col=True, sid=s["id"], cell_fill=cf)
        y += 0.4 + hgt + 0.2
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_text_table(deck, s, c, bullets, t):
    """Bullets on top, table below it filling the rest of the content area."""
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    x, y, w, h = 0.6, 1.65, 12.133, (4.35 if has_kl else 5.0)
    used = bullets_block(sl, x, y, w, 2.2, bullets, 18)
    ty = y + used + 0.15
    room = y + h - ty
    head = [R(v, s["id"]) for v in t["head"]]
    rows = [[R(v, s["id"]) for v in r] for r in t["rows"]]
    pt = 16
    ws = col_widths(head, rows, w, pt)
    hh, rhs = row_heights(head, rows, ws, pt)
    if hh + sum(rhs) > room:
        pt = 14
    draw_table(sl, x, ty, w, head, rows, pt, hl_first_col=True, sid=s["id"], stretch_to=room)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_img_beside_table(deck, s, c, toks, t):
    """Picture on the left (full content height), small table on the right."""
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    H = 4.35 if has_kl else 5.0
    put_image(sl, toks[0], 0.6, 1.65, 7.5, H, s["id"])
    head = [R(v, s["id"]) for v in t["head"]]
    rows = [[R(v, s["id"]) for v in r] for r in t["rows"]]
    draw_table(sl, 8.35, 1.7, 4.38, head, rows, 14, hl_first_col=True, sid=s["id"], stretch_to=H * 0.85)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_qr(deck, s, c, bullets, toks):
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    right_panel(sl, 0.6, 1.8, 6.6, 3.9 if has_kl else 4.6, bullets[:2], 20)
    put_image(sl, toks[0] if toks else "figures/4_qr_dashboard.png", 8.2, 1.8, 3.9, 3.9, s["id"])
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def card_box(sl, x, y, w, h, head, lines, head_fill="6F55A8", pt=16, num=None):
    add_box(sl, x, y, w, h, fill="F4F0FB", line="E2D9F3")
    hb = add_box(sl, x, y, w, 0.62, fill=head_fill, shape=MSO_SHAPE.RECTANGLE)
    box_text(hb, head, 16, True, "FFFFFF")
    if num is not None:
        circle_num(sl, x + 0.3, y + 0.31, num, 0.4, "F2C46D", 14)
        sl.shapes[-1].text_frame.paragraphs[0].runs[0].font.color.rgb = rgb("3A2C5E")
    body = add_box(sl, x + 0.04, y + 0.7, w - 0.08, h - 0.74, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE)
    need = sum(text_h("•  " + ln, w - 0.4, pt) + 5 / 72 for ln in lines)
    if need > h - 0.8:
        OVERFLOWS.append("thẻ '%s' cần %.2f in > %.2f in" % (head, need, h - 0.8))
    box_text(body, ["•  " + ln for ln in lines], pt, False, C["chu"], PP_ALIGN.LEFT, MSO_ANCHOR.TOP)
    for p in body.text_frame.paragraphs:
        p.space_after = Pt(5)


def r_kien_truc_shape(deck, s, c):
    """Architecture drawn with shapes: columns source -> staging -> ODS -> warehouse -> data mart -> dashboard, each with its components and counts."""
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    cols = c["cols"]
    k = len(cols)
    gap = 0.28
    w = (12.133 - gap * (k - 1)) / k
    fills = ["8A94A6", "A894D6", "8E78C4", "6F55A8", "F28E2B", "2E9E6B"]
    h = 3.6
    for i, cd in enumerate(cols):
        x = 0.6 + i * (w + gap)
        add_box(sl, x, 1.7, w, h, fill="F4F0FB", line="E2D9F3")
        hb = add_box(sl, x, 1.7, w, 0.55, fill=fills[i % len(fills)], shape=MSO_SHAPE.RECTANGLE)
        box_text(hb, R(cd["t"], s["id"]), 16, True, "FFFFFF")
        big = add_box(sl, x + 0.04, 2.3, w - 0.08, 0.7, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE)
        box_text(big, R(cd["big"], s["id"]), 24, True, C["chu_dam"])
        body = add_box(sl, x + 0.04, 3.05, w - 0.08, h - 1.4, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE)
        box_text(body, [R(it, s["id"]) for it in cd["items"]], 16, False, C["chu"], PP_ALIGN.CENTER, MSO_ANCHOR.TOP)
        for p in body.text_frame.paragraphs:
            p.space_after = Pt(6)
        if i < k - 1:
            arrow(sl, x + w + 0.03, 2.0, x + w + gap - 0.03, 2.0)
    strip = add_box(sl, 0.6, 5.45, 12.133, 0.6, fill="FDF0DA", line="F2C46D")
    box_text(strip, R(c.get("strip", ""), s["id"]), 14, False, C["chu_dam"])
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def r_pipeline5(deck, s, c):
    """Five cards (extract, staging, ODS, build DW + mart, validate), each with 3-5 bullets that carry the final numbers."""
    has_kl = bool(c.get("ket_luan_final"))
    sl, n = frame(deck, s, c, "NOI_DUNG_KL" if has_kl else "NOI_DUNG", has_kl)
    drop_ph(n, "noi_dung")
    cards = c["pipeline"]
    k = len(cards)
    gap = 0.25
    w = (12.133 - gap * (k - 1)) / k
    for i, cd in enumerate(cards):
        x = 0.6 + i * (w + gap)
        card_box(sl, x, 1.7, w, 4.3 if has_kl else 4.9, "%d) %s" % (i + 1, R(cd["t"], s["id"])), [R(it, s["id"]) for it in cd["items"]], fills_pipe(i))
        if i < k - 1:
            arrow(sl, x + w + 0.02, 2.0, x + w + gap - 0.02, 2.0)
    add_source_and_notes(deck, sl, s, c)
    return [sl]


def fills_pipe(i):
    return ["8A94A6", "A894D6", "8E78C4", "6F55A8", "2E9E6B"][i % 5]


# ------------------------------------------------------------------ dispatcher
def render(deck, s, c):
    sid, bc = s["id"], s["bo_cuc"]
    c = dict(c)
    kl = c.get("ket_luan") or s.get("ket_luan", "")
    team = ("[__", "xem so-lieu", "Viết ở bước", "Làm ở bước", "xem slides/99", "Chưa có:")
    if kl and any(k in kl for k in team):
        c["notes"] = (c.get("notes", "") + " Việc cho nhóm: " + kl).strip()
        kl = ""
    if kl and text_lines(R(kl, sid), 11.2, 18, True) > 1:
        full = kl
        parts = re.split(r"(?<=[;.])\s+", R(kl, sid))
        acc = ""
        for pt_ in parts:
            cand = (acc + " " + pt_).strip()
            if text_lines(cand, 11.2, 18, True) > 1:
                break
            acc = cand
        if not acc:
            words = R(kl, sid).split(" ")
            while words and text_lines(" ".join(words), 11.2, 18, True) > 1:
                words.pop()
            acc = " ".join(words).rstrip(" ,;")
            OVERFLOWS.append("%s: câu kết luận phải rút (%s)" % (sid, acc[:50]))
        c["notes"] = (c.get("notes", "") + " Câu kết luận đầy đủ: " + R(full, sid)).strip()
        kl = acc.rstrip(";")
    c["ket_luan_final"] = kl
    toks = split_hinh(c.get("hinh") or s["hinh"])
    lay = c.get("layout")
    bullets = [R(b, sid) for b in c.get("bullets", [])]
    right = [R(b, sid) for b in c.get("right", [])]
    if bc == "bia":
        return [r_bia(deck, s, c)]
    if bc == "the_thanh_vien":
        return [r_thanh_vien(deck, s, c)]
    if bc == "muc_luc_the":
        return [r_muc_luc(deck, s, c)]
    if bc == "chuyen_phan":
        return [r_chuyen_phan(deck, s, c)]
    if bc == "cam_on":
        return [r_cam_on(deck, s, c)]
    if bc == "kien_truc_shape":
        return r_kien_truc_shape(deck, s, c)
    if bc == "pipeline_5the":
        return r_pipeline5(deck, s, c)
    if lay == "cay_kpi" or bc == "cay_kpi":
        return r_kpi_tree(deck, s, c)
    if bc == "so_do_khoi" and sid == "s1-07":
        return r_flow(deck, s, c, [("Quy trình xử lý đơn hàng", ["Đặt hàng và thanh toán", "Duyệt đơn", "Bàn giao vận chuyển", "Giao tới khách", "Đánh giá"], False),
                                   ("Quy trình thu hút seller", ["MQL (lead)", "SDR sàng lọc", "SR tư vấn, chốt deal", "Deal chốt (won)", "Seller có đơn đầu"], True)],
                      link="Hai quy trình gặp nhau ở seller_id")
    if bc == "so_do_khuon_trang":
        return r_khuon_trang(deck, s, c, c.get("table"))
    if sid == "s3-01" and c.get("table"):
        return r_map4(deck, s, c, c["table"])
    if lay == "chart_nap":
        t = deck.nap_table
        return r_chart_nap(deck, s, c, t)
    if lay == "bullets_bang" and c.get("table"):
        return r_text_table(deck, s, c, bullets, c["table"])
    if lay == "anh_canh_bang" and c.get("table") and toks:
        return r_img_beside_table(deck, s, c, toks, c["table"])
    if lay == "anh_tren_bang" and c.get("table"):
        return r_img_table(deck, s, c, toks, c["table"])
    if c.get("code"):
        return r_code(deck, s, c, c["code"], bullets)
    if c.get("circles") and bc == "cau_chuyen_dashboard":
        return r_story(deck, s, c, c["circles"], c.get("find", []), toks)
    if c.get("find") and bc == "phat_hien_khuyen_nghi":
        return r_findings(deck, s, c, c["find"], c.get("decision", []))
    if bc == "qr_link":
        return r_qr(deck, s, c, bullets, toks)
    if c.get("steps"):
        if bc in ("bai_hoc_dong_danh_so", "bai_hoc", "vi_du") or len(c["steps"]) <= 3 and not toks and bc not in ("buoc_danh_so", "hop_code_dax", "di_sau_2"):
            return r_steps_rows(deck, s, c, c["steps"])
        return r_steps_boxes(deck, s, c, c["steps"], [t for t in toks] or None)
    if lay == "truoc_sau" and c.get("tables"):
        return r_truoc_sau(deck, s, c, c["tables"])
    if c.get("tables"):
        return r_tables2(deck, s, c, c["tables"])
    if c.get("cards"):
        return r_cards(deck, s, c, c["cards"], bullets or None)
    if c.get("table") and not c.get("bo_hinh") and toks and find_image(toks[0]) and bc in ("heatmap",):
        pass
    if c.get("table"):
        return r_table(deck, s, c, c["table"])
    if toks:
        text = right or bullets or []
        mode = img_mode(s, text)
        if mode != "full":
            pth = find_image(toks[0])
            if pth is not None:
                iw_, ih_ = Image.open(trim_white(pth)).size
                if iw_ / ih_ >= 2.4:
                    mode = "full"
        if mode == "full" and text:
            if not c.get("ket_luan_final") and len(text) == 1 and len(text[0]) <= 95:
                c["ket_luan_final"] = text[0]
            else:
                c["notes"] = (c.get("notes", "") + " Ý giải thích: " + " | ".join(text)).strip()
            text = []
        return r_image(deck, s, c, toks, right=text or None, mode=mode)
    if bullets or right:
        return r_text(deck, s, c, bullets or right)
    # fallback: y as a single bullet list
    y = [R(x.strip(), sid) for x in re.split(r";\s*", s.get("y", "")) if x.strip()]
    return r_text(deck, s, c, y or [R(s["tieu_de"], sid)])


def main():
    slides = yaml.safe_load((SP / "khung.yaml").read_text(encoding="utf-8"))["slides"]
    cont = yaml.safe_load((SP / "noi-dung.yaml").read_text(encoding="utf-8")) or {}
    main_s = sorted([s for s in slides if not s["phu_luc"]], key=lambda s: s["phan"])
    app = [s for s in slides if s["phu_luc"]]
    deck = Deck()
    deck.nap_table = cont.get("s2-42", {}).get("table") or cont.get("s2-42", {}).get("tables", [None])[0] or {"head": [], "rows": []}
    n3 = cont.get("s2-42")
    for s in main_s + app:
        c = cont.get(s["id"], {})
        before = len(deck.items)
        render(deck, s, c)
        for sl, meta in deck.items[before:]:
            meta["cont"] = bool(meta["s"].get("_cont"))
    total = len(deck.items)
    for sl, meta in deck.items:
        if meta["s"]["bo_cuc"] in ("bia", "cam_on", "chuyen_phan"):
            continue
        if fnt(28, True).getlength(meta["title"]) / 720 > TITLE_W + 0.3:
            for sh in list(sl.shapes):
                if sh.is_placeholder:
                    continue
                top = sh.top / 914400
                if 1.5 <= top < 6.1 and not sh.name.startswith("Nguồn"):
                    sh.top = sh.top + Inches(0.2)
            meta["two_line"] = True
    # resolve {#id} slide references (barem table)
    first = {}
    for i, (sl, meta) in enumerate(deck.items, 1):
        first.setdefault(meta["s"]["id"], i)
    for sl, meta in deck.items:
        for sh in sl.shapes:
            if sh.has_table:
                for row in sh.table.rows:
                    for cell in row.cells:
                        for p_ in cell.text_frame.paragraphs:
                            for r_ in p_.runs:
                                if "{#" in r_.text:
                                    r_.text = re.sub(r"\{#([\w-]+)\}", lambda m: str(first.get(m.group(1), "?")), r_.text)
    # page numbers "x / total"
    for i, (sl, meta) in enumerate(deck.items, 1):
        s = meta["s"]
        if s["bo_cuc"] in ("bia", "cam_on"):
            continue
        tb = add_text(sl, 11.75, 7.02, 1.1, 0.3, "%d / %d" % (i, total), 10, True, "FFFFFF", PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, name="Số trang")
    global OUT
    try:
        deck.prs.save(str(OUT))
    except PermissionError:
        OUT = SP / "Olist_Nhom19_P13c.pptx"   # the main file is open in PowerPoint: write next to it; rename after closing PowerPoint
        deck.prs.save(str(OUT))
        print("CHÚ Ý: %s đang mở trong PowerPoint, đã ghi ra %s" % ("Olist_Nhom19.pptx", OUT.name))
    rep = dict(total=total, unresolved=UNRESOLVED, images=IMG_REPORT,
               slides=[dict(n=i, id=m["s"]["id"], title=m["title"], phan=m["s"]["phan"], nguoi=m["s"]["nguoi"], cach=m["s"]["cach"], giay=(4 if m["cont"] else m["s"]["giay"]),
                            phu_luc=m["s"]["phu_luc"], cont=m["cont"], trang_thai=m["s"]["trang_thai"], bo_cuc=m["s"]["bo_cuc"]) for i, (sl, m) in enumerate(deck.items, 1)])
    (SP / "_gen_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    for o in OVERFLOWS:
        print("TRÀN:", o)
    mb = OUT.stat().st_size / 1e6
    print("ghi %s: %d slide (%d chính + %d phụ lục), %.1f MB; chưa thay mã: %d; ảnh chờ: %d" % (
        OUT.name, total, sum(1 for _, m in deck.items if not m["s"]["phu_luc"]), sum(1 for _, m in deck.items if m["s"]["phu_luc"]), mb, len(UNRESOLVED),
        sum(1 for x in IMG_REPORT if x["status"] == "cho")))


if __name__ == "__main__":
    main()
