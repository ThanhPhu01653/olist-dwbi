"""Concept-level dimension system: business names only, six groups, hierarchies with real values."""
from khung_ve import *

G = [
 ("Thời gian", BLUE, LBLUE, [
   ("Lịch", ["Năm\n2017", "Quý\nQuý 4/2017", "Tháng\n11/2017", "Ngày\n24/11/2017"]),
   ("Loại ngày", ["Loại ngày\nngày lễ, Black Friday", "Ngày\n25/12/2017"])]),
 ("Địa lý", GREEN, LGREEN, [
   ("Hành chính", ["Vùng\nSudeste", "Bang\nSão Paulo", "Thành phố\ncampinas", "Mã bưu chính\n13010"])]),
 ("Đối tượng", PURPLE, LPURPLE, [
   ("Khách hàng", ["Vùng, bang\nMinas Gerais", "Thành phố\nbelo horizonte", "Khách hàng\n570eb70f…"]),
   ("Người bán", ["Vùng, bang\nParaná", "Thành phố\ncuritiba", "Người bán\n01266d4c…"]),
   ("Nhân viên", ["Vai trò\nsàng lọc, chốt hợp đồng", "Nhân viên sales\n068066e2…"])]),
 ("Sản phẩm", ORANGE, LORANGE, [
   ("Ngành hàng", ["Nhóm ngành\nHome & Furniture", "Danh mục\nbed_bath_table", "Sản phẩm\n0009406f…"]),
   ("Cỡ hàng", ["Cỡ hàng\nS, M, L, XL", "Sản phẩm\n0009406f…"])]),
 ("Trạng thái,\nthanh toán", BROWN, LBROWN, [
   ("Trạng thái", ["Nhóm trạng thái\nHoàn tất", "Trạng thái đơn\nđã giao"]),
   ("Thanh toán", ["Nhóm hình thức\nThẻ", "Hình thức\nthẻ tín dụng"])]),
 ("Marketing", RED, LRED, [
   ("Kênh", ["Nhóm kênh\nTrả phí", "Kênh\npaid_search"]),
   ("Hồ sơ lead", ["Loại người bán tiềm năng\nonline_medium", "Ngành đăng ký\npet"])]),
]
ROW, GAP = 1.05, 0.28
H = sum(len(g[3]) * ROW + GAP for g in G) + 0.1
fig, ax = canvas(16, H)
y = 0.1
for name, c, lc, rows in G:
    h = len(rows) * ROW
    ax.add_patch(Rectangle((0.05, y), 15.9, h, fc=lc, ec="none", zorder=0))
    box(ax, 0.05, y, 2.25, h, name, fc=c, ec=c, tc="white", bold=True, fs=10)
    for i, (lab, levels) in enumerate(rows):
        yy = y + i * ROW
        text(ax, 2.45, yy + ROW / 2, lab, fs=9, bold=True, c=c)
        x0, n = 4.35, len(levels)
        gap = 0.42
        w = (15.8 - x0 - 3 * gap) / 4
        ws = [w] * n
        if n == 3: ws = [(4 * w + gap) / 3] * 3
        if n == 2: ws = [(4 * w + 2 * gap) / 2] * 2
        x = x0
        for k, t in enumerate(levels):
            a, b = t.split("\n")
            box(ax, x, yy + 0.1, ws[k], ROW - 0.2, "", fc="white", ec=c, lw=0.9)
            text(ax, x + ws[k] / 2, yy + 0.35, a, fs=9, bold=True, ha="center")
            text(ax, x + ws[k] / 2, yy + 0.72, b, fs=9, c="#444", ha="center")
            if k and lab != "Hồ sơ lead": arrow(ax, x - gap + 0.02, yy + ROW / 2, x - 0.02, yy + ROW / 2, c=c)
            x += ws[k] + gap
    y += h + GAP
save(fig, "3-4_he_thong_chieu_khai_niem.png")
