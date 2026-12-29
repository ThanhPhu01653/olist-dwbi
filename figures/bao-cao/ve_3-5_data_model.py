"""Data model figures: overview (facts vs dimensions) and physical model (from dw_schema.json)."""
import json
from khung_ve import *
FC, DC = ORANGE, BLUE

# ---------- overview ----------
fig, ax = canvas(16, 12.6)
cw = 15.9 / 6
C = [0.05 + cw * (i + .5) for i in range(6)]
def dim(x1, x2, y, h, t, sub=None):
    box(ax, x1, y, x2 - x1, h, fc=LBLUE, ec=DC, lw=1.2, r=0.08, z=3)
    if sub:
        text(ax, (x1 + x2) / 2, y + h * .33, t, fs=9.5, bold=True, ha="center", c="#1C4FA8")
        text(ax, (x1 + x2) / 2, y + h * .72, sub, fs=9, ha="center")
    else: text(ax, (x1 + x2) / 2, y + h / 2, t, fs=9.5, bold=True, ha="center", c="#1C4FA8", linespacing=1.15)
def ln(x, y1, y2): line(ax, [(x, y1), (x, y2)], c="#5C6470", lw=1.2, z=1)
F = [("Thanh toán", "fact_payment", "103.886"), ("Đánh giá", "fact_review", "99.224"), ("Giao hàng", "fact_order_\nfulfillment", "99.441"),
     ("Dòng hàng", "fact_order_\nitem", "112.650"), ("Người bán\ntheo tháng", "fact_seller_\nmonthly", "36.583"), ("Thu hút\nngười bán", "fact_lead_\nfunnel", "8.000")]
FY, FH = 2.2, 3.1
dim(0.05, C[3] - 0.05, 0.1, 1.05, "dim_customer", "khách hàng, dùng chung cho 4 fact")
dim(C[3] + 0.05, 15.95, 0.1, 1.05, "dim_seller", "người bán, nối bán hàng với thu hút")
for i in range(3): ln(C[i], 1.1, FY + .1)
ln(C[3] - 0.45, 1.1, FY + .1); ln(C[3] + 0.45, 1.1, FY + .1); ln(C[4], 1.1, FY + .1); ln(C[5], 1.1, FY + .1)
for i, (n, t, r) in enumerate(F):
    box(ax, C[i] - 1.22, FY, 2.44, FH, fc=FC, ec="#8A3A08", lw=1.8, r=0.06, z=3)
    text(ax, C[i], FY + 0.62, n, fs=11, bold=True, c="white", ha="center", linespacing=1.05)
    text(ax, C[i], FY + 1.72, t, fs=9, c="white", ha="center", linespacing=1.05)
    text(ax, C[i], FY + 2.68, r + " dòng", fs=9.5, bold=True, c="white", ha="center")
