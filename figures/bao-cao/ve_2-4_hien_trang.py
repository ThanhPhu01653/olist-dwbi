"""Current data flow between the source systems (redrawn from slide 45 so the text prints at 9 pt)."""
from khung_ve import *

fig, ax = canvas(16, 11.6)
ax.add_patch(Rectangle((.05, .05), 15.9, 8.0, fc="#F4F6F9", ec=GREY, lw=.8, ls="--", zorder=0))
ax.add_patch(Rectangle((.05, 8.75), 15.9, 2.75, fc="#FDF9EC", ec=GREY, lw=.8, ls="--", zorder=0))
text(ax, .25, .4, "Hệ thống bán hàng", fs=10, bold=True)
text(ax, .25, 9.1, "Hệ thống marketing", fs=10, bold=True)


def node(x, y, w, name, sub="", kind="sys"):
    fc, ec = {"sys": (LGREEN, GREEN), "ext": ("white", INK), "web": (LBLUE, BLUE)}[kind]
    box(ax, x, y, w, 1.35, fc=fc, ec=ec)
    text(ax, x + w / 2, y + (.42 if sub else .68), name, bold=True, ha="center")
    if sub:
        text(ax, x + w / 2, y + .93, sub, ha="center")


def lab(x, y, s, ha="left", bg="#F4F6F9"):
    text(ax, x, y, s, ha=ha, bbox=dict(fc=bg, ec="none", pad=.8))


node(.3, 1.0, 2.6, "Khách hàng", kind="ext")
node(4.6, 1.0, 2.8, "Sàn bán hàng", "marketplace", "web")
node(9.0, 1.0, 3.3, "Đơn hàng Olist", "orders, order_items")
node(13.5, 1.0, 2.3, "Người bán", kind="ext")
node(.3, 5.6, 2.8, "Đánh giá", "order_reviews")
node(3.5, 5.6, 2.8, "Sản phẩm", "products")
node(6.6, 5.6, 2.9, "Thanh toán", "order_payments")
node(9.95, 5.6, 2.8, "Địa chỉ", "geolocation")
node(13.4, 5.6, 2.4, "Vận chuyển", kind="ext")

arrow(ax, 2.9, 1.68, 4.6, 1.68); lab(3.7, 1.35, "đặt đơn", "center")
arrow(ax, 7.4, 1.68, 9.0, 1.68); lab(8.2, 1.35, "đơn hàng", "center")
arrow(ax, 12.3, 1.68, 13.5, 1.68); lab(12.9, 1.2, "cần\ngiao", "center")
arrow(ax, 1.6, 2.35, 1.6, 5.6); lab(1.7, 4.0, "điểm,\nnhận xét")
arrow(ax, 5.0, 5.6, 5.0, 2.35); lab(5.1, 4.8, "tên, giá")
arrow(ax, 7.0, 2.35, 7.0, 5.6); lab(7.1, 3.3, "cách trả,\nsố tiền")
arrow(ax, 9.25, 5.6, 9.25, 2.35); lab(9.15, 4.8, "xác nhận", "right")
line(ax, [(1.7, 6.95), (1.7, 7.55), (9.72, 7.55), (9.72, 2.6)]); arrow(ax, 9.72, 2.8, 9.72, 2.35)
lab(5.6, 7.55, "đánh giá gắn với mã đơn", "center")
arrow(ax, 10.6, 5.6, 10.6, 2.35); lab(10.72, 4.95, "vị trí")
line(ax, [(13.8, 5.6), (13.8, 3.3), (12.05, 3.3), (12.05, 2.6)]); arrow(ax, 12.05, 2.8, 12.05, 2.35)
lab(12.95, 2.95, "trạng thái", "center")
arrow(ax, 15.1, 2.35, 15.1, 5.6); lab(15.0, 4.5, "gói\nhàng", "right")

X = [.3, 3.6, 6.9, 10.2, 13.5]
node(X[0], 9.75, 2.2, "Trang đích", "kênh", "web")
node(X[1], 9.75, 2.2, "Lead", "mql")
node(X[2], 9.75, 2.2, "Đội SDR", "sàng lọc", "ext")
node(X[3], 9.75, 2.2, "Đội SR", "tư vấn", "ext")
node(X[4], 9.75, 2.2, "Hợp đồng", "closed_deals")
for x, s in zip(X, ("lead", "cần lọc", "đạt", "chốt")):
    arrow(ax, x + 2.2, 10.42, x + 3.3, 10.42)
    lab(x + 2.75, 10.1, s, "center", "#FDF9EC")
line(ax, [(14.6, 9.75), (14.6, 8.4), (13.08, 8.4), (13.08, 4.1), (11.4, 4.1), (11.4, 2.6)], c=ORANGE, lw=1.4, ls="--")
arrow(ax, 11.4, 2.8, 11.4, 2.35, c=ORANGE)
text(ax, 12.9, 8.4, "chỉ nối qua mã người bán (seller_id)", ha="right", c=ORANGE, bold=True)
save(fig, "2-4_luong_du_lieu_hien_trang.png")
