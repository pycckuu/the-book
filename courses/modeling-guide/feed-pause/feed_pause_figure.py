"""
Modeling volume: a pause in the toluene feed (calculated from outlet-and-cells.csv).

Top: toluene at the outlet after its return. The constant number (broad grey
line) and decay at 0.04 per day (dashes on it) are both drawn: they differ by
up to 0.056 percentage points. Bottom: attached cells near the inlet during the
pause, on a logarithmic scale. No model is run here; feed_pause_model.py writes
the table.
"""

import csv
import sys
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sources/figures"))
import figstyle as fs
from figstyle import BODY, HAIR, INK, LOSS, SMALL, SOFT, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        outlet="Toluene at the outlet, % of the feed", x1="hours since toluene returned",
        cells="Attached cells near the inlet, % of the number before the pause", x2="days without toluene (logarithmic cell scale)",
        fixed="A, constant number", slow="B, decay 0.04 per day", fast="C, decay 0.5 per day", dormant="D, dormancy",
        both="gray: A, constant number; dashes: B, decay 0.04 per day\n(they differ by at most 0.06 percentage points)",
        seen="experiment: prior rate\nrestored within 6 h"),
    "ru": dict(
        outlet="Толуол на выходе, % от подачи", x1="часы после возвращения толуола",
        cells="Прикреплённые клетки у входа, % от числа до паузы", x2="дни без толуола (шкала клеток логарифмическая)",
        fixed="A, постоянное число", slow="B, отмирание 0.04 в день", fast="C, отмирание 0.5 в день", dormant="D, покой",
        both="серая: A, постоянное число; штрихи: B, отмирание 0.04 в день\n(расходятся не более чем на 0.06 процентного пункта)",
        seen="опыт: прежняя скорость\nвернулась за 6 h или быстрее"),
}

STOP, RETURN = 3, 133                            # days
SLOW, SLOW_TEXT, REST, REST_TEXT = "#B0743A", "#85531F", "#3F6C8F", "#2F5674"
GREY = "#8A8F94"
HEIGHT = 298
X0, X1 = 24, 338
OUT0, OUT1 = 182, 278                            # points at 0 and 100 %
CELL0, CELL1, LOW, HIGH = 32, 124, 2.5, 130      # logarithmic axis


def histories():
    with open(HERE / "outlet-and-cells.csv") as f:
        rows = list(csv.DictReader(f))
    keys = ("day", "outlet_toluene_over_feed", "all_inlet_cells_over_maximum")
    runs = {}
    for name in ("fixed", "decay 0.04", "decay 0.5", "dormant"):
        day, outlet, cells = np.array([[float(r[k]) for k in keys] for r in rows if r["case"] == name]).T
        after, pause = day >= RETURN, (day >= STOP) & (day <= RETURN)
        assert day[after][0] == RETURN and day[pause][0] == STOP
        runs[name] = dict(hour=24 * (day[after] - RETURN), outlet=100 * outlet[after],
                          day=day[pause] - STOP, cells=100 * cells[pause] / cells[pause][0])
    return runs


RUNS = histories()
APART = np.max(np.abs(RUNS["fixed"]["outlet"] - RUNS["decay 0.04"]["outlet"]))
assert APART <= 0.06


def hx(hour):
    return X0 + (X1 - X0) * np.asarray(hour) / 24


def dx(day):
    return X0 + (X1 - X0) * np.asarray(day) / 130


def oy(percent):
    return OUT0 + (OUT1 - OUT0) * np.asarray(percent) / 100


def cy(percent):
    return CELL0 + (CELL1 - CELL0) * np.log(np.asarray(percent) / LOW) / np.log(HIGH / LOW)