b, D = FY + FH, 11.35
yA, yB, yC, h = 6.1, 7.6, 9.1, 1.0
dim(C[0] - 0.85, C[0] + 1.75, yA, h, "dim_payment_\ntype"); ln(C[0], b, yA)
dim(C[2] - 0.6, C[3] - 0.35, yA, h, "dim_order_status"); ln(C[2], b, yA); ln(C[3] - 0.6, b, yA)
dim(C[2] - 1.0, C[3] + 0.05, yB, h, "dim_geography"); ln(C[2] - 0.8, b, yB); ln(C[3] - 0.15, b, yB)
dim(C[3] + 0.35, C[4] - 0.12, yA, h, "dim_product"); ln(C[3] + 0.8, b, yA)
for y, t in ((yA, "dim_lead_origin"), (yB, "dim_lead_profile"), (yC, "dim_sales_rep")): dim(C[4] + 0.8, 15.84, y, h, t)
ln(C[5], b, yA - .2); box(ax, C[4] + 0.62, yA - 0.2, 15.99 - C[4] - 0.62, 4.35, ec=DC, fc="white", ls="--", lw=1.0, z=2)
dim(0.05, 15.95, 10.45, 1.05, "dim_date", "ngày, dùng chung cho cả 6 fact, nhiều vai: mua, duyệt, giao, liên hệ, chốt…")
ln(C[0] - 1.0, b, 10.5); ln(C[1], b, 10.5); ln(C[2] - 1.12, b, 10.5); ln(C[3] + 0.22, b, 10.5); ln(C[4] + 0.1, b, 10.5)
line(ax, [(C[5] - 1.05, b), (C[5] - 1.05, 5.6), (C[4] + 0.42, 5.6), (C[4] + 0.42, 10.5)], c="#5C6470", lw=1.2, z=1)
box(ax, 0.3, 11.85, 0.9, 0.5, fc=FC, ec="#8A3A08", r=0.04); text(ax, 1.35, 12.1, "Fact: số đo của một quy trình", fs=9)
box(ax, 7.0, 11.85, 0.9, 0.5, fc=LBLUE, ec=DC, r=0.04); text(ax, 8.05, 12.1, "Dimension: góc nhìn để chia số đo", fs=9)
save(fig, "3-5_tong_quan_fact_dimension.png")

# ---------- physical model ----------
S = json.load(open(HERE / "dw_schema.json", encoding="utf8"))
SKIP = {"dw_created_at", "dw_updated_at", "etl_batch_id"}
def ty(t): return (t.replace("character varying", "varchar").replace("character", "char").replace("timestamp without time zone", "timestamp")
                   .replace("double precision", "double").replace("integer", "int").replace("boolean", "bool").replace("smallint", "smallint"))
def table(ax, x, y, w, t, fact):
    cols = [c for c in S[t] if c[0] not in SKIP]
    rh, hh = 0.385, 0.55
    c, lc = (FC, LORANGE) if fact else (DC, LBLUE)
    H = hh + rh * len(cols) + 0.08
    ax.add_patch(Rectangle((x, y), w, H, fc="white", ec=c, lw=1.1, zorder=1))
    ax.add_patch(Rectangle((x, y), w, hh, fc=c, ec=c, zorder=2))
    text(ax, x + 0.12, y + hh / 2, t, fs=9.5, bold=True, c="white")
    for i, (a, tt, pk, fk) in enumerate(cols):
        yy = y + hh + rh * (i + .5) + 0.03
        if pk or fk: ax.add_patch(Rectangle((x + .02, yy - rh / 2), w - .04, rh, fc=lc, ec="none", zorder=1.5))
        text(ax, x + 0.1, yy, "PK" if pk else ("FK" if fk else ""), fs=9, bold=True, c="#B3261E" if pk else "#1C4FA8")
        text(ax, x + 0.72, yy, a, fs=9, bold=bool(pk))
        text(ax, x + w - 0.1, yy, ("→ " + fk) if fk else ty(tt), fs=9, ha="right", c="#1C4FA8" if fk else "#555")
    return H
def page(cols, name, fact, hmax):
    fig, ax = canvas(16, hmax)
    m = 0
    for k, ts in enumerate(cols):
        y = 0.05
        for t in ts: y += table(ax, 0.05 + k * 8.05, y, 7.85, t, fact) + 0.3
        m = max(m, y); print(name, k, round(y, 2))
    save(fig, name)
page([["fact_order_fulfillment", "fact_payment"], ["fact_order_item", "fact_review"]], "3-5_vat_ly_fact_1.png", True, 15.9)
page([["fact_lead_funnel"], ["fact_seller_monthly"]], "3-5_vat_ly_fact_2.png", True, 7.55)
page([["dim_date", "dim_geography", "dim_order_status"], ["dim_seller", "dim_customer", "dim_payment_type"]], "3-5_vat_ly_dim_1.png", False, 18.3)
page([["dim_product"], ["dim_lead_profile", "dim_lead_origin", "dim_sales_rep"]], "3-5_vat_ly_dim_2.png", False, 8.3)
