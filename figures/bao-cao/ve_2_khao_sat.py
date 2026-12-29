"""Survey figures: overview process, two BPMN diagrams, canvas, business tree, requirement trees,
dashboard analysis trees, data flows, data taxonomy. Content from the survey document of the team."""
from khung_ve import *
import textwrap
from matplotlib.patches import Circle, Polygon

YEL = "#F2B705"
C = dict(don=(BLUE, LBLUE), khach=(GREEN, LGREEN), seller=("#1F7A78", "#DDF1F0"), hut=(ORANGE, LORANGE), dl=(PURPLE, LPURPLE))


def wrap(s, w_cm, fs=9):
    n = int((w_cm - .35) / (.0178 * fs))
    return "\n".join(textwrap.fill(p, n) for p in s.split("\n"))


def curve(ax, x1, y1, x2, y2, c, lw=1.2):
    m = (x1 + x2) / 2
    ax.plot([x1, m, m, x2], [y1, y1, y2, y2], color=c, lw=lw, zorder=1, solid_joinstyle="round")


def tree(name, root, col, branches, w=16.0, wr=2.7, wb=3.5, gap=.55, fs=9, pad=.22, vgap=.18):
    """branches: (label, [leaf text...], dashed)"""
    ec, fc = col
    wl = w - wr - wb - 2 * gap - .1
    lay, y = [], .1
    for lab, leaves, dash in branches:
        hs = []
        for s in leaves:
            t = wrap(s, wl, fs); hs.append((t, (t.count("\n") + 1) * .4 + pad))
        lt = wrap(lab, wb, fs + .5)
        H = max(sum(h for _, h in hs) + .08 * (len(hs) - 1), (lt.count("\n") + 1) * .42 + pad)
        lay.append((lt, hs, dash, y, H)); y += H + vgap
    h = y - vgap + .1
    fig, ax = canvas(w, h)
    rt = wrap(root, wr, fs + 1); rh = (rt.count("\n") + 1) * .46 + .4
    box(ax, .05, h / 2 - rh / 2, wr, rh, rt, fc=ec, ec=ec, tc="white", bold=True, fs=fs + 1)
    xb, xl = .05 + wr + gap, .05 + wr + 2 * gap + wb
    for lt, hs, dash, y0, H in lay:
        c = GREY if dash else ec
        curve(ax, .05 + wr, h / 2, xb, y0 + H / 2, c)
        bh = (lt.count("\n") + 1) * .42 + pad
        box(ax, xb, y0 + H / 2 - bh / 2, wb, bh, lt, ec=c, tc=c if not dash else INK, bold=True, fs=fs + .5, ls="--" if dash else "-", lw=1.2)
        yy = y0 + (H - sum(q for _, q in hs) - .08 * (len(hs) - 1)) / 2
        for t, q in hs:
            curve(ax, xb + wb, y0 + H / 2, xl, yy + q / 2, c, .9)
            box(ax, xl, yy, wl, q, "", fc="#F6F6F8" if dash else fc, ec=c, lw=.7, ls="--" if dash else "-", r=.08)
            ax.text(xl + .15, yy + q / 2, t, fontsize=fs, va="center", color=INK, zorder=5, linespacing=1.12)
            yy += q + .08
    save(fig, name)


# ---------- BPMN ----------
def lanes(ax, W, items):
    y = .1
    out = {}
    for lab, h, fc in items:
        ax.add_patch(Rectangle((.05, y), W - .1, h, fc=fc, ec=GREY, lw=.8, zorder=0))
        ax.add_patch(Rectangle((.05, y), .75, h, fc=LGREY, ec=GREY, lw=.8, zorder=0))
        ax.text(.43, y + h / 2, lab, rotation=90, ha="center", va="center", fontsize=9, fontweight="bold", linespacing=1.05)
        out[lab] = (y, h); y += h
    return out


def task(ax, x, y, s, n=None, code=None, w=2.3, h=1.12, c=BLUE, fc=LBLUE):
    box(ax, x - w / 2, y - h / 2, w, h, s, fc=fc, ec=c, fs=9, spacing=1.05)
    if n: ax.text(x - w / 2 + .02, y - h / 2 - .14, str(n), fontsize=8.5, color=c, fontweight="bold", ha="left", zorder=7)
    if code:
        ax.add_patch(Circle((x + w / 2 - .06, y - h / 2 + .02), .29, fc=YEL, ec=INK, lw=.7, zorder=8))
        ax.text(x + w / 2 - .06, y - h / 2 + .03, code, fontsize=8.5, fontweight="bold", ha="center", va="center", zorder=9)


