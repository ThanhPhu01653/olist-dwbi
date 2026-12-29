"""Architecture overview (five zones), detailed layered view and ETL steps."""
from khung_ve import *
IC = HERE / "bieu-tuong"
DB = [("DB1", "#2E6FB0", "Doanh thu tăng\nhay giảm?"), ("DB2", "#8A6D1F", "Giao có đúng hẹn,\nkhách hài lòng?"),
      ("DB3", "#1F7A46", "Nơi nào phí nặng,\ngiao chậm?"), ("DB4", "#8E2A3C", "Kênh nào đưa về\nngười bán tốt?"),
      ("DB5", "#6A3FA0", "Còn bang nào\nđể mở rộng?")]

# ---------- 1. overview ----------
fig, ax = canvas(16, 9.6)
Z = [("ODS", "đang vận hành", ORANGE, LORANGE, 2.35), ("Staging", "chép, làm sạch", BLUE, LBLUE, 2.45),
     ("Kho", "mô hình sao", PURPLE, LPURPLE, 2.35), ("Data mart", "theo chủ đề", GREEN, LGREEN, 2.35),
     ("BI", "năm dashboard", RED, LRED, 4.75)]
x, gap, top, h = 0.05, 0.40, 0.05, 8.2
pos = []
for t, s, c, lc, w in Z:
    box(ax, x, top, w, h, fc=lc, ec=c, lw=1.2, z=0)
    box(ax, x, top, w, 1.25, fc=c, ec=c, z=1)
    text(ax, x + w / 2, top + 0.42, t, fs=12, c="white", bold=True, ha="center")
    text(ax, x + w / 2, top + 0.92, s, fs=9, c="white", ha="center")
    pos.append((x, w, c)); x += w + gap
for i in range(4):
    a, w, c = pos[i]; arrow(ax, a + w + 0.02, 4.3, pos[i + 1][0] - 0.02, 4.3, c=INK, lw=1.8)
def cell(i, y, hh, title, body):
    a, w, c = pos[i]
    box(ax, a + 0.12, y, w - 0.24, hh, fc="white", ec=c, lw=0.9, z=2)
    text(ax, a + w / 2, y + 0.38, title, fs=9.5, bold=True, ha="center", c=c)
    text(ax, a + w / 2, y + 0.38 + (hh - 0.38) / 2, body, fs=9, ha="center", linespacing=1.25)
cell(0, 1.55, 2.2, "Bán hàng", "oltp\n9 bảng"); cell(0, 4.0, 2.2, "Marketing", "crm\n2 bảng")
cell(1, 1.55, 2.2, "Khu 1", "chép nguyên\n11 bảng"); cell(1, 4.0, 2.2, "Khu 2", "làm sạch,\ngắn cờ lỗi")
arrow(ax, pos[1][0] + 1.22, 3.76, pos[1][0] + 1.22, 3.99, c=BLUE)
cell(2, 1.55, 2.2, "Dimension", "10 bảng\ngóc nhìn"); cell(2, 4.0, 2.2, "Fact", "6 bảng\nsố đo")
cell(3, 1.55, 4.65, "4 mart", "bán hàng\n\ngiao hàng\n\ntrải nghiệm\n\nthu hút\nngười bán")
for i, logos in ((0, ["postgresql"]), (1, ["python", "postgresql"]), (2, ["postgresql"]), (3, ["postgresql"])):
    a, w, _ = pos[i]
    for k, l in enumerate(logos):
        picture(ax, IC / f"{l}.png", a + w * (k + 1) / (len(logos) + 1), 7.2, 1.0 if len(logos) == 1 else 0.8)
a, w, _ = pos[4]
for k, (n, c, q) in enumerate(DB):
    y = 1.42 + k * 1.16
    box(ax, a + 0.12, y, w - 0.24, 1.08, fc="white", ec=c, lw=0.9, z=2)
    picture(ax, IC / f"db{k+1}.png", a + 0.62, y + 0.54, 0.78)
    text(ax, a + 1.1, y + 0.54, n, fs=9.5, bold=True, c=c)
    text(ax, a + 1.95, y + 0.54, q, fs=9, linespacing=1.1)
