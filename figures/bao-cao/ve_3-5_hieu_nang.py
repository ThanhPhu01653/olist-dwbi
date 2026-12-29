"""Benchmark chart; numbers from handoff/benchmark.md (table tab:benchmark)."""
from khung_ve import *
fig, axs = plt.subplots(1, 2, figsize=(16 / 2.54, 6.6 / 2.54), gridspec_kw=dict(width_ratios=[1.25, 1]))
def bars(ax, groups, series, title):
    n = len(series)
    for k, (lab, vals, c) in enumerate(series):
        for i, v in enumerate(vals):
            if v is None: continue
            x = i + (k - (n - 1) / 2) * .38
            ax.bar(x, v, .36, color=c, label=lab if i == 0 else None)
            ax.text(x, v * 1.15, (f"{v:.0f}" if v >= 10 else f"{v:.1f}" if v >= 1 else f"{v:.2f}").replace(".", ","), ha="center", fontsize=9)
    ax.set_yscale("log"); ax.set_xticks(range(len(groups)), groups, fontsize=9); ax.set_title(title, fontsize=10, fontweight="bold", loc="left")
    ax.spines[["top", "right"]].set_visible(False); ax.legend(fontsize=9, frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(.5, -.2)); ax.tick_params(labelsize=9)
bars(axs[0], ["Q1", "Q2", "Q3", "Q4"], [("Nguồn (oltp)", [657.4, 85.7, 375.1, 6.3], "#9AA0AC"), ("Kho (dw)", [506.1, 53.8, 386.8, 0.8], BLUE)], "Nguồn so với kho (mili giây)")
bars(axs[1], ["Q1", "Q2", "Q3"], [("View thường", [770.4, 165.8, 196.3], "#9AA0AC"), ("Materialized view", [.056, .042, .193], GREEN)], "View so với materialized view")
axs[0].set_ylim(.3, 3000); axs[1].set_ylim(.02, 6000)
fig.tight_layout(pad=.4, w_pad=1.2)
save(fig, "3-5_hieu_nang.png")