def gate(ax, x, y, q, dy=-.62, dx=0, ha="center"):
    r = .36
    ax.add_patch(Polygon([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], fc="white", ec=INK, lw=1.1, zorder=3))
    ax.text(x, y + .01, "×", ha="center", va="center", fontsize=13, fontweight="bold", zorder=4)
    ax.text(x + dx, y + dy, q, ha=ha, va="center", fontsize=9, zorder=6, linespacing=1.0)


def event(ax, x, y, s="", end=True, side="r"):
    ax.add_patch(Circle((x, y), .24, fc="white", ec=INK, lw=2.4 if end else 1.1, zorder=3))
    if s:
        if side == "r": ax.text(x + .35, y, s, fontsize=9, va="center", linespacing=1.0, zorder=6)
        else: ax.text(x, y + .42, s, fontsize=9, va="center", ha="center", linespacing=1.0, zorder=6)


def path(ax, pts, s=None, at=None, c=INK):
    line(ax, pts[:-1], c=c, lw=1.1)
    arrow(ax, *pts[-2], *pts[-1], c=c, lw=1.1)
    if s: ax.text(*at, s, fontsize=9, ha="center", va="center", zorder=6, bbox=dict(fc="white", ec="none", pad=.6))


def birow(ax, y, h, items):
    for x, w, a, b in items:
        box(ax, x, y + .12, w, h - .24, "", fc="#FFF8DF", ec=YEL, r=.08)
        ax.text(x + .14, y + h / 2, a + "\n" + b, fontsize=9, va="center", linespacing=1.15, zorder=5)


W = 23.6
T = [("Khách\nhàng", 1.9, "white"), ("Sàn Olist", 3.1, "#FBFBFD"), ("Cổng\nTT", 1.8, "white"), ("Seller", 1.9, "#FBFBFD"), ("Vận\nchuyển", 1.8, "white"), ("Dashboard", 1.75, "white")]
fig, ax = canvas(W, sum(t[1] for t in T) + .2)
L = lanes(ax, W, T)
m = lambda k: L[k][0] + L[k][1] / 2
kh, sn, ct, se, vc = m("Khách\nhàng") + .1, m("Sàn Olist") + .25, m("Cổng\nTT") + .14, m("Seller") + .05, m("Vận\nchuyển") + .14
event(ax, 1.3, kh, end=False)
task(ax, 3.2, kh, "Tìm, chọn\nsản phẩm", 1); path(ax, [(1.54, kh), (2.05, kh)])
task(ax, 6.0, kh, "Đặt hàng", 2, "A1"); path(ax, [(4.35, kh), (4.85, kh)])
task(ax, 6.0, ct, "Xử lý\nthanh toán", 3, "A1"); path(ax, [(6.0, kh + .56), (6.0, ct - .56)])
gate(ax, 8.4, sn, "4. Được\nduyệt?", dy=0, dx=-.5, ha="right"); path(ax, [(7.15, ct), (8.4, ct), (8.4, sn + .36)])
task(ax, 10.7, sn, "Duyệt đơn,\nbáo seller", 5, "A2"); path(ax, [(8.76, sn), (9.55, sn)], "Có", (9.12, sn - .2))
gate(ax, 13.1, sn, "6. Huỷ đơn?", dy=-.6, dx=-.05); path(ax, [(11.85, sn), (12.74, sn)])
task(ax, 15.3, sn, "Huỷ đơn", None, "A6"); path(ax, [(13.46, sn), (14.15, sn)], "Có", (13.78, sn - .2))
yt = L["Sàn Olist"][0] + .3
path(ax, [(8.4, sn - .36), (8.4, yt), (15.3, yt), (15.3, sn - .56)], "Không", (8.95, yt + .28))
event(ax, 17.05, sn, "", True); ax.text(17.4, sn + .02, "Đơn huỷ", fontsize=9, va="center"); path(ax, [(16.45, sn), (16.81, sn)])
gate(ax, 13.1, se, "7. Còn\nhàng?", dx=.42, dy=-.62, ha="left"); path(ax, [(13.1, sn + .36), (13.1, se - .36)], "Không", (13.1, ct))
task(ax, 15.9, se + .1, "Đóng gói,\nbàn giao", 8, "A3"); path(ax, [(13.46, se), (14.75, se)], "Có", (14.1, se + .22))
task(ax, 10.7, se, "Báo hết\nhàng", None, "A6"); path(ax, [(12.74, se), (11.85, se)], "Không", (12.42, se + .52))
event(ax, 8.9, se, ""); ax.text(8.55, se, "Không\nkhả dụng", fontsize=9, ha="right", va="center"); path(ax, [(9.55, se), (9.14, se)])
task(ax, 15.9, vc, "Vận chuyển", 9); path(ax, [(15.9, se + .66), (15.9, vc - .56)])
task(ax, 18.9, vc, "Giao tới\nkhách", 10, "A4"); path(ax, [(17.05, vc), (17.75, vc)])
task(ax, 18.9, kh, "Nhận hàng", 11); path(ax, [(18.9, vc - .56), (18.9, kh + .56)])
task(ax, 21.7, sn, "Gửi khảo sát\nhài lòng", 12, "A5", w=2.4); path(ax, [(20.05, kh), (20.25, kh), (20.25, sn), (20.5, sn)])
task(ax, 21.7, kh, "Chấm điểm,\nbình luận", 13, "A5", w=2.2); path(ax, [(21.7, sn - .56), (21.7, kh + .56)])
event(ax, 23.2, kh + .1); path(ax, [(22.8, kh + .1), (22.96, kh + .1)])
R_ = "#B3261E"
ax.text(10.7, sn + .83, "10,3 giờ", color=R_, fontsize=9, ha="center", fontweight="bold")
ax.text(17.15, se + .1, "2,9 ngày", color=R_, fontsize=9, va="center", fontweight="bold")
ax.text(20.15, vc, "9,3 ngày", color=R_, fontsize=9, va="center", fontweight="bold")
ax.text(16.9, kh, "Tổng 12,6 ngày\nhứa 24,4 ngày", color=R_, fontsize=9, va="center", ha="right", fontweight="bold")
y, h = L["Dashboard"]
birow(ax, y, h, [(1.0, 3.6, "A1 Đặt hàng,\nthanh toán", "DB1, kho"), (4.75, 3.6, "A2 Duyệt đơn", "kho"), (8.5, 3.6, "A6 Huỷ, không\nkhả dụng", "DB1, kho"), (12.25, 3.6, "A3 Seller chuẩn bị,\nbàn giao", "kho, DB4"), (16.0, 3.6, "A4 Vận chuyển,\ngiao hàng", "DB2, DB3"), (19.75, 3.7, "A5 Khách đánh giá", "DB1, DB2")])
save(fig, "2-1_bpmn_don_hang.png")

