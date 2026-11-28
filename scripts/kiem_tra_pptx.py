"""P13 step 3: automatic checks of slides-pptx/Olist_Nhom19.pptx (run after scripts/gen_pptx.py).

Checks: title <= 65 chars and one line (width), no text cut with "…" (except shortened hashes like 0184d4dd…), no speaker script / file names on a slide,
no slide with only a title, stale numbers (values replaced by the numbers sheet), font sizes (body >= 18 pt, table >= 14 pt), shapes inside the slide and clear of the footer / conclusion bar,
text overflow estimate, images >= 250 ppi, unresolved {CODE}, [__] per person, total time 30-35 min (appendix excluded).
Writes slides-pptx/_kiem_tra.md. Exit code 1 when there is an error (warnings do not fail).
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from pptx import Presentation
from pptx.util import Emu

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
from gen_pptx import TITLE_W, fnt, text_h, text_lines  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SP = ROOT / "slides-pptx"
_cands = [SP / "Olist_Nhom19.pptx", SP / "Olist_Nhom19_P13c.pptx"]   # gen_pptx.py writes the second one when the first is locked by PowerPoint
PPTX = Path(os.environ["PPTX_OUT"]) if os.environ.get("PPTX_OUT") else max((p for p in _cands if p.exists()), key=lambda p: p.stat().st_mtime)
REP = json.loads((SP / "_gen_report.json").read_text(encoding="utf-8"))
prs = Presentation(str(PPTX))
IN = 914400.0
SW, SH = prs.slide_width / IN, prs.slide_height / IN
err, warn = [], []
EXEMPT_NAMES = ("Nguồn", "Chú thích hình", "Số trang")
SMALL_OK = ("Tên bảng", "Code DAX")


def add(lst, n, sid, msg):
    lst.append("slide %d (%s): %s" % (n, sid, msg))


def all_text(sl):
    out = []
    for sh in sl.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        if sh.has_table:
            for r in sh.table.rows:
                for c in r.cells:
                    out.append(c.text_frame.text)
    return "\n".join(out)


HASH_CUT = re.compile(r"[0-9a-f]{6,}…")
SCRIPT = re.compile(r"Lời nói|Hình \(|bấm qua|chọn 1–2|hinh/|figures/|attach/|slides-pptx|[\w-]+\.(?:png|jpe?g)\b", re.I)
FILE_WARN = re.compile(r"[\w/-]+\.(?:md|py|sql|pbix|tex)\b")
STALE = [(r"\b443 giây", "443 giây (số cũ; chốt 396,0)"), (r"\b142 (?:test|phép)", "142 test (chốt 136)"), (r"5,38 lần|×5,38", "5,38 (chốt 5,56)"), (r"5,96", "5,96 (chốt 5,56)"),
         (r"\b3,08\b", "3,08 (tooltip sai, chốt 4,09)"), (r"\b1\.46[12]\b", "1.461/1.462 ngày (chốt 1.828)"), (r"\b19\.178\b.*zip|zip.*\b19\.178\b", "19.178 zip (chốt 19.010 có toạ độ)"),
         (r"7,2 ?(?:lần|×)", "Black Friday 7,2 lần (slide dùng 6,6 hoặc 5,2 có ghi cơ sở)"), (r"\b156 (?:test|phép)", "156 test (chốt 162 hoặc 136)")]


def visible_text(sl):
    out = []
    for sh in sl.shapes:
        if sh.name.startswith(("KHUNG CHỜ", "Nguồn")):
            continue
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        if sh.has_table:
            for r in sh.table.rows:
                for c in r.cells:
                    out.append(c.text_frame.text)
    return "\n".join(out)


ph_count = defaultdict(int)
person_ph = Counter()
fonts_small = Counter()
for n, (sl, meta) in enumerate(zip(prs.slides, REP["slides"]), 1):
    sid = meta["id"]
    t = meta["title"]
    if len(t) > 65:
        add(err, n, sid, "tiêu đề %d ký tự" % len(t))
    if meta["bo_cuc"] not in ("bia", "cam_on", "chuyen_phan"):
        tw = fnt(28, True).getlength(t) / 720
        if tw > TITLE_W + 0.3:
            add(warn, n, sid, "tiêu đề %.1f in, xuống 2 dòng (nội dung đã đẩy xuống 0,2 in): %s" % (tw, t))
        elif tw > TITLE_W:
            add(warn, n, sid, "tiêu đề %.1f in, sát biên 1 dòng: %s" % (tw, t))
    # P13d: titles are short topic names (no question, no figures); no internal slides
    if meta["bo_cuc"] not in ("bia", "cam_on", "chuyen_phan"):
        if "?" in t:
            add(err, n, sid, "tiêu đề là câu hỏi: " + t)
        if re.search(r"barem|đối chiếu với yêu cầu|checklist kiểm tra|nguồn số liệu", t, re.I):
            add(err, n, sid, "tiêu đề của slide nội bộ: " + t)
        t_clean = re.sub(r"\(\d+/\d+\)", "", t)
        if len(t) > 45:
            add(warn, n, sid, "tiêu đề %d ký tự (>45): %s" % (len(t), t))
        if re.search(r"\d{2,}|\d[.,]\d|%", t_clean) and not re.search(r"^(?:ERD|Bảng)\b", t_clean):
            add(warn, n, sid, "tiêu đề có số liệu: " + t)
    vis = visible_text(sl)
    for m in re.finditer(r"[^\n]{0,30}…", vis):
        if not HASH_CUT.search(m.group(0)):
            add(err, n, sid, "chữ bị cắt bằng … : " + m.group(0).strip())
    for m in SCRIPT.finditer(vis):
        add(err, n, sid, "kịch bản hoặc tên file ảnh trên slide chiếu: " + m.group(0))
    for m in FILE_WARN.finditer(vis):
        add(warn, n, sid, "tên file trên slide chiếu: " + m.group(0))
    for pat, what in STALE:
        if re.search(pat, vis):
            add(err, n, sid, "số cũ: " + what)
    if meta["bo_cuc"] not in ("bia", "cam_on", "chuyen_phan"):
        body = [sh for sh in sl.shapes if not sh.is_placeholder and not sh.name.startswith(("Nguồn", "Số trang"))]
        if not body:
            add(err, n, sid, "slide chỉ có tiêu đề, không có nội dung")
        visual = [sh for sh in body if sh.shape_type == 13 or sh.has_chart or sh.has_table or sh.name.startswith("KHUNG")]
        n_auto = sum(1 for sh in body if sh.shape_type == 1)
        body_lines = sum(len(sh.text_frame.text.split("\n")) for sh in body if sh.has_text_frame and not sh.name.startswith(("Chú thích",)))
        kl_text = ""
        for p_ in sl.placeholders:
            if p_.placeholder_format.idx == 113:
                kl_text = p_.text_frame.text
        if not visual and n_auto < 3 and body_lines + (1 if kl_text else 0) <= 3:
            add(err, n, sid, "slide gần như trống: không hình, bảng, sơ đồ; thân %d dòng" % body_lines)
        title_txt = re.sub(r"\s*\(\d+/\d+\)$", "", t).strip().lower()
        for sh in body:
            if sh.has_text_frame and sh.text_frame.text.strip().lower().rstrip(".") == title_txt:
                add(err, n, sid, "thân slide trùng tiêu đề")
        # P13e: empty lower half, small picture, draft words
        if sid not in ("pl-007", "pl-008", "pl-009", "pl-010"):
            bottoms = [(sh.top + sh.height) / IN for sh in body if not sh.name.startswith("Chú thích")]
            if bottoms and max(bottoms) < 0.6 * SH:
                add(warn, n, sid, "nửa dưới trống: đáy nội dung thấp nhất %.1f in (< %.1f in)" % (max(bottoms), 0.6 * SH))
            pics_ = [sh for sh in body if sh.shape_type == 13]
            if len(pics_) == 1 and pics_[0].width / IN < 0.5 * SW and pics_[0].height / IN < 0.55 * SH:
                add(warn, n, sid, "hình nhỏ: %.1f × %.1f in" % (pics_[0].width / IN, pics_[0].height / IN))
            if len(pics_) == 1 and not any(sh.has_table for sh in body):
                pw, ph = pics_[0].width / IN, pics_[0].height / IN
                has_kl_ = any(p_.placeholder_format.idx == 113 for p_ in sl.placeholders)
                if pw < 0.85 * 12.133 and ph < 0.8 * (4.5 if has_kl_ else 5.1):
                    add(warn, n, sid, "hình chưa đủ to: %.1f × %.1f in (cần rộng ≥ 85%% hoặc cao ≥ 80%% vùng nội dung)" % (pw, ph))
        for m in re.finditer(r"nháp|draft|todo", re.sub(r"\[__[^\]]*\]", "", vis), re.I):
            add(warn, n, sid, "chữ nháp trên slide: " + m.group(0))
        # picture share of the content area (0.6..12.73 x 1.55..6.15 in), grid of 0.1 in
        pics = [sh for sh in body if sh.shape_type == 13]
        if pics and not any(sh.has_table for sh in body):
            cov, pic = set(), set()
            for sh in body:
                L_, T_, W_, H_ = sh.left / IN, sh.top / IN, sh.width / IN, sh.height / IN
                cells = {(i, j) for i in range(int(L_ * 10), int((L_ + W_) * 10) + 1) for j in range(int(T_ * 10), int((T_ + H_) * 10) + 1)
                         if 6 <= i < 127 and 15 <= j < 62}
                cov |= cells
                if sh.shape_type == 13:
                    pic |= cells
            tot = 121 * 47
            if len(pic) / tot < 0.45 and 1 - len(cov) / tot > 0.25:
                add(warn, n, sid, "ảnh chỉ chiếm %.0f%% vùng nội dung, còn %.0f%% trống" % (100 * len(pic) / tot, 100 * (1 - len(cov) / tot)))
    has_kl = sl.slide_layout.name.endswith("_KL") and any(p.placeholder_format.idx == 113 for p in sl.placeholders)
    for sh in sl.shapes:
        L, T, W, H = sh.left / IN, sh.top / IN, sh.width / IN, sh.height / IN
        nm = sh.name
        if L < -0.01 or T < -0.01 or L + W > SW + 0.01 or T + H > SH + 0.01:
            add(err, n, sid, "shape '%s' ra ngoài slide" % nm)
        if not sh.is_placeholder and not nm.startswith(EXEMPT_NAMES) and meta["bo_cuc"] not in ("bia", "cam_on", "chuyen_phan"):
            if T + H > 6.98 and T < 6.9:
                add(err, n, sid, "shape '%s' đè chân trang (đáy %.2f)" % (nm, T + H))
            elif has_kl and T < 6.2 and T + H > 6.22 and not sh.has_chart:
                add(warn, n, sid, "shape '%s' chạm thanh kết luận (đáy %.2f)" % (nm, T + H))
        # fonts
        tfs = []
        if sh.has_text_frame and not sh.is_placeholder:
            tfs.append((sh.text_frame, nm, W, H, sh.shape_type))
        if sh.has_table:
            tbl = sh.table
            tot = 0
            ws = [c.width / IN for c in tbl.columns]
            fb, fr = fnt(14, True), fnt(14, False)
            for ri, r_ in enumerate(tbl.rows):
                for j, c_ in enumerate(r_.cells):
                    f_ = fb if (ri == 0 or j == 0) else fr
                    for w_ in c_.text_frame.text.split():
                        if f_.getlength(w_) / 720 + 0.17 > ws[j] + 0.01:
                            add(err, n, sid, "bảng: từ '%s' dài hơn cột (%.2f in), sẽ bị bẻ giữa chừng" % (w_[:30], ws[j]))
            for r in tbl.rows:
                rh = 0
                for j, c in enumerate(r.cells):
                    for p in c.text_frame.paragraphs:
                        for run in p.runs:
                            if run.font.size is not None and run.font.size.pt < 14:
                                add(err, n, sid, "bảng chữ %.0f pt" % run.font.size.pt)
                    txt = c.text_frame.text
                    rh = max(rh, text_h(txt, ws[j] - 0.2, 14, False) + 0.1)
                tot += max(rh, 0.36)
            if T + tot > 6.2 and has_kl:
                add(warn, n, sid, "bảng ước lượng cao %.2f in, đáy %.2f chạm thanh kết luận" % (tot, T + tot))
            elif T + tot > 6.95:
                add(err, n, sid, "bảng ước lượng tràn: đáy %.2f" % (T + tot))
        for tf, nm_, W_, H_, st in tfs:
            txt = tf.text
            for p in tf.paragraphs:
                for run in p.runs:
                    pt = run.font.size.pt if run.font.size is not None else None
                    if pt is None:
                        continue
                    if nm_.startswith(EXEMPT_NAMES):
                        continue
                    if st is not None and "OVAL" in str(st):
                        continue
                    if "AUTO_SHAPE" in str(st) and len(txt) <= 3:
                        continue
                    lim = 14 if nm_.startswith(SMALL_OK) or "KHUNG CHỜ" in nm_ else 18
                    if pt < lim and not (pt in (14, 16) and "AUTO_SHAPE" in str(st)):
                        fonts_small[(round(pt), nm_[:20])] += 1
                        add(warn, n, sid, "chữ %.0f pt trong '%s' (<%d)" % (pt, nm_[:24], lim))
            # overflow estimate (textboxes only)
            sizes = [r.font.size.pt for p in tf.paragraphs for r in p.runs if r.font.size is not None]
            if sizes and txt.strip() and not nm_.startswith(EXEMPT_NAMES):
                pt = max(sizes)
                est = text_h(txt, W_ - 0.2, pt) + 0.1
                if est > H_ + 0.35 and est > 0.6:
                    add(warn, n, sid, "'%s' ước lượng cao %.2f in > khung %.2f" % (nm_[:24], est, H_))
    txt = all_text(sl) + "\n" + (sl.notes_slide.notes_text_frame.text if sl.has_notes_slide else "")
    for m in re.findall(r"\{[A-Z0-9_]+\}", txt):
        add(err, n, sid, "mã số chưa thay " + m)
    for m in re.finditer(r"\[__[^\]]*\][^\n]{0,30}", txt):
        who = re.search(r"(Phú|Người [1-4])", m.group(0))
        person_ph[who.group(1) if who else meta["nguoi"]] += 1
        ph_count[sid] += 1

# images
EXEMPT_IMG = ("2-4_data_",)   # draw.io images of Người 2: kept as they are (decision of Nhi 28/11)
low = [i for i in REP["images"] if i["status"] == "co" and i["ppi"] < 250 and not i["file"].startswith(EXEMPT_IMG)]
wait = sorted({i["file"] for i in REP["images"] if i["status"] == "cho"})
for i in low:
    need_w = int(i["in_w"] * 300 + 0.5)
    need_h = int(i["in_w"] * 300 * i["px"][1] / i["px"][0] + 0.5)
    warn.append("ảnh %s (%s): %d ppi < 250 tại kích thước đặt %.2f in; hiện %d × %d px, cần xuất ít nhất %d × %d px (300 ppi)" % (
        i["file"], i["id"], i["ppi"], i["in_w"], i["px"][0], i["px"][1], need_w, need_h))
# time
main = [s for s in REP["slides"] if not s["phu_luc"]]
sec = sum(s["giay"] for s in main)
by_cach = Counter()
by_phan = defaultdict(lambda: [0, 0])
by_who = defaultdict(lambda: [0, 0])
for s in main:
    by_cach[s["cach"] if not s["cont"] else "Lướt (tiếp)"] += 1
    by_phan[s["phan"]][0] += 1
    by_phan[s["phan"]][1] += s["giay"]
    by_who[s["nguoi"]][0] += 1
    by_who[s["nguoi"]][1] += s["giay"]
if not 30 * 60 <= sec <= 35 * 60:
    err.append("tổng giờ %.1f phút ngoài 30–35" % (sec / 60))

lines = ["# Kết quả kiểm tra pptx (scripts/kiem_tra_pptx.py)", "",
         "- Tổng: **%d slide** (%d chính + %d phụ lục); thời lượng slide chính **%d giây = %.1f phút** (phụ lục không tính)." % (
             len(REP["slides"]), len(main), len(REP["slides"]) - len(main), sec, sec / 60),
         "- Lỗi: **%d**; cảnh báo: **%d**; khung chờ ảnh: **%d** file; ảnh dưới 250 ppi: **%d**; `{MÃ}` chưa thay: **%d**." % (
             len(err), len(warn), len(wait), len(low), sum(1 for e in err if "mã số" in e)), "",
         "## Thời lượng", "", "| Phần | Slide | Giây |", "| --- | ---: | ---: |"]
for k in sorted(by_phan):
    lines.append("| %d | %d | %d |" % (k, *by_phan[k]))
lines += ["", "| Người | Slide | Giây | Phút |", "| --- | ---: | ---: | ---: |"]
for k in ("Phú", "Người 1", "Người 2", "Người 3", "Người 4"):
    lines.append("| %s | %d | %d | %.1f |" % (k, by_who[k][0], by_who[k][1], by_who[k][1] / 60))
lines += ["", "Mức: " + ", ".join("%s %d" % kv for kv in by_cach.items()), "", "## `[__]` còn lại theo người (slide + ghi chú người nói)", ""]
for k in ("Phú", "Người 1", "Người 2", "Người 3", "Người 4"):
    lines.append("- %s: %d" % (k, person_ph.get(k, 0)))
lines += ["", "## Khung chờ ảnh (thả file đúng tên vào `slides-pptx/anh-dashboard/` hoặc đường dẫn trong khung)", ""] + ["- `%s`" % w for w in wait]
lines += ["", "## Lỗi", ""] + (["- " + e for e in err] or ["(không)"])
lines += ["", "## Cảnh báo (%d, hiện tối đa 400)" % len(warn), ""] + ["- " + w for w in warn[:400]]
(SP / "_kiem_tra.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines[:22]))
print("... chi tiết: slides-pptx/_kiem_tra.md")
sys.exit(1 if err else 0)
