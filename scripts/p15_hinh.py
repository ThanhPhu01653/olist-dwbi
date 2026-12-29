"""P15a: redraw the slide charts of parts Le / Hien / Phu at the exact size they are placed (so font size = size on the slide).
Read-only: SELECT on olist_full (EDA) and olist_dw (warehouse). Output: figures/p15/*.png (220 dpi).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "eda"))
from p8_common import q, orders_df, np, pd, plt  # noqa: E402
import psycopg2  # noqa: E402
from dotenv import dotenv_values  # noqa: E402
from matplotlib.colors import LogNorm  # noqa: E402
from statsmodels.tsa.seasonal import STL  # noqa: E402

OUT = ROOT / "figures" / "p15"
OUT.mkdir(parents=True, exist_ok=True)
BLUE, ORANGE, GREY, INK, PURPLE, GREEN, RED = "#2F6FDE", "#E8622C", "#9AA0A8", "#25223A", "#5B4BA6", "#2E9E6B", "#C8443F"
plt.rcParams.update({"font.family": "Arial", "font.size": 12.5, "axes.titlesize": 13.5, "axes.titleweight": "bold", "axes.labelsize": 12.5,
                     "xtick.labelsize": 12, "ytick.labelsize": 12, "legend.fontsize": 12, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#B9BDC6", "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.grid": True, "grid.color": "#E7E8EE", "grid.linewidth": 0.8, "axes.axisbelow": True, "figure.facecolor": "white",
                     "axes.facecolor": "white", "axes.titlelocation": "left", "axes.unicode_minus": False, "savefig.facecolor": "white"})


def dw(sql: str) -> pd.DataFrame:
    e = dotenv_values(ROOT / ".env")
    c = psycopg2.connect(host=e["DB_HOST"], port=e["DB_PORT"], user=e["DB_USER"], password=e["DB_PASSWORD"], dbname=e["DB_NAME"],
                         options="-c default_transaction_read_only=on")
    cur = c.cursor()
    cur.execute(sql)
    d = pd.DataFrame(cur.fetchall(), columns=[x[0] for x in cur.description])
    c.close()
    return d


def fig(w, h, *a, **k):
    f, ax = plt.subplots(*a, figsize=(w / 72, h / 72), layout="constrained", **k)
    return f, ax


def save(f, name):
    f.savefig(OUT / f"{name}.png", dpi=220)
    plt.close(f)
    print(name)


def vn(x, d=0):
    return f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def fmt(ax, which="y", d=0):
    getattr(ax, which + "axis").set_major_formatter(plt.FuncFormatter(lambda v, _: vn(v, d)))


def months(ax, idx, step=3, pos=None):
    p = range(len(idx)) if pos is None else pos
    ax.set_xticks([i for i in p if i % step == 0], [f"{idx[i].month:02d}/{idx[i].year}" for i in p if i % step == 0])


W, H, HK = 560, 356, 316  # chart area without / with the conclusion bar

day = q("SELECT order_purchase_timestamp::date d, count(*) n FROM oltp.orders GROUP BY 1 ORDER BY 1")
day["d"] = pd.to_datetime(day["d"])
day = day.set_index("d")["n"].asfreq("D", fill_value=0)
win = day["2017-01-01":"2018-08-31"].astype(float)

# 47 daily orders
f, ax = fig(W, H)
ax.plot(win.index, win, color="#A9C3F2", lw=0.9, label="Số đơn mỗi ngày")
ax.plot(win.index, win.rolling(7, center=True).mean(), color=BLUE, lw=2.4, label="Trung bình 7 ngày")
ax.annotate("24/11/2017\n1.176 đơn", (pd.Timestamp("2017-11-24"), 1176), xytext=(-86, -26), textcoords="offset points", fontweight="bold", color=ORANGE)
ax.set_ylabel("đơn/ngày"); fmt(ax); ax.set_ylim(0, 1250)
t = pd.date_range("2017-01-01", "2018-09-01", freq="4MS"); ax.set_xticks(t, [f"{x:%m/%Y}" for x in t])
ax.legend(loc="upper left", frameon=False)
save(f, "47_don_moi_ngay")

# 68 NULL columns
cnt = {}
for t, cols in {"oltp.orders": ["order_approved_at", "order_delivered_carrier_date", "order_delivered_customer_date"], "oltp.order_reviews": ["review_comment_title", "review_comment_message"],
                "oltp.products": ["product_category_name", "product_weight_g"], "crm.mql": ["origin"],
                "crm.closed_deals": ["lead_behaviour_profile", "has_company", "has_gtin", "average_stock", "declared_product_catalog_size", "business_type"]}.items():
    r = q("SELECT " + ", ".join(f"100.0*count(*) FILTER (WHERE {c} IS NULL)/count(*) AS {c}" for c in cols) + f" FROM {t}").iloc[0]
    for c in cols:
        cnt[(t.split(".")[1], c)] = float(r[c])
s = pd.Series(cnt).sort_values()
nghia = {"review_comment_title", "review_comment_message", "order_approved_at", "order_delivered_carrier_date", "order_delivered_customer_date"}
print(s.round(2).to_string())
f, ax = fig(W, H)
ax.barh(range(len(s)), s.values, color=[BLUE if c in nghia else ORANGE for _, c in s.index], height=0.68)
for i, v in enumerate(s.values):
    ax.text(v + 1, i, vn(v, 1 if v >= 0.1 else 2) + "%", va="center", fontsize=11.5)
short = {"declared_product_catalog_size": "declared_catalog_size", "order_delivered_customer_date": "delivered_customer_date", "order_delivered_carrier_date": "delivered_carrier_date"}
ax.set_yticks(range(len(s)), [short.get(c, c) for _, c in s.index], fontsize=11.5); ax.set_ylim(-0.6, len(s) - 0.4); ax.set_xlim(0, 107); ax.grid(axis="y", visible=False)
ax.set_xlabel("% dòng để trống (NULL)")
ax.legend([plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Rectangle((0, 0), 1, 1, color=ORANGE)], ["Trống có nghĩa", "Nguồn không khai báo"], loc="lower right", frameon=True, edgecolor="none")
save(f, "68_gia_tri_thieu")

# 71 orders per month, all data
m = day.resample("MS").sum()
f, ax = fig(W, HK)
inw = [(x >= pd.Timestamp("2017-01-01")) and (x <= pd.Timestamp("2018-08-31")) for x in m.index]
ax.bar(range(len(m)), m.values, color=[BLUE if i else GREY for i in inw], width=0.78)
k = int(np.argmax(m.values)); ax.text(k, m.max() + 90, vn(m.max()), ha="center", fontweight="bold")
for i, (v, g) in enumerate(zip(m.values, inw)):
    if not g: ax.text(i, v + 90, vn(v), ha="center", fontsize=11.5)
months(ax, m.index, 4); ax.set_ylabel("số đơn/tháng"); fmt(ax); ax.grid(axis="x", visible=False); ax.set_ylim(0, 8300)
ax.legend([plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Rectangle((0, 0), 1, 1, color=GREY)], ["Giai đoạn phân tích", "Tháng quá ít đơn, không dùng"], loc="upper left", frameon=False)
save(f, "71_don_theo_thang")

# 72, 73 Pareto
def pareto(ser, name, top, xl, mark):
    ser = ser.sort_values(ascending=False); cum = ser.cumsum() / ser.sum() * 100
    k = int((cum < 80).sum()) + 1
    print(name, len(ser), k, round(100 * k / len(ser), 1), "top5", round(cum.iloc[4], 1), "top1", round(cum.iloc[0], 1))
    f, (a, b) = fig(W, H, 1, 2, width_ratios=[1.25, 1])
    h = ser.head(top)[::-1] / mark
    a.barh(range(top), h.values, color=[ORANGE if i >= top - 5 else BLUE for i in range(top)], height=0.7)
    for i, v in enumerate(h.values): a.text(v, i, " " + vn(v, 2 if mark == 1e6 else 0), va="center")
    a.set_yticks(range(top), h.index); a.set_xlim(0, h.max() * 1.22); a.grid(axis="y", visible=False); a.set_xlabel(xl); fmt(a, "x", 1 if mark == 1e6 else 0)
    a.set_title(f"{top} {'danh mục' if mark == 1e6 else 'seller'} lớn nhất")
    x = np.arange(1, len(ser) + 1) / len(ser) * 100
    b.plot(x, cum.values, color=BLUE, lw=2.4); b.axhline(80, color=ORANGE, ls="--", lw=1.3); b.axvline(100 * k / len(ser), color=ORANGE, ls="--", lw=1.3)
    b.plot([100 * k / len(ser)], [cum.iloc[k - 1]], "o", color=ORANGE, ms=7)
    b.text(100 * k / len(ser) + 4, 62, f"{vn(k)}/{vn(len(ser))}\n({vn(100 * k / len(ser), 1)}%)\ntạo 80% GMV", fontweight="bold", va="top")
    b.set_title("Tỷ trọng cộng dồn"); b.set_xlabel("% " + ("danh mục" if mark == 1e6 else "seller")); b.set_ylabel("% GMV"); b.set_ylim(0, 104); b.set_xlim(0, 101)
    save(f, name)


base = "FROM oltp.order_items i JOIN oltp.orders o USING (order_id) LEFT JOIN oltp.products p USING (product_id) LEFT JOIN oltp.product_category_name_translation t USING (product_category_name) JOIN oltp.sellers s USING (seller_id) WHERE o.order_status NOT IN ('canceled','unavailable')"
c = q(f"SELECT coalesce(t.product_category_name_english, p.product_category_name, 'unknown') k, sum(price) v {base} GROUP BY 1").set_index("k")["v"].astype(float)
pareto(c, "72_pareto_danh_muc", 10, "GMV (triệu BRL)", 1e6)
c = q(f"SELECT left(seller_id,6)||' ('||seller_state||')' k, sum(price) v {base} GROUP BY seller_id, seller_state").set_index("k")["v"].astype(float)
pareto(c, "73_pareto_seller", 10, "GMV (nghìn BRL)", 1e3)

# 79 hexbin price vs freight
it = q("SELECT price::float p, freight_value::float f FROM oltp.order_items WHERE freight_value > 0")
f, ax = fig(W, H)
hb = ax.hexbin(it.p, it.f, xscale="log", yscale="log", gridsize=48, mincnt=1, norm=LogNorm(), cmap="Blues")
b = pd.qcut(it.p, 20, duplicates="drop"); g = it.groupby(b, observed=True).median()
ax.plot(g.p, g.f, color=ORANGE, lw=2.6, marker="o", ms=4, label="Trung vị phí theo mức giá")
ax.set_xlabel("Giá (BRL, thang log)"); ax.set_ylabel("Phí vận chuyển (BRL, thang log)")
ax.set_ylim(1, 500); ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1.000"]); ax.set_yticks([1, 10, 100], ["1", "10", "100"]); ax.legend(loc="lower right", frameon=False)
cb = f.colorbar(hb, ax=ax, shrink=0.9); cb.set_label("số dòng hàng"); cb.outline.set_visible(False); cb.ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1.000"])
save(f, "79_gia_phi")
print("79 trung vi phi, nhom gia thap/cao:", g.f.iloc[0], g.f.iloc[-1], g.p.iloc[0], g.p.iloc[-1])

# 80, 81 association heatmaps (values published in handoff/2026-11-14-P8-eda.md, recomputed here)
from scipy.stats import chi2_contingency  # noqa: E402
df = orders_df(); df["review_group"] = df["review_group"].astype("object")
CAT = {"payment_type": "Thanh toán", "category_group": "Ngành hàng", "customer_region": "Vùng khách", "seller_region": "Vùng seller", "order_status": "Trạng thái", "is_late": "Giao trễ", "review_group": "Review"}


def cv(a, b):
    t = pd.crosstab(a, b); r, k = t.shape; n = t.values.sum(); p2 = chi2_contingency(t, correction=False)[0] / n
    p2 = max(0, p2 - (k - 1) * (r - 1) / (n - 1)); rc = r - (r - 1) ** 2 / (n - 1); kc = k - (k - 1) ** 2 / (n - 1)
    return np.sqrt(p2 / min(kc - 1, rc - 1)) if min(kc, rc) > 1 else np.nan


cols = list(CAT); M = np.full((7, 7), np.nan)
for i, a in enumerate(cols):
    for j in range(i):
        x = df[[a, cols[j]]].dropna(); M[i, j] = cv(x[a], x[cols[j]])


def heat(M, xs, ys, name, vmax, w=W, h=H, rot=0):
    f, ax = fig(w, h); ax.grid(False)
    im = ax.imshow(M, cmap="Blues", vmin=0, vmax=vmax, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            if not np.isnan(M[i, j]):
                ax.text(j, i, vn(M[i, j], 2), ha="center", va="center", fontsize=13, color="white" if M[i, j] > vmax * 0.55 else INK, fontweight="bold" if M[i, j] >= 0.2 else "normal")
    ax.set_xticks(range(len(xs)), xs, rotation=rot, ha="right" if rot else "center"); ax.set_yticks(range(len(ys)), ys); ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_xticks(np.arange(-.5, len(xs)), minor=True); ax.set_yticks(np.arange(-.5, len(ys)), minor=True); ax.grid(which="minor", color="white", lw=2); ax.tick_params(which="minor", length=0)
    save(f, name)


heat(M[1:, :-1], [x.replace(" ", "\n") for x in list(CAT.values())[:-1]], list(CAT.values())[1:], "80_cramer_v", 0.5)


def eta(ca, nu):
    d = pd.DataFrame({"c": ca, "x": nu.astype(float)}).dropna(); g = d.x.mean()
    return np.sqrt(d.groupby("c").x.agg(lambda s: len(s) * (s.mean() - g) ** 2).sum() / ((d.x - g) ** 2).sum())


NUM = {"delay_days": "Số ngày trễ", "lead_days": "Thời gian giao", "review_score": "Điểm review", "main_price": "Giá hàng"}
CE = ["customer_region", "seller_region", "category_group", "payment_type", "is_late", "order_status"]
heat(np.array([[eta(df[c], df[n]) for c in CE] for n in NUM]), [CAT[c].replace(" ", "\n") for c in CE], list(NUM.values()), "81_eta", 0.7)

# 82 distance
d = dw("SELECT distance_band_no b, avg(freight_value)::float f, avg(lead_days) FILTER (WHERE is_delivered::int=1)::float l FROM mart_fulfillment.v_shipping_distance WHERE has_distance::int=1 GROUP BY 1 ORDER BY 1"); print(d)
f, (a, b) = fig(W, HK, 1, 2)
lab = ["dưới 100", "100–500", "500–\n1.000", "trên\n1.000"]
for ax, v, t, col, dd in [(a, [11.75, 18.40, 21.12, 31.65], "Phí vận chuyển TB (BRL)", BLUE, 1), (b, [6.5, 11.4, 14.2, 19.0], "Thời gian giao TB (ngày)", ORANGE, 1)]:
    ax.bar(range(4), v, color=col, width=0.68)
    for i, y in enumerate(v): ax.text(i, y, vn(y, dd), ha="center", va="bottom", fontweight="bold", fontsize=13)
    ax.set_xticks(range(4), lab); ax.set_title(t); ax.grid(axis="x", visible=False); ax.set_ylim(0, max(v) * 1.13); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlabel("Khoảng cách seller → khách (km)")
save(f, "82_khoang_cach")

# 83 review vs delay
f, ax = fig(W, H)
v, neg = [4.29, 4.03, 3.29, 2.10, 1.70], [9.2, 12.4, 32.2, 67.7, 79.1]
ax.bar(range(5), v, color=[BLUE, BLUE, ORANGE, ORANGE, ORANGE], width=0.66)
for i, y in enumerate(v): ax.text(i, y + .06, vn(y, 2), ha="center", fontweight="bold", fontsize=14); ax.text(i, 0.18, vn(neg[i], 0 if neg[i] >= 10 else 1) + "%\ntiêu cực", ha="center", color="white", fontsize=12)
ax.set_xticks(range(5), ["Giao sớm", "Đúng ngày", "Trễ\n1–3 ngày", "Trễ\n4–7 ngày", "Trễ trên\n7 ngày"]); ax.set_ylabel("Điểm review trung bình"); ax.set_ylim(0, 5); ax.grid(axis="x", visible=False)
save(f, "83_tre_va_review")

# 84 late rate by state
st = [("AL", 21.4), ("MA", 17.4), ("SE", 15.2), ("PI", 13.9), ("CE", 13.8), ("RR", 12.2), ("BA", 12.2), ("RJ", 12.1), ("PA", 11.2), ("ES", 10.7), ("PB", 10.4), ("TO", 9.9), ("MS", 9.7), ("PE", 9.6)]
NE = {"AL", "MA", "SE", "PI", "CE", "BA", "PB", "PE", "RN"}; NO = {"RR", "PA", "TO"}; SD = {"RJ", "ES"}
f, ax = fig(W, HK)
ax.bar(range(14), [y for _, y in st], color=[RED if s in NE else ORANGE if s in NO else BLUE if s in SD else GREY for s, _ in st], width=0.74)
for i, (_, y) in enumerate(st): ax.text(i, y + .25, vn(y, 0) if y >= 10 else vn(y, 1), ha="center", fontsize=12.5)
ax.axhline(6.8, color=INK, ls="--", lw=1.3); ax.set_xlim(-.6, 15.3); ax.text(13.55, 7.1, "toàn quốc\n6,8%", fontsize=12, va="bottom")
ax.set_xticks(range(14), [s for s, _ in st]); ax.set_ylabel("% đơn đã giao bị trễ"); ax.grid(axis="x", visible=False); ax.set_ylim(0, 23.5)
ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in (RED, ORANGE, BLUE, GREY)], ["Nordeste", "Norte", "Sudeste", "Centro-Oeste"], loc="upper right", ncols=2, frameon=False)
save(f, "84_tre_theo_bang")

# 86 monthly orders and GMV
g = dw("""SELECT d.year_month ym, count(DISTINCT i.order_id) o, sum(i.price)::float g FROM dw.fact_order_item i JOIN dw.dim_date d ON d.date_key=i.purchase_date_key
          JOIN dw.dim_order_status s USING (order_status_key) WHERE s.status_group<>'Failed' AND i.purchase_date_key BETWEEN 20170101 AND 20180831 GROUP BY 1 ORDER BY 1""")
g.index = pd.date_range("2017-01-01", periods=20, freq="MS"); print(g.head(2), g.g.sum())
f, (a, b) = fig(W, H, 2, 1, sharex=True)
for ax, y, col, t in [(a, g.o, BLUE, "Số đơn mỗi tháng (nghìn)"), (b, g.g / 1e3, ORANGE, "GMV mỗi tháng (triệu BRL)")]:
    y = y.astype(float) / 1e3
    ax.bar(range(20), y, color=[col if i != 10 else PURPLE for i in range(20)], width=0.76); ax.set_title(t); ax.grid(axis="x", visible=False); ax.set_ylim(0, y.max() * 1.18)
    ax.text(10, y.iloc[10] * 1.02, vn(y.iloc[10], 2 if ax is b else 1), ha="center", fontweight="bold"); fmt(ax, "y", 1 if ax is b else 0)
b.set_yticks([0, .5, 1])
months(b, g.index, 3)
save(f, "86_don_gmv_thang")

# 87 weekday x hour
hh = q("SELECT extract(isodow FROM order_purchase_timestamp)::int dw, extract(hour FROM order_purchase_timestamp)::int h, count(*) n FROM oltp.orders WHERE order_purchase_timestamp>='2017-01-01' AND order_purchase_timestamp<'2018-09-01' GROUP BY 1,2").pivot(index="dw", columns="h", values="n").fillna(0)
f, ax = fig(W, H); ax.grid(False)
im = ax.imshow(hh.values, cmap="Blues", aspect="auto"); ax.set_yticks(range(7), ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]); ax.set_xticks(range(0, 24, 3), [f"{x}h" for x in range(0, 24, 3)])
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0); ax.set_xlabel("Giờ đặt hàng"); cb = f.colorbar(im, ax=ax, shrink=.9); cb.set_label("số đơn (20 tháng)"); cb.outline.set_visible(False); fmt(cb.ax, "y")
save(f, "87_thu_gio"); print("87 gio cao nhat", hh.sum().idxmax(), hh.stack().idxmax(), hh.stack().max(), "0-5h %", 100 * hh.loc[:, 0:5].values.sum() / hh.values.sum())


# 88, 89 STL
def stl(ser, per, name, titles, monthly=False):
    r = STL(ser.values if False else ser, period=per, robust=True).fit()
    ft = 1 - np.var(r.resid) / np.var(r.trend + r.resid); fs = 1 - np.var(r.resid) / np.var(r.seasonal + r.resid); print(name, round(ft, 3), round(fs, 3))
    f, axs = fig(W, HK, 4, 1, sharex=True)
    for ax, y, t, c in zip(axs, (ser, r.trend, r.seasonal, r.resid), titles, (BLUE, ORANGE, GREEN, "#777777")):
        ax.plot(ser.index, y, color=c, lw=1.1 if not monthly else 2, marker="o" if monthly else None, ms=3); ax.set_title(t, fontsize=12.5, pad=2); fmt(ax); ax.locator_params(axis="y", nbins=3); ax.tick_params(axis="y", labelsize=11)
    tk = pd.date_range("2017-01-01", "2018-08-01" if monthly else "2018-09-01", freq="3MS"); axs[-1].set_xticks(tk, [f"{x:%m/%Y}" for x in tk], fontsize=11.5)
    save(f, name)


stl(win, 7, "88_stl_ngay", ["Số đơn mỗi ngày", "Xu hướng", "Mùa vụ trong tuần", "Phần dư"])
stl(win.resample("MS").sum(), 12, "89_stl_thang", ["Số đơn mỗi tháng", "Xu hướng", "Thành phần 12 tháng (chưa đủ hai chu kỳ)", "Phần dư"], True)

# 90 Black Friday
bf = win["2017-11-01":"2017-12-10"]
f, ax = fig(W, H)
ax.axhline(bf[:23].mean(), color=GREY, ls="--", lw=1.4); ax.text(bf.index[0], 40, "TB 01–23/11: 178 đơn/ngày", fontsize=12)
ax.plot(bf.index, bf, color=BLUE, lw=2.3, marker="o", ms=4); ax.plot([pd.Timestamp("2017-11-24")], [1176], "o", color=ORANGE, ms=10)
ax.annotate("Black Friday 24/11\n1.176 đơn, gấp 6,6 lần", (pd.Timestamp("2017-11-24"), 1176), xytext=(-168, -26), textcoords="offset points", fontweight="bold", color=ORANGE, fontsize=13.5)
t = pd.date_range("2017-11-01", "2017-12-10", freq="7D"); ax.set_xticks(t, [f"{x:%d/%m}" for x in t]); ax.set_ylabel("đơn/ngày"); ax.set_ylim(0, 1260); fmt(ax)
save(f, "90_black_friday"); print("BF", bf[:23].mean(), bf["2017-11-25":].mean())

# new slide: trend, seasonality, forecast (forecast values read from the Power BI Forecast tooltip of DB1)
f, ax = plt.subplot_mosaic([["a", "a"], ["b", "c"]], figsize=(W / 72, 366 / 72), layout="constrained", height_ratios=[1.35, 1])
A = ax["a"]; y = g.g / 1e6; A.plot(range(20), y, color=BLUE, lw=2.6, marker="o", ms=4)
fc, lo, hi = [0.846572, 0.844285, 0.841997], [0.629826, 0.615745, 0.602178], [1.063319, 1.072824, 1.081815]
A.fill_between([19, 20, 21, 22], [y.iloc[-1]] + lo, [y.iloc[-1]] + hi, color=GREY, alpha=.35, lw=0); A.plot([19, 20, 21, 22], [y.iloc[-1]] + fc, color=INK, lw=2, ls="--")
A.annotate("1,00", (10, y.iloc[10]), xytext=(0, 5), textcoords="offset points", ha="center", fontweight="bold"); A.text(21, 0.40, "dự báo 0,85–0,84\nvùng tin cậy 95%", ha="center", fontsize=12)
al = pd.date_range("2017-01-01", periods=23, freq="MS"); months(A, al, 4); A.set_title("GMV theo tháng và dự báo 3 tháng (triệu BRL)"); fmt(A, "y", 1); A.set_ylim(0, 1.2); A.set_xlim(-.5, 23)
B = ax["b"]; v = [187.7, 184.8, 180.2, 169.0, 161.8, 126.1, 138.7]; B.bar(range(7), v, color=[ORANGE] + [BLUE] * 4 + [GREY, BLUE], width=.72); B.set_xticks(range(7), ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]); B.set_title("Đơn trung bình theo thứ"); B.grid(axis="x", visible=False); B.set_ylim(0, 225)
for i in (0, 5): B.text(i, v[i] + 4, vn(v[i]), ha="center", fontweight="bold")
C = ax["c"]; C.plot(bf.index, bf, color=BLUE, lw=2); C.plot([pd.Timestamp("2017-11-24")], [1176], "o", color=ORANGE, ms=8); C.text(pd.Timestamp("2017-11-22"), 1000, "1.176 đơn", ha="right", fontweight="bold", color=ORANGE); C.set_title("Quanh Black Friday 2017"); t = pd.to_datetime(["2017-11-01", "2017-11-24", "2017-12-10"]); C.set_xticks(t, ["01/11", "24/11", "10/12"]); C.set_ylim(0, 1320); fmt(C)
save(f, "149_xu_the_mua_vu_du_bao")

# 194 nominal, real (IPCA) and USD
r = dw("SELECT r.year_month, r.gmv_nominal::float n, r.gmv_real::float r, u.gmv_usd::float u FROM mart_market.v_gmv_real_month r JOIN mart_market.v_gmv_usd_month u USING (year_month) WHERE r.in_window ORDER BY 1")
a7, a8 = r[r.year_month.between("2017-01", "2017-08")], r[r.year_month.between("2018-01", "2018-08")]
gr = [100 * (a8[c].sum() / a7[c].sum() - 1) for c in "nru"]; print("tang truong", gr, a7.u.sum(), a8.u.sum())
f, (a, b, c) = fig(874, HK, 1, 3, width_ratios=[1.25, 1.1, 1])
a.plot(range(20), r.n / 1e6, color=BLUE, lw=2.5, label="Danh nghĩa"); a.plot(range(20), r.r / 1e6, color=ORANGE, lw=2.5, ls="--", label="Đã trừ lạm phát (IPCA)"); a.set_title("GMV theo tháng (triệu BRL)"); a.legend(loc="lower right", frameon=False)
b.bar(range(20), r.u / 1e3, color=GREEN, width=.75); b.set_title("GMV theo tháng (nghìn USD)"); b.grid(axis="x", visible=False)
for ax in (a, b): months(ax, g.index, 6); fmt(ax, "y", 1 if ax is a else 0); ax.set_ylim(0)
c.bar(range(3), gr, color=[BLUE, ORANGE, GREEN], width=.68); c.set_xticks(range(3), ["Danh nghĩa", "Đã trừ\nlạm phát", "USD"]); c.set_title("Tăng T1–8/2018 so với 2017"); c.set_yticks([]); c.grid(False); c.set_ylim(0, 160)
for i, y in enumerate(gr): c.text(i, y + 3, "+" + vn(y) + "%", ha="center", fontweight="bold", fontsize=15)
save(f, "194_gmv_ba_cach_tinh")