T = [("Marketing", 1.9, "white"), ("Seller\ntiềm năng", 2.0, "#FBFBFD"), ("SDR", 1.9, "white"), ("SR", 2.0, "#FBFBFD"), ("Sàn Olist", 2.2, "white"), ("Dashboard", 1.9, "white")]
fig, ax = canvas(W, sum(t[1] for t in T) + .2)
L = lanes(ax, W, T); k = [L[t[0]][0] + L[t[0]][1] / 2 + .08 for t in T]
o = dict(c=ORANGE, fc=LORANGE)
event(ax, 1.3, k[0], end=False)
task(ax, 3.4, k[0], "Chạy kênh\nthu hút", 1, **o); path(ax, [(1.54, k[0]), (2.25, k[0])])
task(ax, 6.3, k[1], "Điền form trên\nlanding page", 2, w=2.6, **o); path(ax, [(3.4, k[0] + .56), (3.4, k[1]), (5.0, k[1])])
task(ax, 9.2, k[0], "Ghi nhận\nlead (MQL)", 3, "A7", **o); path(ax, [(6.3, k[1] - .56), (6.3, k[0]), (8.05, k[0])])
task(ax, 9.2, k[2], "Liên hệ,\nsàng lọc", 4, "A8", **o); path(ax, [(9.2, k[0] + .56), (9.2, k[2] - .56)])
gate(ax, 11.8, k[2], "Phù hợp?"); path(ax, [(10.35, k[2]), (11.44, k[2])])
event(ax, 13.6, k[2], "Loại"); path(ax, [(12.16, k[2]), (13.36, k[2])], "Không", (12.72, k[2] - .25))
task(ax, 11.8, k[3], "Tư vấn,\nđàm phán", 5, "A8", **o); path(ax, [(11.8, k[2] + .36), (11.8, k[3] - .56)], "Có", (11.8, k[2] + .75))
gate(ax, 14.8, k[3], "Chốt?", dy=.6); path(ax, [(12.95, k[3]), (14.44, k[3])])
event(ax, 16.6, k[3], "Không chốt"); path(ax, [(15.16, k[3]), (16.36, k[3])], "Không", (15.75, k[3] - .25))
task(ax, 14.8, k[1], "Ký hợp đồng,\nkhai báo hồ sơ", 6, "A9", w=2.6, **o); path(ax, [(14.8, k[3] - .36), (14.8, k[1] + .56)], "Có", (14.8, k[3] - .75))
task(ax, 18.9, k[4], "Kích hoạt\ngian hàng", 7, w=2.0, **o); path(ax, [(16.1, k[1]), (18.9, k[1]), (18.9, k[4] - .56)])
gate(ax, 20.6, k[4], "Có đơn?"); path(ax, [(19.9, k[4]), (20.24, k[4])])
event(ax, 20.6, k[4] + .82, "Chưa có đơn"); path(ax, [(20.6, k[4] + .36), (20.6, k[4] + .58)])
task(ax, 22.2, k[4] - .05, "Đơn bán\nđầu tiên", 8, "A10", w=1.75, **o); path(ax, [(20.96, k[4]), (21.32, k[4])], None)
event(ax, 22.2, k[3] + .1); path(ax, [(22.2, k[4] - .61), (22.2, k[3] + .34)]); ax.text(22.2, k[3] - .3, "Đang bán", fontsize=9, ha="center")
ax.text(16.55, k[1] - .38, "MQL → chốt: 48,5 ngày", color=R_, fontsize=9, va="center", fontweight="bold")
ax.text(17.75, k[4], "chốt → đơn đầu:\n51,9 ngày", color=R_, fontsize=9, va="center", ha="right", fontweight="bold")
y, h = L["Dashboard"]
birow(ax, y, h, [(1.0, 5.4, "A7 Ghi nhận lead", "DB4"), (6.6, 5.4, "A8 SDR sàng lọc, SR tư vấn", "DB4"), (12.2, 5.4, "A9 Ký hợp đồng", "DB4"), (17.8, 5.6, "A10 Đơn bán đầu tiên", "DB4")])
save(fig, "2-1_bpmn_thu_hut_seller.png")

