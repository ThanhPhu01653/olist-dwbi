"""P13 step 3: automatic checks of slides-pptx/Olist_Nhom19.pptx (run after scripts/gen_pptx.py).

Checks: title <= 65 chars, font sizes (body >= 18 pt, table >= 14 pt), shapes inside the slide and clear of the footer / conclusion bar,
text overflow estimate, images >= 250 ppi, unresolved {CODE}, [__] per person, total time 30-35 min (appendix excluded).
Writes slides-pptx/_kiem_tra.md. Exit code 1 when there is an error (warnings do not fail).
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from pptx import Presentation
from pptx.util import Emu

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
from gen_pptx import text_h, text_lines  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SP = ROOT / "slides-pptx"
PPTX = SP / "Olist_Nhom19.pptx"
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


ph_count = defaultdict(int)
person_ph = Counter()
fonts_small = Counter()
for n, (sl, meta) in enumerate(zip(prs.slides, REP["slides"]), 1):
    sid = meta["id"]
    t = meta["title"]
    if len(t) > 65:
        add(err, n, sid, "tiêu đề %d ký tự" % len(t))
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
                    if pt < lim and not (pt == 14 and "AUTO_SHAPE" in str(st)):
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
low = [i for i in REP["images"] if i["status"] == "co" and i["ppi"] < 250]
wait = sorted({i["file"] for i in REP["images"] if i["status"] == "cho"})
for i in low:
    warn.append("ảnh %s (%s): %d ppi < 250 tại kích thước đặt" % (i["file"], i["id"], i["ppi"]))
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
lines += ["", "## Cảnh báo (%d, hiện tối đa 60)" % len(warn), ""] + ["- " + w for w in warn[:60]]
(SP / "_kiem_tra.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines[:22]))
print("... chi tiết: slides-pptx/_kiem_tra.md")
sys.exit(1 if err else 0)
