"""P13d: redraw the two charts that were unreadable on the pptx (slide s1-38 and s2-07), at insertion size, text >= 12 pt.

- 2-4_tan_suat_cap_nhat: six small panels squeezed into one picture -> two panels (orders per day with the Black Friday peak, orders per month).
- 3-3-1_orders_per_month: the legend sat on top of the 7.544 label -> legend moved below the plot area.
Runs on olist_full. Run from the repo root: python scripts/p13d_bieu_do.py
"""
import sys
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "eda"))
from common import BLUE, INK2, MUTED, ORANGE, n, q, vn_axis  # noqa: E402
from slide_fig import finish, new_figure  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
W0, W1 = "2017-01-01", "2018-08-31"
FS = 13

# ----------------------------------------------------------------------------- orders per day and per month
d = q("SELECT order_purchase_timestamp::date AS d, count(*) AS v FROM oltp.orders GROUP BY 1")
d["d"] = pd.to_datetime(d["d"])
s = d.set_index("d")["v"].sort_index()
day = s[(s.index >= W0) & (s.index <= W1)].asfreq("D", fill_value=0)
mon = s[(s.index >= "2016-09-01") & (s.index <= "2018-10-31")].resample("MS").sum()

fig, (a1, a2) = new_figure("pptx_full", ncols=2, gridspec_kw={"width_ratios": [1.05, 1]})
fig._slide_max_pt = 14
a1.plot(day.index, day.values, color=BLUE, lw=0.8, alpha=0.5, label="theo ngày")
a1.plot(day.index, day.rolling(7, center=True).mean(), color=ORANGE, lw=2.0, label="TB trượt 7 ngày")
pk = day.idxmax()
a1.annotate("Black Friday\n%s: %s đơn" % (pk.strftime("%d/%m/%Y"), n(int(day.max()))), (pk, day.max()), xytext=(30, -8), textcoords="offset points",
            fontsize=FS, color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
a1.set_title("Số đơn mỗi ngày", fontsize=FS + 1, loc="left")
vn_axis(a1)
a1.legend(fontsize=12, loc="upper left", frameon=False)
a1.xaxis.set_major_locator(mdates.MonthLocator(interval=4))
a1.xaxis.set_major_formatter(mdates.DateFormatter("%m/%Y"))
a1.yaxis.set_major_locator(MaxNLocator(5))
a1.tick_params(axis="x", labelsize=12)
a1.tick_params(axis="y", labelsize=12)
a2.bar(mon.index, mon.values, width=22, color=BLUE)
i = int(mon.values.argmax())
a2.annotate(n(int(mon.values[i])), (mon.index[i], mon.values[i]), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=FS, color=INK2)
a2.set_title("Số đơn mỗi tháng", fontsize=FS + 1, loc="left")
vn_axis(a2)
a2.margins(x=0.02)
a2.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
a2.xaxis.set_major_formatter(mdates.DateFormatter("%m/%Y"))
a2.yaxis.set_major_locator(MaxNLocator(5))
a2.tick_params(axis="x", labelrotation=30, labelsize=12)
a2.tick_params(axis="y", labelsize=12)
finish(fig, "2-4_tan_suat_cap_nhat", kind="pptx_full", script="scripts/p13d_bieu_do.py")

# ----------------------------------------------------------------------------- orders per month, whole period
m = q("SELECT to_char(order_purchase_timestamp, 'YYYY-MM') AS month, count(*) AS orders FROM oltp.orders GROUP BY 1 ORDER BY 1")
allm = pd.period_range(m.month.min(), m.month.max(), freq="M").astype(str)
m = m.set_index("month").reindex(allm, fill_value=0).rename_axis("month").reset_index()
inwin = (m.month >= "2017-01") & (m.month <= "2018-08")
fig, ax = new_figure("pptx_full")
fig._slide_max_pt = 14
bars = ax.bar(m.month, m.orders, color=[BLUE if w else MUTED for w in inwin], width=0.75)
ax.set_xticks(range(len(m)), m.month, rotation=60, ha="right", fontsize=11)
for b, v, w in zip(bars, m.orders, inwin):
    if (not w) or v == m.orders.max():
        ax.annotate(n(int(v)), (b.get_x() + b.get_width() / 2, v), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=12, color=INK2)
vn_axis(ax)
ax.tick_params(axis="y", labelsize=12)
ax.set_ylabel("Số đơn hàng (theo ngày mua)", fontsize=FS)
ax.grid(axis="x", visible=False)
ax.set_ylim(0, m.orders.max() * 1.12)
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Rectangle((0, 0), 1, 1, color=MUTED)],
          labels=["Giai đoạn dùng cho xu hướng (01/2017 – 08/2018)", "Loại khỏi dashboard xu hướng"], loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=2, fontsize=12, frameon=False)
finish(fig, "3-3-1_orders_per_month", kind="pptx_full", script="scripts/p13d_bieu_do.py")