# ---------- overview ----------
fig, ax = canvas(16, 4.5)
def chain(y, items, c, fc, title):
    text(ax, .05, y - .75, title, fs=10, c=c, bold=True)
    n = len(items); w = (15.9 - .4 * (n - 1)) / n
    for i, s in enumerate(items):
        x = .05 + i * (w + .4); box(ax, x, y - .5, w, 1.0, s, fc=fc, ec=c)
        if i: arrow(ax, x - .4, y, x, y, c=c)
    return w
chain(1.15, ["Chạy kênh,\nnhận lead", "SDR\nsàng lọc", "SR tư vấn,\nchốt deal", "Kích hoạt\ngian hàng", "Đơn bán\nđầu tiên"], ORANGE, LORANGE, "Quy trình thu hút seller")
w = chain(3.75, ["Đặt hàng,\nthanh toán", "Duyệt đơn", "Seller\nbàn giao", "Giao tới\nkhách", "Khách\nđánh giá"], BLUE, LBLUE, "Quy trình xử lý đơn hàng")
xs = .05 + 2 * (w + .4) + w / 2; x5 = .05 + 4 * (w + .4) + w / 2
line(ax, [(x5, 1.65), (x5, 2.3), (xs, 2.3)], c=PURPLE, lw=1.3); arrow(ax, xs, 2.3, xs, 3.25, c=PURPLE)
text(ax, xs + .3, 2.62, "seller đang bán: nối bằng mã seller_id", c=PURPLE, bold=True)
save(fig, "2-1_quy_trinh_tong_quat.png")

# ---------- canvas ----------
fig, ax = canvas(23.6, 12.1)
def blk(x, y, w, h, n, t, pts, c, fc):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=c, lw=1.1)); ax.add_patch(Rectangle((x, y), w, .7, fc=c, ec=c))
    text(ax, x + .15, y + .36, f"{n}. {t}", fs=10, c="white", bold=True)
    n_ = int((w - .5) / .165); s = "\n".join("• " + textwrap.fill(p, n_, subsequent_indent="  ") for p in pts)
    ax.text(x + .15, y + .9, s, fontsize=9.2, va="top", linespacing=1.28, color=INK)
