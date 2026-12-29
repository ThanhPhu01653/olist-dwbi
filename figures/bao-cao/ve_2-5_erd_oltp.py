"""Source ERD: overall view, fields that go to the warehouse, and source-to-target matrix."""
from khung_ve import *
COL = {"m": (BLUE, LBLUE), "g": (ORANGE, LORANGE), "t": (GREEN, LGREEN), "r": (PURPLE, LPURPLE)}

# ---------- 1. overall ERD ----------
fig, ax = canvas(16, 9.6)
W, H = 2.95, 1.25
X = [0.05, 4.25, 8.45, 12.65]; Y = [0.35, 3.35, 6.35]
N = {"order_payments": (1, 0, "g", "5 cột"), "category_translation": (2, 0, "r", "2 cột"), "products": (3, 0, "m", "9 cột"),
     "customers": (0, 1, "m", "5 cột"), "orders": (1, 1, "g", "8 cột"), "order_items": (2, 1, "g", "7 cột"), "sellers": (3, 1, "m", "4 cột"),
     "geolocation": (0, 2, "r", "6 cột"), "order_reviews": (1, 2, "t", "7 cột"), "mql": (2, 2, "t", "4 cột"), "closed_deals": (3, 2, "t", "14 cột")}
for n, (i, j, g, s) in N.items():
    c, lc = COL[g]
    box(ax, X[i], Y[j], W, H, fc=lc, ec=c, lw=2.4 if n == "orders" else 1.3, r=0.06, z=3)
    nn = n.replace("category_", "category_\n"); text(ax, X[i] + W / 2, Y[j] + (0.45 if nn == n else 0.42), nn, fs=10 if nn == n else 9.5, bold=True, ha="center", linespacing=0.95); text(ax, X[i] + W / 2, Y[j] + (0.9 if nn == n else 1.02), s, fs=9, ha="center", c="#444")
def card(x, y, t): text(ax, x, y, t, fs=10, bold=True, ha="center", c="#444")
mx = [x + W / 2 for x in X]
for i, (a, b) in enumerate([("1", "N"), ("1", "N"), ("N", "1")]):
    y = Y[1] + H / 2; line(ax, [(X[i] + W, y), (X[i + 1], y)], lw=1.4)
    card(X[i] + W + .22, y - .25, a); card(X[i + 1] - .22, y - .25, b)
line(ax, [(mx[1], Y[0] + H), (mx[1], Y[1])], lw=1.4); card(mx[1] + .25, Y[0] + H + .25, "N"); card(mx[1] + .25, Y[1] - .25, "1")
line(ax, [(mx[1], Y[1] + H), (mx[1], Y[2])], lw=1.4); card(mx[1] + .25, Y[1] + H + .25, "1"); card(mx[1] + .25, Y[2] - .25, "N")
line(ax, [(mx[3], Y[0] + H), (mx[3], 2.45), (mx[2], 2.45), (mx[2], Y[1])], lw=1.4); card(mx[3] + .25, Y[0] + H + .25, "1"); card(mx[2] + .25, Y[1] - .25, "N")
y = Y[0] + H / 2; line(ax, [(X[2] + W, y), (X[3], y)], ls="--"); card(X[2] + W + .22, y - .25, "1"); card(X[3] - .22, y - .25, "N")
line(ax, [(mx[0], Y[1] + H), (mx[0], Y[2])], ls="--"); card(mx[0] + .25, Y[1] + H + .25, "N"); card(mx[0] + .25, Y[2] - .25, "N")
line(ax, [(mx[3], Y[1] + H), (mx[3], Y[2])], ls="--"); card(mx[3] + .25, Y[1] + H + .25, "1"); card(mx[3] + .25, Y[2] - .25, "1")
y = Y[2] + H / 2; line(ax, [(X[2] + W, y), (X[3], y)], lw=1.4); card(X[2] + W + .22, y - .25, "1"); card(X[3] - .22, y - .25, "1")
line(ax, [(X[3] + W, Y[1] + H * .8), (15.985, Y[1] + H * .8)], ls="--")
line(ax, [(15.97, Y[1] + H * .8), (15.97, 7.98), (mx[0], 7.98), (mx[0], Y[2] + H)], ls="--"); card(mx[0] + .25, 7.8, "N")
for k, (t, g) in enumerate([("Dữ liệu chủ", "m"), ("Giao dịch", "g"), ("Tương tác", "t"), ("Tham chiếu", "r")]):
    box(ax, 0.05 + k * 2.75, 8.5, 0.5, 0.45, fc=COL[g][1], ec=COL[g][0], r=0.04); text(ax, 0.68 + k * 2.75, 8.73, t, fs=9)
line(ax, [(0.05, 9.3), (0.85, 9.3)], lw=1.4); text(ax, 1.0, 9.3, "khoá ngoại thật trong database", fs=9)
line(ax, [(7.0, 9.3), (7.8, 9.3)], ls="--"); text(ax, 7.95, 9.3, "chỉ nối theo giá trị, không có khoá ngoại", fs=9)
save(fig, "2-5_erd_oltp_tong_the.png")

