"""P13b: third Pareto (GMV by customer state) for slide s2-10; figure via slide_fig, numbers to handoff.

Scope: orders not in the Failed group, purchase date 2017-01-01..2018-08-31 (dashboard window).
Run from the repo root: python scripts/p13b_pareto_bang.py
"""
import json
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import text

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from etl.db import get_engine  # noqa: E402
from slide_fig import finish, new_figure  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

SQL = """
select g.state_code, sum(i.price) as gmv
from dw.fact_order_item i
join dw.dim_order_status s using (order_status_key)
join dw.dim_customer c using (customer_key)
join dw.dim_geography g on g.geography_key = c.geography_key
where s.status_group <> 'Failed' and i.purchase_date_key between 20170101 and 20180831
group by 1 order by 2 desc
"""

with get_engine().connect() as cn:
    df = pd.read_sql(text(SQL), cn)
tot = float(df.gmv.sum())
df["share"] = df.gmv / tot
df["cum"] = df.share.cumsum()
n80 = int((df.cum < 0.8).sum() + 1)
top = df.iloc[0]
res = dict(total=tot, n_states=len(df), n80=n80, top_state=top.state_code, top_share=float(top.share), top3=float(df.share.head(3).sum()),
           cum_at_n80=float(df.cum.iloc[n80 - 1]), states80=list(df.state_code.head(n80)))
(ROOT / "slides-pptx" / "_pareto_bang.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))

fig, ax = new_figure("pptx_left")
fig._slide_max_pt = 14
ax.bar(df.state_code, df.gmv / 1e6, color="#6F55A8")
ax.set_ylabel("GMV (triệu BRL)", fontsize=13)
ax.set_xlabel("Bang của khách (sắp theo GMV giảm dần)", fontsize=13)
ax2 = ax.twinx()
ax2.plot(df.state_code, df.cum * 100, color="#F28E2B", marker="o", ms=3)
ax2.axhline(80, color="#8A94A6", ls="--", lw=1)
ax2.set_ylim(0, 105)
ax2.set_ylabel("GMV tích lũy (%)", fontsize=13)
ax.tick_params(axis="x", labelsize=11, labelrotation=90)
ax.tick_params(axis="y", labelsize=12)
ax2.tick_params(axis="y", labelsize=12)
finish(fig, "3-3-1_pareto_bang_khach", kind="pptx_left", script="scripts/p13b_pareto_bang.py")