w = 4.62; g = .1; X = [.05 + i * (w + g) for i in range(5)]
N, NB, TL, TB = "#2F4B7C", "#EEF2FB", "#1F7A78", "#E6F3F2"
blk(X[0], .1, w, 8.6, 8, "Đối tác chính", ["Sàn thương mại điện tử lớn: Mercado Livre, Americanas, Amazon", "Đơn vị vận chuyển, bưu điện (DB2, DB3)", "Cổng thẻ tín dụng, ngân hàng thu hộ boleto (DB2)", "Seller ở vai trò đối tác: cung cấp hàng, đóng gói, bàn giao đơn (DB2, DB4)"], N, NB)
blk(X[1], .1, w, 4.5, 7, "Hoạt động chính", ["Kết nối seller với nhiều sàn", "Duyệt thanh toán, xuất hoá đơn (DB2)", "Điều phối giao vận, theo dõi đúng hạn (DB2)", "Thu hút seller: SDR, SR (DB4)"], N, NB)
blk(X[1], 4.7, w, 4.0, 6, "Nguồn lực chính", ["Nền tảng quản lý đơn, kết nối đa sàn", "Mạng lưới seller, danh mục đa ngành (DB4)", "Dữ liệu đơn, đánh giá, địa chỉ giao (DB3)"], N, NB)
blk(X[2], .1, w, 8.6, 2, "Giá trị đề xuất", ["Cho seller: một hợp đồng, bán cùng lúc trên nhiều sàn", "Olist lo hoá đơn, thanh toán, vận chuyển", "Cước vận chuyển ưu đãi (DB3)", "Cho người mua: nhiều lựa chọn, trả góp linh hoạt (DB2)", "Giao đúng ngày hẹn, theo dõi được đơn (DB2)"], BROWN, LBROWN)
blk(X[3], .1, w, 4.5, 4, "Quan hệ khách hàng", ["Seller: tự phục vụ, có SDR và SR hỗ trợ (DB4)", "Người mua: email báo trạng thái đơn", "Khảo sát hài lòng 1–5 sao sau khi giao (DB2)"], TL, TB)
blk(X[3], 4.7, w, 4.0, 3, "Kênh", ["Gian hàng Olist trên các sàn", "Thu hút seller: landing page, tìm kiếm, mạng xã hội, email (DB4)", "Giao tận nhà"], TL, TB)
blk(X[4], .1, w, 8.6, 1, "Phân khúc khách hàng", ["Seller ở vai trò khách hàng: doanh nghiệp vừa và nhỏ, hộ kinh doanh muốn bán online (DB4)", "Người mua online toàn Brazil, tập trung vùng Sudeste (DB1, DB3)", "Quen trả góp bằng thẻ hoặc trả qua boleto; ít khách mua lại (DB2)"], TL, TB)
blk(X[0], 8.8, 11.74, 3.2, 9, "Cơ cấu chi phí", ["Cước vận chuyển trả cho đơn vị giao hàng (DB1, DB3)", "Phí trả cho các sàn trên mỗi đơn bán", "Phí cổng thanh toán, phí thu hộ boleto", "Công nghệ, nhân sự bán hàng và hỗ trợ seller"], RED, LRED)
blk(11.89, 8.8, 11.66, 3.2, 5, "Dòng doanh thu", ["Phí gói dịch vụ của seller", "Phí trên mỗi đơn bán thành công, tăng theo giá trị hàng bán – GMV (DB1)", "Chênh lệch giữa phí vận chuyển thu của khách và cước hợp đồng (DB3)", "Dịch vụ cộng thêm cho seller"], GREEN, LGREEN)
save(fig, "2-1_business_model_canvas.png")

# ---------- trees ----------
F = False
fig, ax = canvas(16, 9.4)
box(ax, 5.5, .05, 5, .8, "Olist – sàn trung gian", fc=INK, tc="white", bold=True, fs=10)
G = [("1. Thu hút seller", "hut", ["A7 Marketing, nhận lead", "A8 SDR sàng lọc, SR tư vấn", "A9 Ký hợp đồng", "A10 Kích hoạt, đơn đầu tiên"]),
     ("2. Quản lý\nđơn hàng", "don", ["A1 Nhận đơn, thanh toán", "A2 Duyệt đơn", "A3 Seller chuẩn bị, bàn giao", "A4 Vận chuyển, giao hàng", "A6 Huỷ, không khả dụng"]),
     ("3. Chăm sóc\nkhách", "khach", ["A5 Thu thập đánh giá", "Theo dõi khách mua lại"]),
     ("4. Quản lý\nseller", "seller", ["Theo dõi doanh số", "Theo dõi giao trễ, đánh giá"]),
     ("5. Quản trị\ndữ liệu", "dl", ["Kho dữ liệu, kiểm thử", "Báo cáo, dashboard"])]
D = [["DB4"] * 4, ["DB1, kho", "kho", "kho, DB4", "DB2, DB3", "DB1, kho"], ["DB1, DB2", "DB2"], ["DB4", "DB4"], ["giám sát ETL", "DB1–DB5"]]
w = 3.06; line(ax, [(8, .85), (8, 1.2)]); line(ax, [(.05 + w / 2, 1.2), (.05 + 4 * 3.21 + w / 2, 1.2)])
for i, (t, c, ls) in enumerate(G):
    x = .05 + i * 3.21; e, f = C[c]; line(ax, [(x + w / 2, 1.2), (x + w / 2, 1.5)])
    box(ax, x, 1.5, w, 1.05, t if "\n" in t else t.replace("hút ", "hút\n"), fc=e, ec=e, tc="white", bold=True, fs=9.5)
    for j, s in enumerate(ls):
        box(ax, x, 2.72 + j * 1.32, w, 1.2, wrap(s, w) + "\n", fc=f, ec=e, spacing=1.08)
        ax.text(x + w / 2, 2.72 + j * 1.32 + 1.0, D[i][j], fontsize=8.5, color=e, fontweight="bold", ha="center", va="center", zorder=6)
