"""Distributions of the main numeric variables with mean, median and the IQR outlier limit.
Run with the path of the .env file as the first argument (read-only queries)."""
from khung_ve import *
import sys
import numpy as np, psycopg2
from dotenv import dotenv_values
v = dotenv_values(sys.argv[1])
con = psycopg2.connect(host=v["DB_HOST"], port=v["DB_PORT"], user=v["DB_USER"], password=v["DB_PASSWORD"], dbname=v["DB_NAME"])
con.set_session(readonly=True); cur = con.cursor()
def q(s):
    cur.execute(s); return np.array([float(r[0]) for r in cur.fetchall()])
P = "extract(epoch from (order_delivered_customer_date-order_purchase_timestamp))/86400"
Q = "extract(epoch from (order_delivered_customer_date::date::timestamp-order_estimated_delivery_date::date::timestamp))/86400"
D = " from oltp.orders where order_delivered_customer_date is not null"
data = [("Giá dòng hàng (BRL, thang log)", q("select price from oltp.order_items"), True),
        ("Phí vận chuyển (BRL, thang log)", q("select freight_value from oltp.order_items"), True),
        ("Cân nặng (g, thang log)", q("select product_weight_g from oltp.order_items join oltp.products using(product_id) where product_weight_g is not null"), True),
        ("Thời gian giao (ngày)", q("select " + P + D), False),
        ("Ngày trễ so với hẹn (âm = sớm)", q("select " + Q + D), False)]
sc = q("select review_score from oltp.order_reviews")
fig, axs = plt.subplots(3, 2, figsize=(16 / 2.54, 14.5 / 2.54)); axs = axs.ravel()
def vn(x, d=0): return f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
for a, (t, x, lg) in zip(axs, data):
    m, md = x.mean(), np.median(x); q1, q3 = np.percentile(x, [25, 75]); hi = q3 + 1.5 * (q3 - q1)
    print(t, len(x), round(m, 2), round(md, 2), round(q1 - 1.5 * (q3 - q1), 2), round(hi, 2), ((x > hi) | (x < q1 - 1.5 * (q3 - q1))).sum())
    if lg:
        y = x[x > 0]; b = np.geomspace(np.percentile(y, .05), y.max(), 45); a.set_xscale("log")
        a.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda k, _: vn(k)))
    else: y = x; b = np.linspace(-40, 40, 41) if x.min() < 0 else np.linspace(0, 60, 41)
    n, _, pa = a.hist(y, bins=b, color="#8FB4F0")
    for p in pa:
        if p.get_x() >= hi: p.set_facecolor(ORANGE)
    a.axvline(md, color=BLUE, lw=1.6); a.axvline(m, color=INK, lw=1.4, ls="--"); a.axvline(hi, color=ORANGE, lw=1.4, ls=":")
    a.set_title(t, fontsize=9.5, fontweight="bold", loc="left"); d = 1 if not lg else 0
    a.text(.98, .95, f"trung vị {vn(md, d)}\ntrung bình {vn(m, d)}\nngưỡng IQR {vn(hi, d)}", transform=a.transAxes, ha="right", va="top", fontsize=9, bbox=dict(fc="white", ec="none", alpha=.8, pad=1))
    a.set_ylim(0, n.max() * 1.3); a.spines[["top", "right"]].set_visible(False)
    a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda k, _: vn(k / 1000)))
a = axs[5]; c = [100 * (sc == k).mean() for k in range(1, 6)]; print(c)
b = a.bar(range(1, 6), c, color=[ORANGE, ORANGE, "#B9BCC8", BLUE, BLUE], width=.7)
for k, z in zip(range(1, 6), c): a.text(k, z + 1, f"{z:.0f}%", ha="center", fontsize=9)
a.set_title("Điểm review (% số review)", fontsize=9.5, fontweight="bold", loc="left"); a.set_ylim(0, 68); a.spines[["top", "right"]].set_visible(False); a.set_yticks([])
fig.supylabel("nghìn dòng (hoặc nghìn đơn)", fontsize=9); fig.tight_layout(pad=.5, h_pad=1.0); save(fig, "3-1_phan_bo.png")
