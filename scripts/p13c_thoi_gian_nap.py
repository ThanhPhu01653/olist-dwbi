"""P13c: bar chart of the rebuild time per step for slide s2-61 (values read from the ETL handoff; the total must equal 396.0 s).

Run from the repo root: python scripts/p13c_thoi_gian_nap.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from slide_fig import finish, new_figure  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
HANDOFF = ROOT / "handoff" / "2026-11-19-etl-loi-va-api.md"
LABEL = {"setup_db": "Dựng schema, DDL, thủ tục", "nạp nguồn ban đầu": "Nạp nguồn ban đầu (đến 31/12/2017)", "pipeline full": "Pipeline full và kiểm thử",
         "11 đợt tăng dần": "11 đợt tăng dần (01/2018 → 11/2018)", "pipeline cuối": "Pipeline cuối: kiểm thử"}


def num(s):
    return float(s.replace(".", "").replace(",", "."))


rows, total = [], None
for ln in HANDOFF.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    if len(cells) != 3 or not ln.startswith("|"):
        continue
    name = cells[0].replace("**", "")
    if name.startswith("Cộng các bước"):
        total = num(cells[2].replace("**", ""))
        continue
    for key, lab in LABEL.items():
        if name.startswith(key):
            rows.append((lab, num(cells[2])))
assert len(rows) == 5, rows
s = round(sum(v for _, v in rows), 1)
assert total == 396.0 and s == 396.0, (s, total)

fig, ax = new_figure("pptx_full")
fig._slide_max_pt = 14
labs = [r[0] for r in rows][::-1]
vals = [r[1] for r in rows][::-1]
ax.barh(labs, vals, color="#6F55A8", height=0.62)
for i, v in enumerate(vals):
    ax.text(v + 4, i, ("%.1f" % v).replace(".", ","), va="center", fontsize=14)
ax.set_xlim(0, max(vals) * 1.15)
ax.set_xlabel("Giây (không gọi API); tổng %s giây" % ("%.1f" % s).replace(".", ","), fontsize=14)
ax.tick_params(labelsize=14)
ax.spines[["top", "right"]].set_visible(False)
finish(fig, "3-5-3_thoi_gian_dung_lai", kind="pptx_full", script="scripts/p13c_thoi_gian_nap.py")
print("tổng", s)