save(fig, "2-1_cay_nghiep_vu.png")

TOP = [("1. Bán hàng", "don", "GMV, Orders, Items, AOV; tăng trưởng MoM, YoY; GMV dự báo; tỷ trọng và Pareto; Freight ratio", "thời gian (năm → quý → tháng); sản phẩm (nhóm ngành → danh mục); kích cỡ hàng; địa lý khách"),
       ("2. Xử lý đơn", "don", "Avg approval hours, handling days, transit days, lead days; On-time, Late, Early rate; Promised vs actual; Cancel rate; khoảng cách trung bình", "thời gian; địa lý (vùng → bang → thành phố); trạng thái đơn; mức trễ; nhóm khoảng cách"),
       ("3. Thanh toán", "don", "Payment value, Payment share, Avg installments", "hình thức thanh toán; thời gian; vùng"),
       ("4. Trải nghiệm khách", "khach", "Avg review, % negative, điểm khi trễ và khi đúng hạn; Repeat customer rate; RFM, cohort", "thời gian; mức trễ; yếu tố của đơn; phân khúc khách; vùng"),
       ("5. Seller", "seller", "GMV, Orders theo seller; Seller late rate; điểm đánh giá; GMV theo tháng", "seller (từ funnel); kênh; phân khúc; bang; tháng"),
       ("6. Thu hút seller", "hut", "MQLs, Won deals, MQL to won rate, Won to first sale rate, Avg days to close, GMV 90 ngày đầu", "kênh (nhóm kênh → origin); tháng liên hệ đầu; phân khúc; SDR, SR phụ trách (chỉ deal đã chốt)")]
rows = []; y = .75
for t, c, a, b in TOP:
    A, B = wrap(a, 6.6), wrap(b, 5.0); h = max(A.count("\n"), B.count("\n")) * .4 + .4 + .3
    rows.append((t, c, A, B, y, h)); y += h + .2
fig, ax = canvas(16, y)
text(ax, 6.9, .32, "Chỉ số", fs=10, bold=True, ha="center"); text(ax, 13.45, .32, "Khía cạnh", fs=10, bold=True, ha="center")
ax.text(.4, (y + .6) / 2, "Yêu cầu phân tích", rotation=90, fontsize=10, fontweight="bold", color="white", ha="center", va="center", zorder=6)
box(ax, .05, .75, .75, y - .95, "", fc=INK)
for t, c, A, B, y0, h in rows:
    e, f = C[c]; m_ = y0 + h / 2
    line(ax, [(.8, m_), (1.05, m_)], c=e); box(ax, 1.05, y0, 2.2, h, wrap(t, 2.2, 10), fc=e, ec=e, tc="white", bold=True, fs=9.5)
    line(ax, [(3.25, m_), (3.5, m_)], c=e); box(ax, 3.5, y0, 6.85, h, "", fc=f, ec=e); ax.text(3.65, m_, A, fontsize=9, va="center", zorder=5, linespacing=1.12)
    line(ax, [(10.35, m_), (10.6, m_)], c=e); box(ax, 10.6, y0, 5.35, h, "", ec=e); ax.text(10.75, m_, B, fontsize=9, va="center", zorder=5, linespacing=1.12)
save(fig, "2-2_cay_yeu_cau.png")

k = "Chỉ số: "; d = "Khía cạnh: "; no = "Chỉ có trong kho: "
tree("2-3_cay_DB1.png", "DB1 Tổng quan và doanh thu", (BLUE, LBLUE), [
    ("Quy mô và tăng trưởng", [k + "GMV, Orders, AOV; so với tháng trước", d + "tháng; vùng"], F),
    ("Dự báo", [k + "GMV dự báo 3 tháng (khoảng tin cậy 95%)", d + "tháng"], F),
    ("Ngành hàng", [k + "GMV, AOV, đóng góp tăng trưởng 1–8/2018 so với cùng kỳ 2017, Pareto", d + "nhóm ngành → danh mục; năm"], F),
    ("Thị trường", [k + "GMV, tỷ trọng GMV", d + "vùng → bang"], F),
    ("Kích cỡ hàng, phí vận chuyển", [k + "tỷ trọng GMV theo kích cỡ, Freight ratio, AOV", d + "kích cỡ hàng; quý; nhóm ngành"], F),
    ("Sức khoẻ vận hành", [k + "On-time rate (mục tiêu 95%), Cancel rate, Avg review", d + "thời gian; vùng"], F),
    ("Động lực tăng trưởng", [k + "Orders, AOV", d + "tháng"], F)])
