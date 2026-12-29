"""Prepare dashboard screenshots for the report: numbered markers, crops. Also draws the API flow (5.2)."""
from khung_ve import *
from PIL import Image, ImageDraw, ImageFont
SRC = HERE / "anh-dashboard"
F = ImageFont.truetype("arialbd.ttf", 62)

def out(im, name):
    OUT_REPORT.mkdir(parents=True, exist_ok=True)
    im = im.convert("RGB"); im.save(HERE / name, optimize=True); im.save(OUT_REPORT / name, optimize=True); print(name, im.size)

def mark(src, name, pts, k=1.0):
    im = Image.open(SRC / src).convert("RGB"); d = ImageDraw.Draw(im); r = int(48 * k); f = F.font_variant(size=int(62 * k))
    for i, (x, y) in enumerate(pts, 1):
        d.ellipse((x - r, y - r, x + r, y + r), fill="#5B4AA6", outline="white", width=max(3, int(6 * k))); d.text((x, y), str(i), font=f, fill="white", anchor="mm")
    out(im, name)

def crop(src, name, b): out(Image.open(SRC / src).crop(b), name)

mark("DB1_tong_quan.png", "4_DB1_tong_quan.png", [(660, 185), (900, 470), (870, 1000), (2360, 1180)])
out(Image.open(SRC / "DB1_san_pham.png"), "4_DB1_san_pham.png")
mark("DB2.png", "4_DB2.png", [(775, 190), (1130, 365), (2045, 400), (1330, 1040)])
mark("DB3.png", "4_DB3.png", [(1840, 600), (2400, 460), (1500, 1255), (850, 1130)])
mark("DB4.png", "4_DB4.png", [(1060, 610), (1800, 560), (1640, 160), (1540, 990)])
mark("DB5.png", "4_DB5.png", [(1248, 86), (560, 240), (590, 650), (1080, 500)], .6)
crop("DB1_tong_quan.png", "4_DB1_don_va_aov.png", (338, 913, 1757, 1404))
crop("DB2.png", "4_DB2_diem_theo_muc_tre.png", (1452, 318, 2092, 766))
crop("DB4.png", "4_DB4_ty_le_chot_kenh.png", (1274, 302, 1884, 862))
for a in ("DB2_key_influencers", "DB2_tooltip", "DB3_chi_tiet_MA", "DB3_tooltip_MA", "DB4_chi_tiet_seller", "DB3_rollup", "DB3_drilldown", "DB3_slice", "DB3_dice", "QR"):
    out(Image.open(SRC / f"{a}.png"), f"4_{a}.png")

# ---------- API flow ----------
fig, ax = canvas(16, 6.6)
S = [("API công khai", GREY, "IBGE\nBanco Central\nBrasilAPI\nOpen-Meteo"), ("Vùng đổ bộ", BROWN, "giữ nguyên\nphản hồi JSON\n69 lời gọi\n48.016 bản ghi"),
     ("Staging", PURPLE, "khu 1: chép,\ngắn mã lô\nkhu 2: làm sạch,\nghép đô thị"), ("Kho", BLUE, "thêm 7 cột địa lý,\n4 cột ngày,\n1 fact bang\ntheo năm"), ("DB5", "#6E3FA3", "doanh thu theo\ndân số,\nlạm phát,\ntỷ giá")]
w, g = 2.78, .5
for i, (t, c, d) in enumerate(S):
    x = .03 + i * (w + g); box(ax, x, .1, w, 3.9, fc="white", ec=c, lw=1.4); box(ax, x, .1, w, .7, t, fc=c, ec=c, tc="white", bold=True, fs=10)
    text(ax, x + w / 2, 2.4, d, ha="center", fs=9.5, linespacing=1.35)
    if i < 4: arrow(ax, x + w + .03, 2.4, x + w + g - .03, 2.4, lw=1.8)
box(ax, .03, 4.6, 7.6, 1.8, "Khi gọi API: thử lại tối đa 5 lần, chờ lâu dần;\nmột nguồn lỗi không chặn các nguồn khác", fc=LORANGE, ec=ORANGE, fs=9.5, spacing=1.35)
box(ax, 8.35, 4.6, 7.6, 1.8, "Khi dựng lại kho: đọc lại tệp JSON đã lưu,\nkhông cần mạng", fc=LGREEN, ec=GREEN, fs=9.5, spacing=1.35)
save(fig, "5-2_luong_api.png")
