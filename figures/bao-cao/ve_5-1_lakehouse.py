"""Lakehouse figures: architecture (with tool logos), latency chart, dbt lineage summary, cropped evidence screenshots."""
from khung_ve import *
import json
from PIL import Image
L = ROOT / "figures" / "p15"

fig, ax = canvas(16, 9.6)
cols = [("Nguồn", GREY, LGREY), ("Bắt thay đổi", ORANGE, LORANGE), ("Bronze", BROWN, LBROWN), ("Silver", "#6B7280", "#EEF0F3"), ("Gold", "#B8860B", "#FFF6D6"), ("Khai thác", GREEN, LGREEN)]
desc = ["bán hàng,\nmarketing", "Debezium đọc\nlog, Kafka xếp\nhàng chờ", "giữ nguyên\ntừng sự kiện", "làm sạch,\nbỏ trùng", "mô hình sao\nnhư kho", "Trino truy vấn,\nSuperset vẽ"]
logos = [["postgresql"], ["debezium", "kafka"], ["spark"], ["spark"], ["dbt"], ["trino", "superset"]]
w, g = 2.25, 0.48; X = [0.05 + i * (w + g) for i in range(6)]
ax.add_patch(Rectangle((X[2] - .2, 0.02), X[4] + w - X[2] + .4, 6.55, fc="none", ec=BLUE, ls="--", lw=1.2))
for i, (t, c, lc) in enumerate(cols):
    box(ax, X[i], 0.25, w, 4.35, fc="white", ec=c, lw=1.4)
    box(ax, X[i], 0.25, w, 0.65, t, fc=c, ec=c, tc="white", bold=True, fs=10)
    n = len(logos[i])
    for k, l in enumerate(logos[i]):
        picture(ax, L / f"logo_{l}.png", X[i] + w / 2, 1.95 if n == 1 else 1.4 + k * 1.05, .95 if n == 1 else .7, 1.8)
    text(ax, X[i] + w / 2, 3.72, desc[i], ha="center", fs=9, linespacing=1.15)
    if i < 5: arrow(ax, X[i] + w + .03, 2.2, X[i + 1] - .03, 2.2, lw=1.8)
box(ax, X[2], 5.0, X[4] + w - X[2], 1.35, fc=LBLUE, ec=BLUE)
picture(ax, L / "logo_minio.png", X[2] + .5, 5.68, .8, 1.9); picture(ax, L / "logo_iceberg.png", X[2] + 1.95, 5.68, .8, 1.5)
text(ax, X[2] + 2.95, 5.68, "MinIO lưu tệp của cả ba tầng;\nIceberg cho giao dịch và\nxem lại phiên bản cũ", fs=9, linespacing=1.15)
box(ax, X[0], 7.55, w + g + w, 1.5, fc="white", ec=BLUE, lw=1.4)
picture(ax, L / "logo_postgresql.png", X[0] + .75, 8.3, .95); text(ax, X[0] + 1.5, 8.3, "Kho PostgreSQL\nchương 3, 16 bảng", fs=9.5, bold=True)
box(ax, X[3] + .4, 7.55, w + g + w - .4, 1.5, "Đối soát từng bảng:\n16/16 bảng khớp", fc=LGREEN, ec=GREEN, bold=True, fs=10)
line(ax, [(X[0] + w / 2, 4.6), (X[0] + w / 2, 7.5)]); arrow(ax, X[0] + w / 2, 7.2, X[0] + w / 2, 7.53)
text(ax, X[0] + w / 2 + .15, 6.1, "ETL theo lô", fs=9)
arrow(ax, X[1] + w + .03, 8.3, X[3] + .37, 8.3, lw=1.5)
xg = X[4] + w + .1
line(ax, [(X[4] + w - .4, 6.35), (X[4] + w - .4, 7.5)]); arrow(ax, X[4] + w - .4, 7.2, X[4] + w - .4, 7.53)
text(ax, X[4] + w - .25, 6.95, "bảng Gold", fs=9)
save(fig, "5-1_kien_truc_lakehouse.png")

p = [(.35, 5.6, 18.3), (.69, 15.9, 7.2), (.40, 2.6, 7.9), (.62, 12.4, 6.8), (.41, 6.0, 12.5), (.82, 29.9, 7.1)]
tot = [24.2, 23.8, 10.9, 19.8, 19.0, 37.8]
fig, ax = plt.subplots(figsize=(16 / 2.54, 7 / 2.54))
left = [0] * 6
for k, (n, c) in enumerate([("Nguồn → Kafka", BLUE), ("Kafka → Bronze (gồm chờ lượt chạy)", "#E9A36F"), ("Bronze → Silver", GREEN)]):
    v = [a[k] for a in p]; ax.barh(range(6), v, left=left, color=c, label=n, height=.62); left = [a + b for a, b in zip(left, v)]
for i, t in enumerate(tot): ax.text(t + .4, i, f"{t:.1f} giây".replace(".", ","), va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=1), zorder=5)
ax.axvline(22.6, color=INK, ls="--", lw=1); ax.text(22.8, -.62, "trung bình 22,6 giây", fontsize=9)
ax.set_yticks(range(6), [f"Lần {i+1}" for i in range(6)]); ax.set_ylim(5.6, -.95); ax.set_xlim(0, 43); ax.set_xlabel("Giây kể từ khi ghi ở nguồn")
ax.spines[["top", "right"]].set_visible(False); ax.legend(ncol=3, frameon=False, fontsize=9, loc="upper center", bbox_to_anchor=(.47, -.2), columnspacing=1.2, handlelength=1.3)
fig.tight_layout(pad=.4); save(fig, "5-1_do_tre.png")