tree("2-3_cay_DB2.png", "DB2 Giao hàng và trải nghiệm khách", (ORANGE, LORANGE), [
    ("Đúng hạn và lời hứa", [k + "On-time rate, Avg lead days, Avg promised days", d + "tháng"], F),
    ("Giao trễ theo địa lý", [k + "Late rate", d + "vùng"], F),
    ("Đánh giá", [k + "Avg review, % negative, cơ cấu 1–5 sao", d + "mức trễ giao hàng"], F),
    ("Yếu tố đi kèm đánh giá tiêu cực", [k + "Key Influencers trên % negative", d + "giao trễ, số ngày giao, phí vận chuyển, giá trị đơn, bang"], F),
    ("Khách quay lại", [k + "Repeat customer rate (thẻ KPI)", d + "thời gian, trạng thái đơn, nhóm ngành, vùng → bang"], F),
    ("Thời gian từng chặng", [no + "Avg approval hours, handling days, transit days theo tháng"], True),
    ("Huỷ đơn", [no + "Cancel rate, số đơn qua từng giai đoạn (thẻ Cancel rate ở DB1)"], True),
    ("Thanh toán", [no + "Payment share, Avg installments theo hình thức, vùng"], True),
    ("Phân khúc khách", [no + "RFM, cohort theo tháng mua đầu"], True)])
tree("2-3_cay_DB3.png", "DB3 Địa lý và phí vận chuyển", (GREEN, LGREEN), [
    ("Phân bố doanh số", [k + "GMV, Orders, GMV theo bang seller", d + "vùng → bang → thành phố"], F),
    ("Phí vận chuyển", [k + "Freight, Freight ratio", d + "vùng, bang; nhóm ngành; cỡ hàng"], F),
    ("Thời gian giao", [k + "Avg lead days, Late rate", d + "vùng → bang → thành phố"], F),
    ("Chi tiết bang (drill-through)", [k + "GMV, Orders, Freight ratio, Avg lead days, Late rate", d + "bang → thành phố; tháng"], F),
    ("Khoảng cách", [no + "phí, thời gian giao, tỷ lệ trễ theo nhóm khoảng cách (mục Khám phá dữ liệu)"], True)])
tree("2-3_cay_DB4.png", "DB4 Thu hút và hiệu quả seller", (PURPLE, LPURPLE), [
    ("Funnel theo kênh", [k + "MQLs, Won deals, MQL to won rate, Sellers with first sale", d + "nhóm kênh → origin; tháng liên hệ đầu"], F),
    ("Tốc độ chuyển đổi", [k + "Avg days to close, Avg days won to first sale, Won to first sale rate", d + "nhóm kênh"], F),
    ("Hiệu quả seller theo kênh", [k + "Seller GMV first 90d, GMV trên mỗi seller có bán", d + "kênh thu hút; phân khúc kinh doanh"], F),
    ("Bảng điểm seller", [k + "GMV, Seller late rate", d + "seller; kênh; bang"], F),
    ("Chi tiết seller (drill-through)", [k + "GMV theo tháng, số đơn và đơn trễ mỗi tháng", d + "seller; tháng"], F)])

# ---------- taxonomy ----------
def lf(n, r, ex): return f"{n} ({r} dòng): {ex}"
fig = None
tree("2-4_phan_loai_du_lieu.png", "11 bảng nguồn 1.559.764 dòng", (INK, "#F4F4F8"), [
    ("Dữ liệu chủ\nmô tả đối tượng, ít đổi", [lf("customers", "99.441", "bang SP"), lf("sellers", "3.095", "bang SP"), lf("products", "32.951", "health_beauty")], F),
    ("Dữ liệu giao dịch\nghi sự kiện, tăng liên tục", [lf("orders", "99.441", "trạng thái delivered"), lf("order_items", "112.650", "giá 74,99 BRL"), lf("order_payments", "103.886", "credit_card")], F),
    ("Dữ liệu tương tác\nphản hồi, hành trình seller", [lf("order_reviews", "99.224", "điểm 5"), lf("mql", "8.000", "organic_search"), lf("closed_deals", "842", "ngày chốt, phân khúc")], F),
    ("Dữ liệu tham chiếu\ntra cứu, gần như tĩnh", [lf("geolocation", "1.000.163", "toạ độ theo mã bưu chính"), lf("bản dịch danh mục", "71", "beleza_saude → health_beauty")], F)],
    wb=4.6, wr=2.5)

