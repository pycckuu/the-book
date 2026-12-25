"""
Chapter 8 and the Modeling volume: oxygen entering a sediment (calculated).

Depth runs downward. Three saved times of one startup run are drawn at the
numerical cell centres, without an added point at the surface. The last one is a
broad pale line, so that the dashed steady solution stays visible on top of it.
"""

import csv
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

import figstyle as fs
from figstyle import FILL, HAIR, INK, SMALL, SOFT, TEXT, label

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        x="oxygen in porewater, mol/m", y="depth, cm", water="water", floor="sealed bottom",
        times={10000: "2.78 h", 100000: "27.8 h", 1000000: "11.6 days"}, steady="steady solution"),
    "ru": dict(
        x="кислород в поровой воде, mol/m", y="глубина, cm", water="вода", floor="закрытое дно",
        times={10000: "2.78 h", 100000: "27.8 h", 1000000: "11.6 суток"}, steady="стационарное решение"),
}

DATA = Path(__file__).resolve().parents[2] / "courses/oxygen-diffusion/en/model/results/profiles.csv"
HEIGHT = 256
LEFT, RIGHT, TOP, BOTTOM = 42, 338, 212, 14     # C = 0 and 0.2 mol/m3, depth 0 and 3 cm
C_MAX, DEPTH = 0.2, 3.0

with open(DATA) as f:
    rows = np.array([[float(v) for v in r.values()] for r in csv.DictReader(f)])
RUNS = {int(t): rows[rows[:, 0] == t] for t in np.unique(rows[:, 0])}
STEADY = RUNS[1000000][:, [1, 3]]
assert sorted(RUNS) == [10000, 100000, 1000000] and all(len(r) == 80 for r in RUNS.values())
assert all(np.array_equal(r[:, [1, 3]], STEADY) for r in RUNS.values())


def px(c):
    return LEFT + (RIGHT - LEFT) * np.asarray(c) / C_MAX


def py(cm):
    return TOP - (TOP - BOTTOM) * np.asarray(cm) / DEPTH


def at(run, cm, column=2):
    """The saved profile between two neighbouring cell centres."""
    return np.interp(cm, run[:, 1] * 100, run[:, column])


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    ax.add_patch(Rectangle((LEFT, TOP), RIGHT - LEFT, 13, facecolor="#D6E8F3", linewidth=0, zorder=0))
    label(ax, RIGHT - 5, TOP + 6.3, t["water"], SMALL, TEXT["o2"], ha="right", style="italic")
    ax.add_patch(Rectangle((LEFT, BOTTOM), RIGHT - LEFT, TOP - BOTTOM, facecolor="#FAF8F4", linewidth=0, zorder=0))

    for c in (0, 0.05, 0.1, 0.15, 0.2):
        ax.plot([px(c)] * 2, [BOTTOM, TOP], color=SOFT if c == 0 else HAIR, linewidth=0.6 if c == 0 else 0.5, zorder=1)
        label(ax, px(c), TOP + 21, "0" if c == 0 else f"{c:.2f}", fs.BODY, SOFT, ha="center")
    for cm in (0, 1, 2, 3):
        ax.plot([LEFT, RIGHT], [py(cm)] * 2, color=HAIR, linewidth=0.5, zorder=1)
        label(ax, LEFT - 6, py(cm), str(cm), fs.BODY, SOFT, ha="right")
    ax.plot([LEFT, RIGHT], [TOP] * 2, color="#8A8073", linewidth=0.9, zorder=2)
    ax.plot([LEFT, RIGHT], [BOTTOM] * 2, color=INK, linewidth=1.8, zorder=2)
    label(ax, RIGHT - 5, BOTTOM + 8, t["floor"], SMALL, SOFT, ha="right")
    title = label(ax, LEFT, HEIGHT - 11, t["x"], fs.BODY, INK)
    label(ax, LEFT + fs.width_of(title) + 0.5, HEIGHT - 7.6, "3", fs.SMALLEST, INK)
    label(ax, 12, (TOP + BOTTOM) / 2, t["y"], fs.BODY, INK, rotation=90, ha="center")

    for time, color, width, z in ((1000000, FILL["o2"], 5.0, 3), (100000, TEXT["o2"], 1.5, 5),
                                  (10000, TEXT["o2"], 1.5, 5)):
        run = RUNS[time]
        line, = ax.plot(px(run[:, 2]), py(run[:, 1] * 100), color=color, linewidth=width, zorder=z, solid_capstyle="butt")
        line.set_clip_path(Rectangle((LEFT - 2, BOTTOM), RIGHT - LEFT + 4, TOP - BOTTOM, transform=ax.transData))
    ax.plot(px(STEADY[:, 1]), py(STEADY[:, 0] * 100), color=INK, linewidth=1.0, linestyle=(0, (4, 2.4)), zorder=6)

    # each name is tied to its own curve at one depth
    def tie(cm, run, column, text, off, color, **kw):
        ax.plot([px(at(run, cm, column)) + off, 203], [py(cm)] * 2, color=INK, linewidth=0.5, zorder=7)
        label(ax, 206, py(cm), text, fs.BODY + 0.4, color, **kw)

    for time, cm, gap in ((10000, 0.42, 34), (100000, 1.55, 11)):
        label(ax, px(at(RUNS[time], cm)) - gap, py(cm), t["times"][time], fs.BODY + 0.4, TEXT["o2"], ha="right", weight="bold")
    tie(0.92, RUNS[1000000], 2, t["times"][1000000], 2.0, TEXT["o2"], weight="bold")
    tie(1.25, RUNS[1000000], 3, t["steady"], 0.0, INK)
    fs.save(fig, "oxygen-depth-profiles", lang, fs.GUIDE)


for lang in LABELS:
    draw(lang)
for time, run in RUNS.items():
    print(f"{time / 3600:6.1f} h = {time / 86400:.2f} d  C at 1 cm {at(run, 1):.4f}  deepest {run[-1, 2]:.5f}  "
          f"largest gap to steady {np.abs(run[:, 2] - run[:, 3]).max():.2e} mol/m3")
