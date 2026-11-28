"""P13e: content changes for the merged / split appendix slides and clean pictures (called from p13_noi_dung.build after p13d)."""
from p13e_khung import prefer_nguoi3


def apply_p13e(out):
    def O(i):
        return out.setdefault(i, {})

    log = []
    # --- 1. pictures: Nguoi 3 version when it exists
    for i, e in out.items():
        h = e.get("hinh")
        if h and "figures/" in h:
            toks = [x.strip() for x in h.split(", ") if x.strip()]
            new = [prefer_nguoi3(x) if x.startswith("figures/") else x for x in toks]
            if new != toks:
                log.append((i, h, ", ".join(new)))
                e["hinh"] = ", ".join(new)
    O("s1-03")["ket_luan"] = "Business Model Canvas 9 ô"
    # --- 2. DB1-DB4 situations in one table
    names = [("pl-086", "DB1 Tổng quan và doanh thu"), ("pl-087", "DB2 Giao hàng và trải nghiệm khách"), ("pl-088", "DB3 Địa lý và phí vận chuyển"), ("pl-089", "DB4 Thu hút và hiệu quả seller")]
    rows = []
    for i, nm in names:
        t = out.get(i, {}).get("table")
        if t:
            d = {r[0]: r[1] for r in t["rows"]}
            rows.append([nm, d.get("Ai dùng", ""), d.get("Xem khi nào", ""), d.get("Câu hỏi chính", "")])
    if len(rows) == 4:
        O("pl-086")["table"] = dict(head=["Dashboard", "Ai dùng", "Xem khi nào", "Câu hỏi chính"], rows=rows)
        O("pl-086")["ket_luan"] = "Mỗi dashboard trả lời một nhóm câu hỏi của một nhóm người dùng"
        O("pl-086")["notes"] = " ".join(out[i].get("notes", "") for i, _ in names).strip()
    # --- 3. testing: two slides in one
    b29, b38 = out.get("pl-029", {}).get("bullets", []), out.get("pl-038", {}).get("bullets", [])
    if b38:
        O("pl-029")["bullets"] = b29 + b38
        O("pl-029")["notes"] = (O("pl-029").get("notes", "") + " " + out["pl-038"].get("notes", "")).strip()
    # --- 4. collector + landing zone: bullets on top, table below
    if "pl-032" in out:
        O("pl-031")["table"] = out["pl-032"].get("table")
        O("pl-031")["layout"] = "bullets_bang"
        O("pl-031")["ket_luan"] = out["pl-032"].get("ket_luan", "")
        O("pl-031")["notes"] = (O("pl-031").get("notes", "") + " " + out["pl-032"].get("notes", "")).strip()
    # --- 5. infrastructure proof: picture beside the table
    if out.get("pl-019", {}).get("table"):
        O("pl-019")["layout"] = "anh_canh_bang"
    # --- 6. two-picture slides become two slides
    for a, b in (("pl-022", "pl-022b"), ("pl-067", "pl-067b"), ("pl-068", "pl-068b")):
        toks = [x.strip() for x in O(a).get("hinh", "").split(", ") if x.strip()]
        if len(toks) == 2:
            O(a)["hinh"] = toks[0]
            O(b)["hinh"] = toks[1]
            O(b)["notes"] = O(a).get("notes", "")
            O(b)["ket_luan"] = O(a).get("ket_luan", "")
    apply_before_after(out)
    return log


def _md_tables(block):
    """Two tables of a section of handoff/before-after-samples.md: 'Trước (staging)' then 'Sau (ods)'."""
    import re
    res, cur = [], None
    for ln in block.split("\n"):
        s = ln.strip()
        if s.startswith("**") and s.endswith("**"):
            cur = dict(title=s.strip("*"), rows=[])
            res.append(cur)
        elif s.startswith("|") and cur is not None:
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells):
                continue
            cur["rows"].append([(c[:8] + "…") if re.fullmatch(r"[0-9a-f]{32}", c) else c for c in cells])
    return [dict(title=t["title"], head=t["rows"][0], rows=t["rows"][1:4]) for t in res if t["rows"]]


def apply_before_after(out):
    """Before/after slides as real tables (3 typical rows each, 14 pt) instead of tiny table pictures."""
    import re
    from pathlib import Path
    tx = (Path(__file__).resolve().parents[1] / "handoff" / "before-after-samples.md").read_text(encoding="utf-8")
    secs = {}
    for part in re.split(r"^## ", tx, flags=re.M)[1:]:
        secs[part.split(" ", 1)[0]] = _md_tables(part)
    for sid, key in (("pl-067", "products"), ("pl-067b", "sellers"), ("pl-068", "mql"), ("pl-068b", "closed_deals")):
        tabs = secs.get(key)
        if tabs and len(tabs) == 2:
            e = out.setdefault(sid, {})
            e.pop("hinh", None)
            for tb in tabs:
                tb["head"] = [h.replace("_", " ") for h in tb["head"]]   # headers wrap at spaces (display only)
            e["tables"] = tabs
            e["layout"] = "truoc_sau"
            e["notes"] = e.get("notes", "").replace("Bấm để chuyển giữa hai hình (hình 1, hình 2).", "").replace("Hai hình cùng một slide.", "").strip()
