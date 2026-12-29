"""API section charts; data: 5-2_so_lieu.json (SELECT from mart_market views)."""
from khung_ve import *
import json
D = json.loads((HERE / "5-2_so_lieu.json").read_text(encoding="utf8"))
RC = {"Sudeste": BLUE, "Sul": GREEN, "Nordeste": ORANGE, "Norte": PURPLE, "Centro-Oeste": "#3AA6A6"}
fig, ax = plt.subplots(figsize=(16 / 2.54, 11.5 / 2.54)); S = D["state"]
for i, (s, r, v, k) in enumerate(S):
    ax.barh(i, v, color=RC[r], height=.7); ax.text(v + .6, i, f"{v:.1f}".replace(".", ",") + f"  (hạng {k} theo GMV)", va="center", fontsize=9)
ax.set_yticks(range(27), [x[0] for x in S], fontsize=9); ax.invert_yaxis(); ax.set_xlim(0, 68); ax.margins(y=.01); ax.set_xlabel("BRL trên 1.000 dân, năm 2017")
ax.legend([Rectangle((0, 0), 1, 1, color=c) for c in RC.values()], RC, frameon=False, fontsize=9, loc="lower right"); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(pad=.4); save(fig, "5-2_gmv_theo_dan_so.png")
fig, ax = plt.subplots(figsize=(16 / 2.54, 7.2 / 2.54)); M = D["month"]; x = range(len(M))
base = [M[0][1], M[0][2], M[0][3]]
for k, n, c in [(1, "Danh nghĩa (BRL)", BLUE), (2, "Trừ lạm phát (giá 01/2016)", ORANGE)]: ax.plot(x, [m[k] / 1e6 for m in M], color=c, lw=2, label=n)
ax.plot(x, [m[3] / 1e6 for m in M], color=GREEN, lw=2, label="Quy ra USD")
ax.set_xticks(list(x)[::3], [m[0][5:] + "/" + m[0][:4] for m in M][::3]); ax.set_ylabel("Triệu"); ax.set_ylim(0, 1.1); ax.grid(axis="y", color="#E5E5EA"); ax.spines[["top", "right"]].set_visible(False)
ax.yaxis.set_major_formatter(lambda v, p: f"{v:.1f}".replace(".", ",")); ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(.48, -.12), fontsize=9)
fig.tight_layout(pad=.4); save(fig, "5-2_danh_nghia_thuc_usd.png")
