"""
Draw the English and Russian versions of the feed-pause figure from outlet-and-cells.csv.

No model run is needed: feed_pause_model.py writes the table.
"""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
STOP, RETURN = 3, 133                    # days
blue, orange, green, grey = "#0072B2", "#D55E00", "#00795A", "#555555"
TEXT = {
    "en": dict(
        left="After toluene returns", right="Cells near the inlet",
        x1="hours since toluene returned", y1="toluene at the outlet (% of feed)",
        x2="days without toluene", y2="attached cells (% of pre-pause number)",
        fixed="constant number,\nor decay 0.04 per day", decay="decay 0.5 per day", dormant="dormancy",
        slow="decay 0.04 per day", seen="experiment:\nrecovered by here"),
    "ru": dict(
        left="После возвращения толуола", right="Клетки у входа",
        x1="часы после возвращения толуола", y1="толуол на выходе (% от подачи)",
        x2="дни без толуола", y2="клетки (% от числа до паузы)",
        fixed="постоянное число клеток\nили отмирание 0,04 в день", decay="отмирание 0,5 в день", dormant="покой",
        slow="отмирание 0,04 в день", seen="опыт: к этому часу\nочистка восстановилась"),
}

with open(HERE / "outlet-and-cells.csv") as f:
    rows = list(csv.DictReader(f))


def case(name):
    keys = ("day", "outlet_toluene_over_feed", "all_inlet_cells_over_maximum")
    return np.array([[float(r[k]) for k in keys] for r in rows if r["case"] == name]).T


for lang, t in TEXT.items():
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 4.5), dpi=240)
    for name, color, style in (("fixed", grey, "-"), ("decay 0.5", orange, "-"),
                               ("decay 0.04", green, "--"), ("dormant", blue, "-")):
        day, outlet, cells = case(name)
        after = day >= RETURN
        if name != "decay 0.04":         # its outlet curve lies on the constant one
            a.plot(24 * (day[after] - RETURN), 100 * outlet[after], color=color, linewidth=2.2)
        pause = (day >= STOP) & (day <= RETURN)
        if name != "fixed":
            b.plot(day[pause] - STOP, 100 * cells[pause] / cells[pause][0], color=color,
                   linewidth=2.2, linestyle=style)
    a.axvline(6, color="black", linewidth=1.2, linestyle=":")
    a.text(6.4, 97, t["seen"], va="top", fontsize=10)
    a.text(10.0, 50, t["decay"], color=orange, fontsize=10.5, fontweight="bold")
    a.text(2.9, 30, t["dormant"], color=blue, fontsize=10.5, fontweight="bold",
           bbox=dict(facecolor="white", edgecolor="none", pad=1))
    a.text(23.8, 8.5, t["fixed"], color=grey, fontsize=10, va="top", ha="right", fontweight="bold")
    a.set(xlim=(0, 24), ylim=(-6, 100), xlabel=t["x1"], ylabel=t["y1"])
    a.set_xticks(range(0, 25, 6))
    a.set_yticks(range(0, 101, 20))
    b.set_yscale("log")
    b.text(128, 116, t["dormant"], color=blue, fontsize=10.5, ha="right", fontweight="bold")
    b.text(128, 46, t["slow"], color=green, fontsize=10.5, ha="right", fontweight="bold")
    b.text(128, 5.2, t["decay"], color=orange, fontsize=10.5, ha="right", fontweight="bold")
    b.set(xlim=(0, 130), ylim=(2, 200), xlabel=t["x2"], ylabel=t["y2"])
    b.set_xticks(range(0, 131, 30))
    b.set_yticks([3, 10, 30, 100], ["3", "10", "30", "100"])
    b.minorticks_off()
    for ax, title in ((a, t["left"]), (b, t["right"])):
        ax.set_title(title, fontsize=12, pad=10)
        ax.grid(color="#E6E6E6", linewidth=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(w_pad=2)
    target = HERE.parent / "figures" / lang / "feed-pause.png"
    fig.savefig(target, facecolor="white")
    plt.close(fig)
    print("Saved", target.relative_to(HERE.parent))