# ---------- proposed flow ----------
fig, ax = canvas(16, 7.6)
def nd(x, y, w, h, t, s, c, f):
    box(ax, x, y, w, h, "", fc=f, ec=c); ax.text(x + w / 2, y + .38, t, fontsize=10, fontweight="bold", color=c, ha="center", va="center", zorder=5)
    ax.text(x + w / 2, y + .72, s, fontsize=9, ha="center", va="top", zorder=5, linespacing=1.12)
nd(.05, .7, 3.0, 2.0, "Bán hàng", "9 bảng oltp\n1.550.922 dòng", GREY, LGREY)
nd(.05, 3.3, 3.0, 2.0, "CRM marketing", "2 bảng crm\n8.842 dòng", GREY, LGREY)
nd(4.9, .7, 3.6, 4.6, "Staging", "khu 1: chép nguyên\n1.559.764 dòng\n\nkhu 2: làm sạch,\nchuẩn hoá, gắn cờ lỗi\n678.183 dòng", ORANGE, LORANGE)
nd(10.3, .7, 2.5, 4.6, "Kho dữ liệu", "10 chiều\n6 fact\n\nkhoá thay thế,\nlịch sử địa chỉ", BLUE, LBLUE)
nd(13.75, .7, 2.2, 2.0, "Data mart", "17 view\ntheo chủ đề", GREEN, LGREEN)
nd(13.75, 3.3, 2.2, 2.0, "Power BI", "DB1–DB5\nđọc 45 CSV", PURPLE, LPURPLE)
def lab(x, y, s): ax.text(x, y, s, fontsize=9, ha="center", va="center", zorder=6, linespacing=1.05)
arrow(ax, 3.05, 1.7, 4.9, 1.7); lab(3.97, .85, "đơn,\nthanh toán,\nreview")
arrow(ax, 3.05, 4.3, 4.9, 4.3); lab(3.97, 3.7, "lead,\ndeal")
arrow(ax, 8.5, 3.0, 10.3, 3.0); lab(9.4, 2.4, "bản ghi\nsạch")
arrow(ax, 12.8, 1.7, 13.75, 1.7); arrow(ax, 12.8, 4.3, 13.75, 4.3); lab(13.27, 3.82, "fact,\nchiều"); lab(13.27, 1.22, "số đo")
arrow(ax, 14.85, 2.7, 14.85, 3.3)
box(ax, 4.9, 6.2, 7.9, 1.3, "Nhật ký etl_log\nmã lô, số dòng, dòng bị loại kèm lý do, kiểm thử", fc=LBROWN, ec=BROWN)
for x in (6.7, 11.5): arrow(ax, x, 5.3, x, 6.2, c=BROWN, ls="--")
text(ax, .05, 5.65, "nối bằng seller_id", c=GREY)
line(ax, [(1.5, 2.7), (1.5, 3.3)], c=GREY, ls="--")
save(fig, "2-4_luong_du_lieu_de_xuat.png")

# ---------- ToolPak screenshot: six of the fourteen columns, side by side ----------
from PIL import Image
P = ROOT.parent / "project" / "attach" / "Nguoi 2" / "ảnh" / "3-1_toolpak_descriptive.png"
if P.exists():
    im = Image.open(P).convert("RGB"); f_ = im.width / 1500
    cuts = [(0, 143), (218, 323), (323, 429), (643, 745), (1169, 1250), (1250, 1334), (1398, 1500)]
    parts = [im.crop((round(a * f_), 0, round(b * f_), im.height)) for a, b in cuts]
    out = Image.new("RGB", (sum(p.width for p in parts), im.height)); x = 0
    for p in parts: out.paste(p, (x, 0)); x += p.width
    out = out.resize((out.width * 2, out.height * 2), Image.LANCZOS)
    out.save(HERE / "3-1_toolpak.png"); shutil.copy2(HERE / "3-1_toolpak.png", OUT_REPORT)

# ---------- figures shared with the slides ----------
for n in "47_don_moi_ngay 68_gia_tri_thieu 71_don_theo_thang 72_pareto_danh_muc 73_pareto_seller 79_gia_phi 80_cramer_v 81_eta 82_khoang_cach 83_tre_va_review 84_tre_theo_bang 86_don_gmv_thang 87_thu_gio 88_stl_ngay 89_stl_thang 90_black_friday 194_gmv_ba_cach_tinh".split():
    shutil.copy2(ROOT / "figures" / "p15" / f"{n}.png", OUT_REPORT)
