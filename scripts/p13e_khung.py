"""P13e: edit slides-pptx/khung.yaml (clean pictures from Nguoi 3, merged or split appendix slides, internal checklist removed).

Run after p13d_khung.py: python scripts/p13e_khung.py && python scripts/p13_noi_dung.py && python scripts/gen_pptx.py && python scripts/kiem_tra_pptx.py
Idempotent (ids are looked up; new ids are added once).
"""
import sys
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
KHUNG = ROOT / "slides-pptx" / "khung.yaml"
N3 = ROOT / "attach" / "Nguoi 3" / "goi-cho-Phu-nguoi3" / "hinh"
LOG = []

# deleted: internal checklist, and slides merged into another one (their content moves in p13e_noi_dung.py)
DELETE = ["pl-101", "pl-087", "pl-088", "pl-089", "pl-032", "pl-038", "pl-019b"]
RETITLE = {"pl-086": "Tình huống sử dụng dashboard", "pl-029": "Kiểm thử ba lớp và kiểm thử API", "pl-031": "Collector và landing zone của API",
           "pl-033": "Staging và ODS của API", "pl-018": "Hạ tầng và healthcheck", "pl-019": "Minh chứng hạ tầng",
           "pl-022": "Spark UI – Streaming", "pl-067": "Before – After: products", "pl-068": "Before – After: mql"}
# new slides: (after id, id, title, hinh) – the second picture of a slide that had two pictures
SPLIT = [("pl-022", "pl-022b", "Spark UI – Jobs"), ("pl-067", "pl-067b", "Before – After: sellers"), ("pl-068", "pl-068b", "Before – After: closed_deals")]


def prefer_nguoi3(tok):
    """figures/<name> -> Nguoi 3 version (bao-cao first, then hinh) when it exists."""
    name = tok.rsplit("/", 1)[-1]
    for sub in ("bao-cao/", ""):
        if (N3 / (sub + name)).exists():
            return "attach/Nguoi 3/goi-cho-Phu-nguoi3/hinh/" + sub + name
    return tok


def main():
    data = yaml.safe_load(KHUNG.read_text(encoding="utf-8"))
    slides = data["slides"]
    by = {s["id"]: s for s in slides}
    # 1. clean pictures from Nguoi 3
    for s in slides:
        toks = [x.strip() for x in s["hinh"].split(", ") if x.strip()]
        new = [prefer_nguoi3(x) if x.startswith("figures/") else x for x in toks]
        if new and new != toks:
            LOG.append((s["id"], s["hinh"], ", ".join(new)))
            s["hinh"] = ", ".join(new)
    if "s2-57" in by:
        by["s2-57"]["bo_cuc"] = "hinh"
    # 2. split two-picture appendix slides, merge, delete
    for after, nid, title in SPLIT:
        if nid in by or after not in by:
            continue
        src = by[after]
        e = dict(src)
        e.update(id=nid, tieu_de=title, hinh="-", ket_luan="")
        e.pop("tieu_de_goc", None)
        slides.insert(slides.index(src) + 1, e)
        by[nid] = e
    for i in DELETE:
        if i in by:
            slides.remove(by[i])
    for i, t in RETITLE.items():
        if i in by:
            by[i].setdefault("tieu_de_goc", by[i]["tieu_de"])
            by[i]["tieu_de"] = t
    KHUNG.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    for x in LOG:
        print("ảnh:", x[0], "|", x[1], "->", x[2])
    main_s = [s for s in slides if not s["phu_luc"]]
    print("khung.yaml: %d slide (%d chính + %d phụ lục)" % (len(slides), len(main_s), len(slides) - len(main_s)))


if __name__ == "__main__":
    main()