# ---------- 2. fields that go to the warehouse ----------
D, F, O = "d", "f", "o"
T = [[("orders", [("order_id", F), ("customer_id", D), ("order_status", D), ("5 mốc thời gian của đơn", F)]),
      ("customers", [("customer_id", D), ("customer_unique_id", D), ("mã bưu chính, TP, bang", D)]),
      ("geolocation", [("mã bưu chính", D), ("vĩ độ, kinh độ", D), ("thành phố, bang", D), ("id (không dùng)", O)])],
     [("order_items", [("order_id, order_item_id", F), ("product_id, seller_id", D), ("shipping_limit_date", F), ("price, freight_value", F)]),
      ("sellers", [("seller_id", D), ("mã bưu chính, TP, bang", D)]),
      ("products", [("product_id", D), ("danh mục", D), ("cân nặng, 3 kích thước", D), ("số ảnh, độ dài tên, mô tả", D)]),],
     [("order_payments", [("order_id, sequential", F), ("payment_type", D), ("payment_installments", F), ("payment_value", F)]),
      ("order_reviews", [("review_id, order_id", F), ("review_score", F), ("tiêu đề, nội dung", F), ("ngày tạo, ngày trả lời", F)]),
      ("category_translation", [("tên danh mục Bồ, Anh", D)])],
     [("mql", [("mql_id, landing_page_id", F), ("first_contact_date", F), ("origin", D)]),
      ("closed_deals", [("mql_id, seller_id", F), ("won_date", F), ("sdr_id, sr_id", D), ("7 thuộc tính của lead", D), ("2 số tự khai báo", F)])]]
fig, ax = canvas(16, 9.4)
w, rh, hh = 3.88, 0.48, 0.58
for k, col in enumerate(T):
    x, y = 0.05 + k * 4.0, 0.05
    for n, rows in col:
        h = hh + rh * len(rows) + 0.08
        ax.add_patch(Rectangle((x, y), w, h, fc="white", ec=INK, lw=1.0, zorder=1)); ax.add_patch(Rectangle((x, y), w, hh, fc=INK, ec=INK, zorder=2))
        text(ax, x + w / 2, y + hh / 2, n, fs=10, bold=True, c="white", ha="center")
        for i, (t, g) in enumerate(rows):
            yy = y + hh + 0.05 + rh * (i + .5)
            if g != O:
                ax.add_patch(Rectangle((x + .05, yy - rh / 2 + .02), w - .1, rh - .04, fc=LBLUE if g == D else LORANGE, ec="none", zorder=1.5))
            tt = ax.text(x + .15, yy, t, fontsize=9, va="center", zorder=6, color={"d": "#1C4FA8", "f": "#A8430B", "o": "#777"}[g], fontweight="normal")
            if g != O:
                fig.canvas.draw(); bb = tt.get_window_extent().transformed(ax.transData.inverted())
                line(ax, [(bb.x0, yy + .19), (bb.x0 + (bb.x1 - bb.x0) * .965, yy + .19)], c=tt.get_color(), lw=0.8, z=6)
        y += h + 0.28
    print(k, y)
box(ax, 0.05, 8.75, 0.6, 0.45, fc=LBLUE, ec=BLUE, r=0.04); text(ax, 0.8, 8.98, "thành thuộc tính của dimension", fs=9)
box(ax, 6.2, 8.75, 0.6, 0.45, fc=LORANGE, ec=ORANGE, r=0.04); text(ax, 6.95, 8.98, "thành khoá hoặc số đo của fact", fs=9)
text(ax, 12.2, 8.98, "Gạch chân: đi sang kho", fs=9)
save(fig, "2-5_erd_oltp_truong_sang_kho.png")

# ---------- 3. source x target ----------
dims = ["customer", "seller", "product", "geography", "order_status", "payment_type", "lead_origin", "lead_profile", "sales_rep"]
facts = ["order_item", "order_fulfillment", "payment", "review", "lead_funnel"]
M = {"orders": "customer order_status | order_item order_fulfillment payment review", "order_items": "| order_item order_fulfillment lead_funnel",
     "order_payments": "payment_type | order_fulfillment payment", "customers": "customer geography | order_item order_fulfillment payment review", "sellers": "seller geography |", "products": "product |",
     "geolocation": "geography |", "category_translation": "product |", "order_reviews": "| review", "mql": "seller lead_origin | lead_funnel",
     "closed_deals": "seller lead_profile sales_rep | lead_funnel"}
fig, ax = canvas(16, 9.7)
x0, cw, y0, rh = 3.9, 0.86, 3.6, 0.5
box(ax, x0, 0.05, cw * 9 - .05, 0.6, "Dimension (9 trong 10 bảng)", fc=BLUE, ec=BLUE, tc="white", bold=True, fs=10)
box(ax, x0 + cw * 9, 0.05, cw * 5, 0.6, "Fact (5 trong 6 bảng)", fc=ORANGE, ec=ORANGE, tc="white", bold=True, fs=10)
for i, t in enumerate(dims + facts):
    c = BLUE if i < 9 else ORANGE
    ax.add_patch(Rectangle((x0 + i * cw + .03, .72), cw - .06, y0 - .75, fc=LBLUE if i < 9 else LORANGE, ec="none"))
    ax.text(x0 + (i + .5) * cw, y0 - .15, t, rotation=90, ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=c)
for j, (s, v) in enumerate(M.items()):
    y = y0 + j * rh
    if j % 2 == 0: ax.add_patch(Rectangle((0.05, y), 15.9, rh, fc=LGREY, ec="none", zorder=0))
    text(ax, 0.2, y + rh / 2, s, fs=9.5, bold=True)
    a, b = v.split("|")
    for t in a.split(): ax.plot(x0 + (dims.index(t) + .5) * cw, y + rh / 2, "o", ms=8, color=BLUE)
    for t in b.split(): ax.plot(x0 + (9 + facts.index(t) + .5) * cw, y + rh / 2, "o", ms=8, color=ORANGE)
text(ax, 0.2, 9.4, "dim_date sinh từ lịch; fact_seller_monthly tổng hợp từ ba fact khác nên không có cột riêng.", fs=9, it=True)
save(fig, "2-5_nguon_sang_kho.png")