picture(ax, IC / "powerbi.png", a + 0.62, 7.7, 0.75); text(ax, a + 1.1, 7.7, "Power BI, 45 file CSV", fs=9)
box(ax, 0.05, 8.5, 15.85, 0.95, fc=LGREY, ec=GREY, lw=0.8)
picture(ax, IC / "github.png", 0.6, 8.97, 0.62)
text(ax, 1.1, 8.97, "Nhật ký etl_log ghi mọi lần chạy, dòng bị loại và kết quả kiểm thử. Mã nguồn trên GitHub.", fs=9)
save(fig, "3-2_kien_truc_tong_quan.png")

# ---------- 2. detailed layers (after the layered drawing in the slides) ----------
fig, ax = canvas(16, 18.95)
L = [
 ("BI (Power BI)", RED, LRED, "powerbi", 2.75, "47 bảng · 35 quan hệ · 100 measure",
   [["DB1 Tổng quan, doanh thu", "DB2 Giao hàng, trải nghiệm"], ["DB3 Địa lý, phí vận chuyển", "DB4 Thu hút người bán"], ["DB5 Thị trường Brazil (dữ liệu API)"]]),
 ("Data mart", GREEN, LGREEN, "postgresql", 2.1, "4 mart · 17 view, 4 materialized view",
   [["mart_sales · 6 view", "mart_fulfillment · 4 view"], ["mart_cx · 4 view", "mart_acquisition · 3 view"]]),
 ("Kho dữ liệu\nschema dw", PURPLE, LPURPLE, "postgresql", 5.0, "10 dimension + 6 fact · 614.223 dòng",
   [["date", "geography", "customer", "seller"], ["product", "order_status", "payment_type"], ["lead_origin", "lead_profile", "sales_rep"],
    ["order_item", "order_fulfillment", "payment"], ["review", "lead_funnel", "seller_monthly"]]),
 ("Staging, khu 2\nschema ods", BLUE, LBLUE, "postgresql", 2.1, "18 bảng · 678.183 dòng · 42 dòng bị loại",
   [["11 bảng đã làm sạch, có cờ lỗi", "7 bảng tham chiếu và phụ trợ"]]),
 ("Staging, khu 1\nschema staging", BLUE, LBLUE, "python", 1.75, "11 bảng · 1.559.764 dòng",
   [["bản sao nguyên trạng, thêm mã lô và thời điểm nạp"]]),
 ("ODS\nschema oltp, crm", ORANGE, LORANGE, "postgresql", 2.1, "11 bảng · 1.559.764 dòng",
   [["bán hàng: 9 bảng", "marketing: 2 bảng"]]),
]
y = 0.05; XW = 12.55
steps = ["xuất 45 CSV", "tổng hợp sẵn", "đổi khoá, tính số đo", "làm sạch, gắn cờ", "chép dòng mới"]
for i, (n, c, lc, logo, hh, cap, rows) in enumerate(L):
    if i >= 3: hh = 1.95
    box(ax, 0.05, y, XW, hh, fc=lc, ec=c, lw=1.2, z=0)
    text(ax, 0.25, y + 0.55, n, fs=10, bold=True, c=c, linespacing=1.25)
    picture(ax, IC / f"{logo}.png", 0.75, y + hh - 0.48, 0.66)
    text(ax, 3.35, y + 0.35, cap, fs=9.5, bold=True, c=INK)
    ry = y + 0.68
    for j, r in enumerate(rows):
        if i == 2 and j in (0, 3):
            text(ax, 3.35, ry + 0.2, "Dimension (dim_…)" if j == 0 else "Fact (fact_…)", fs=9, bold=True, c=BLUE if j == 0 else ORANGE); ry += 0.45
        w = (XW - 3.35 - 0.1 - 0.12 * (len(r) - 1)) / len(r)
        for k, t in enumerate(r):
            cc, ff = (c, "white") if i != 2 else ((BLUE, LBLUE) if j < 3 else (ORANGE, LORANGE))
            box(ax, 3.35 + k * (w + 0.12), ry, w, 0.56, t, fc=ff, ec=cc, fs=9 if len(r) < 5 else 9, lw=0.8, r=0.08)
        ry += 0.64
    L[i] = (y, hh, c)
    y += hh
    if i < 5:
        arrow(ax, 7.6, y + 0.60, 7.6, y + 0.02, c=INK, lw=1.8)
        text(ax, 7.85, y + 0.31, steps[i], fs=9, it=True); y += 0.62