def grid(ax, x, marks, y, values, bottom, top):
    for mark in marks:
        ax.plot([x(mark)] * 2, [bottom, top], color=mix(HAIR, amount=0.45), linewidth=0.5, zorder=1)
        label(ax, x(mark), bottom - 8, str(mark), BODY, SOFT, ha="center")
    for value in values:
        ax.plot([X0, X1], [y(value)] * 2, color=mix(HAIR, amount=0.3), linewidth=0.5, zorder=1)
        label(ax, X0 - 5, y(value), str(value), BODY, SOFT, ha="right")
    ax.plot([X0, X1], [bottom] * 2, color=SOFT, linewidth=0.6, zorder=1.1)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)

    # top: the outlet during the first day after the return
    label(ax, X0, HEIGHT - 9, t["outlet"], BODY + 0.4, INK, weight="bold")
    grid(ax, hx, range(0, 25, 6), oy, (0, 50, 100), OUT0, OUT1)
    label(ax, (X0 + X1) / 2, OUT0 - 20, t["x1"], BODY, INK, ha="center")
    ax.add_patch(Rectangle((X0, OUT0), hx(6) - X0, OUT1 - OUT0, facecolor=mix(INK, amount=0.94), linewidth=0, zorder=0.5))
    ax.plot([hx(6)] * 2, [OUT0, OUT1], color=INK, linewidth=0.9, linestyle=(0, (1, 1.8)), zorder=6)
    label(ax, hx(6) + 5, oy(100) - 11, t["seen"], SMALL, INK)
    for name, look in (("fixed", dict(color=mix(GREY, amount=0.35), linewidth=4.2, zorder=3)),
                       ("decay 0.5", dict(color=LOSS, linewidth=1.8, zorder=4)),
                       ("dormant", dict(color=REST, linewidth=1.8, zorder=5)),
                       ("decay 0.04", dict(color=SLOW_TEXT, linewidth=1.1, linestyle=(0, (3, 2)), zorder=7))):
        run = RUNS[name]
        n = np.searchsorted(run["hour"], 24 + 1e-6)
        line, = ax.plot(hx(run["hour"][:n]), oy(run["outlet"][:n]), solid_capstyle="butt", solid_joinstyle="round", **look)
        line.set_clip_path(Rectangle((X0, OUT0), X1 - X0, OUT1 - OUT0, transform=ax.transData))
    run = RUNS["decay 0.5"]                        # on the shared rise the red line shows on both sides of the blue one
    n = int(np.argmax(run["outlet"][:np.searchsorted(run["hour"], 6)])) + 1
    line, = ax.plot(hx(run["hour"][:n]), oy(run["outlet"][:n]), color=LOSS, linewidth=4.0, solid_capstyle="butt", zorder=4)
    line.set_clip_path(Rectangle((X0, OUT0), X1 - X0, OUT1 - OUT0, transform=ax.transData))
    label(ax, hx(11.0), oy(45), t["fast"], BODY, LOSS, weight="bold")
    label(ax, hx(2.55), oy(38), t["dormant"], BODY, REST_TEXT, weight="bold")
    label(ax, X1 - 2, oy(70), t["both"], SMALL, INK, ha="right")
    ax.plot([hx(21)] * 2, [oy(70) - 10, oy(14.5)], color=INK, linewidth=0.5, zorder=8)

    # bottom: the cells during the pause
    label(ax, X0, CELL1 + 12, t["cells"], BODY + 0.4, INK, weight="bold")
    grid(ax, dx, range(0, 121, 30), cy, (3, 10, 30, 100), CELL0, CELL1)
    label(ax, (X0 + X1) / 2, 9, t["x2"], BODY, INK, ha="center")
    for name, look in (("fixed", dict(color=mix(GREY, amount=0.35), linewidth=2.6, zorder=3)),
                       ("decay 0.5", dict(color=LOSS, linewidth=1.8, zorder=4)),
                       ("dormant", dict(color=REST, linewidth=1.8, zorder=5)),
                       ("decay 0.04", dict(color=SLOW_TEXT, linewidth=1.3, linestyle=(0, (3, 2)), zorder=7))):
        ax.plot(dx(RUNS[name]["day"]), cy(RUNS[name]["cells"]), solid_capstyle="butt", **look)
    label(ax, X1 - 2, cy(104.8) + 6.5, t["dormant"], BODY, REST_TEXT, weight="bold", ha="right")
    label(ax, dx(80), cy(100) - 8.5, t["fixed"], BODY, SOFT, weight="bold", ha="right")
    label(ax, X1 - 2, cy(33) + 8, t["slow"], BODY, SLOW_TEXT, weight="bold", ha="right")
    label(ax, X1 - 2, cy(4.27) + 8, t["fast"], BODY, LOSS, weight="bold", ha="right")
    fs.save(fig, "feed-pause", lang, fs.GUIDE)


for lang in LABELS:
    draw(lang)
print(f"constant number and decay 0.04 per day: at most {APART:.4f} percentage points apart")
for name, run in RUNS.items():
    print(f"{name:10} highest {run['outlet'].max():.2f} %, after 6 h {np.interp(6, run['hour'], run['outlet']):.2f} %, "
          f"cells left {run['cells'][-1]:.2f} %")