H = y
box(ax, 12.85, 0.05, 3.1, H - 0.05, fc=LBROWN, ec=BROWN, lw=1.2, z=0)
text(ax, 14.4, 0.45, "Điều phối", fs=10.5, bold=True, c=BROWN, ha="center")
picture(ax, IC / "python.png", 13.9, 1.25, 0.85); picture(ax, IC / "github.png", 14.95, 1.25, 0.85)
text(ax, 14.4, 2.75, "Một lệnh Python\nchạy từ nguồn\nđến file CSV.\nMã trên GitHub.", fs=9, ha="center", linespacing=1.3)
text(ax, 14.4, 5.0, "Giám sát", fs=10.5, bold=True, c=BROWN, ha="center")
text(ax, 14.4, 5.45, "schema etl_log", fs=9, ha="center", it=True)
for k, (a, b) in enumerate([("job_run", "mỗi lần chạy:\nthời gian, số dòng"), ("rejected_rows", "dòng bị loại\nkèm lý do"), ("dq_check", "136 phép kiểm\nthử mỗi lần nạp"),
                            ("watermark", "mốc nạp tăng dần"), ("batch_metrics", "chỉ số chính\ncủa mỗi lô"), ("fact_load_issue", "giá trị bất thường\nkhi nạp fact")]):
    yy = 5.95 + k * 1.95
    box(ax, 13.0, yy, 2.8, 1.75, fc="white", ec=BROWN, lw=0.8)
    text(ax, 14.4, yy + 0.42, a, fs=9, bold=True, ha="center"); text(ax, 14.4, yy + 1.1, b, fs=9, ha="center", linespacing=1.25)
print("H", H)
save(fig, "3-2_kien_truc_chi_tiet.png")

# ---------- 3. ETL steps ----------
fig, ax = canvas(16, 8.3)
S = [("Trích xuất", "11 job", "Chép dòng mới\ntừ ODS sang\nstaging khu 1", "1.559.764\ndòng", "python", ORANGE, LORANGE),
     ("Làm sạch", "17 job", "Chuẩn hoá,\ngắn cờ, loại\ndòng sai", "42 dòng\nbị loại", "postgresql", BLUE, LBLUE),
     ("Nạp\ndimension", "11 job", "Cấp khoá, gom\nnhóm, giữ lịch\nsử địa chỉ", "154.439\ndòng", "postgresql", PURPLE, LPURPLE),
     ("Nạp fact", "6 job", "Đổi mã thành\nkhoá, tính thời\ngian giao", "459.784\ndòng", "postgresql", PURPLE, LPURPLE),
     ("Data mart,\nkiểm thử", "17 view", "Tổng hợp sẵn;\n136 phép kiểm\nthử phải đạt", "136/136\nđạt", "postgresql", GREEN, LGREEN),
     ("Xuất CSV", "45 file", "Ghi file cho\nPower BI đọc", "45 file\nCSV", "python", RED, LRED)]
w, g = 2.42, 0.28
for k, (t, j, b, r, l, c, lc) in enumerate(S):
    x = 0.05 + k * (w + g)
    box(ax, x, 0.05, w, 6.7, fc=lc, ec=c, lw=1.1, z=0)
    box(ax, x, 0.05, w, 1.2, t, fc=c, ec=c, tc="white", bold=True, fs=10, z=1)
    picture(ax, IC / f"{l}.png", x + w / 2, 1.95, 0.95)
    text(ax, x + w / 2, 2.75, j, fs=10, bold=True, c=c, ha="center")
    text(ax, x + w / 2, 3.95, b, fs=9, ha="center", linespacing=1.3)
    box(ax, x + 0.12, 5.25, w - 0.24, 1.35, r, fc="white", ec=c, fs=10, bold=True, tc=c)
    if k: arrow(ax, x - g - 0.02, 1.95, x + 0.02, 1.95, lw=1.8)
box(ax, 0.05, 7.0, 15.87, 1.2, "Mỗi job ghi một dòng vào etl_log.job_run: giờ bắt đầu, giờ kết thúc, số dòng đọc, chèn, cập nhật, loại.\nMột job lỗi thì cả lần chạy dừng và được đánh dấu failed.",
    fc=LBROWN, ec=BROWN, fs=9, lw=0.8)
save(fig, "3-3_cac_buoc_etl.png")
