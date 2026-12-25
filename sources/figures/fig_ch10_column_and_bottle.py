"""
Chapter 10: where the dose is when the bottle is closed at 100000 s (calculated).

Every coloured or hatched area is a share of the same dose, drawn at one scale:
WHOLE square points are 100 %. Inside the column the width at each depth follows
the saved profile, so the area of the blue body is the share still inside. All
values come from the saved ledgers and profiles; nothing is run here.
"""

import csv
from pathlib import Path

import numpy as np
from matplotlib.patches import Circle, PathPatch, Rectangle
from matplotlib.path import Path as MPath

import figstyle as fs
from figstyle import INK, LOSS, SMALL, SOFT, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(case=("reaction off", "reaction on"), share="{:.1f}%", inside="still in\nthe column", out="in the bottle",
               lost="consumed along\nthe column", whole="whole dose", length="1 m"),
    "ru": dict(case=("без реакции", "с реакцией"), share="{:.1f}%", inside="ещё\nв колонке", out="в бутылке",
               lost="израсходовано\nпо всей колонке", whole="вся доза", length="1 m"),
}

DATA = Path(__file__).resolve().parents[2] / "courses/advection-dispersion/model/results"
CLOSED, POROSITY, LENGTH = 100000.0, 0.30, 1.0
TRACER = "#3F6C8F"
HEIGHT = 274
WHOLE = 4200.0                                  # square points for 100 % of the dose
MID, HALF = 50, 22                              # axis and inner half-width of the column
LOW, HIGH = 126, 246                            # outlet and inlet of the column
FLASK, FOOT = 30, 12                            # inner half-width and bottom of the bottle
FULL = FOOT + WHOLE / (2 * FLASK)               # level of the whole dose in the bottle


def rows(name):
    with open(DATA / name) as f:
        return list(csv.DictReader(f))


def state(case):
    """Shares of the dose, %, and the share per metre along the column."""
    end, = [r for r in rows(f"{case}-pulse-budget.csv") if float(r["t_right_s"]) == CLOSED]
    dose, out, lost, kept = (float(end[k]) for k in ("I", "O", "B", "M_next"))
    cells = [r for r in rows(f"{case}-profiles.csv") if float(r["t_s"]) == CLOSED]
    a, b, c = np.array([[float(r[k]) for k in ("x_left_m", "x_right_m", "C_cell_average_mol_m3_water")] for r in cells]).T
    density = POROSITY * c / dose
    assert np.isclose(np.sum(density * (b - a)), kept / dose, rtol=1e-6)     # the profile holds what the ledger says
    assert np.isclose(out + lost + kept, dose) and a[0] == 0 and np.isclose(b[-1], LENGTH)
    return dict(out=100 * out / dose, lost=100 * lost / dose, kept=100 * kept / dose, edges=np.append(a, b[-1]), density=density)


CASES = [state("conservative"), state("reactive")]


def outline(ax, points, z=9, **kw):
    ax.add_patch(PathPatch(MPath(points), facecolor="none", edgecolor=mix(SOFT, amount=0.15), linewidth=1.3,
                           capstyle="round", joinstyle="round", zorder=z, **kw))


def share(ax, x, y, value, word, t, color=INK, **kw):
    label(ax, x, y, t["share"].format(value), 12, color, weight="bold", **kw)
    label(ax, x, y - (15.5 if "\n" in word else 11.5), word, SMALL, color, **kw)


def setup(ax, x0, run, name, t, rng):
    blue, edge = mix(TRACER, amount=0.60), TRACER
    axis = x0 + MID
    label(ax, axis, 264, name, fs.HEAD, INK, ha="center", weight="bold")

    # the sand column
    sand = Rectangle((axis - HALF, LOW), 2 * HALF, HIGH - LOW, facecolor="#F3EBDB", linewidth=0, zorder=2)
    ax.add_patch(sand)
    ax.add_patch(Rectangle((axis - HALF, HIGH), 2 * HALF, 4, facecolor="#DCEAF1", linewidth=0, zorder=2))
    for x, y in fs.scatter_points(rng, (axis - HALF + 1.4, axis + HALF - 1.4, LOW + 1.4, HIGH - 1.4), 3.6):
        ax.add_patch(Circle((x, y), rng.uniform(0.8, 1.4), facecolor=mix("#C9AE83", amount=rng.uniform(0.1, 0.5)), linewidth=0,
                            zorder=2.1))
    y = np.repeat(HIGH - (HIGH - LOW) * run["edges"] / LENGTH, 2)[1:-1]     # every cell average over its whole cell
    half = np.repeat(WHOLE * run["density"] * LENGTH / (HIGH - LOW) / 2, 2)
    assert half.max() < HALF and np.isclose(np.trapezoid(2 * half, -y), WHOLE * run["kept"] / 100, rtol=1e-6)    # area = share
    ax.fill_betweenx(y, axis - half, axis + half, facecolor=blue, edgecolor=edge, linewidth=0.35, zorder=4)
    outline(ax, [(axis - HALF, HIGH + 6), (axis - HALF, LOW), (axis - 2.4, LOW - 7), (axis - 2.4, LOW - 14)])
    outline(ax, [(axis + HALF, HIGH + 6), (axis + HALF, LOW), (axis + 2.4, LOW - 7), (axis + 2.4, LOW - 14)])
    ax.plot([axis - HALF, axis + HALF], [LOW, LOW], color=SOFT, linewidth=0.8, linestyle=(0, (1.2, 1.2)), zorder=9)
    ax.plot([axis - HALF - 8] * 2, [LOW, HIGH], color=SOFT, linewidth=0.8, zorder=5)
    for end in (LOW, HIGH):
        ax.plot([axis - HALF - 10.5, axis - HALF - 5.5], [end, end], color=SOFT, linewidth=0.8, zorder=5)
    label(ax, axis - HALF - 12, (LOW + HIGH) / 2, t["length"], SMALL, SOFT, ha="right")

    # the bottle, filled in shares of the dose
    level = FOOT + WHOLE * run["out"] / 100 / (2 * FLASK)
    ax.add_patch(Rectangle((axis - FLASK, FOOT), 2 * FLASK, level - FOOT, facecolor=blue, linewidth=0, zorder=4))
    ax.plot([axis - FLASK, axis + FLASK], [level, level], color=edge, linewidth=1.1, zorder=5)
    glass = [(axis - FLASK, FOOT), (axis + FLASK, FOOT), (axis + FLASK, FULL + 3), (axis + FLASK, FULL + 13),
             (axis + 9, FULL + 11), (axis + 9, FULL + 20), (axis + 9, FULL + 24), (axis - 9, FULL + 24), (axis - 9, FULL + 20),
             (axis - 9, FULL + 11), (axis - FLASK, FULL + 13), (axis - FLASK, FULL + 3)]
    curve = [MPath.CURVE4] * 3
    ax.add_patch(PathPatch(MPath(glass, [MPath.MOVETO, MPath.LINETO, MPath.LINETO] + curve + [MPath.LINETO] * 2 +
                                 [MPath.LINETO] + curve), facecolor="#F3F7F9", linewidth=0, zorder=3))
    for way in (-1, 1):
        ax.add_patch(PathPatch(MPath([(axis, FOOT), (axis + way * FLASK, FOOT), (axis + way * FLASK, FULL + 3),
                                      (axis + way * FLASK, FULL + 13), (axis + way * 9, FULL + 11), (axis + way * 9, FULL + 20),
                                      (axis + way * 9, FULL + 24)],
                                     [MPath.MOVETO, MPath.LINETO, MPath.LINETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4,
                                      MPath.LINETO]), facecolor="none", edgecolor=mix(SOFT, amount=0.15), linewidth=1.3,
                               capstyle="round", joinstyle="round", zorder=9))
    ax.plot([axis - FLASK, axis + FLASK + 5], [FULL, FULL], color=INK, linewidth=0.7, linestyle=(0, (3, 2.2)), zorder=6)
    label(ax, axis + FLASK + 8, FULL, t["whole"], SMALL, SOFT)

    right = axis + FLASK + 8
    share(ax, right, 41, run["out"], t["out"], t)
    if run["lost"] == 0:
        share(ax, right, 176, run["kept"], t["inside"], t)
        return
    share(ax, right, 236, run["kept"], t["inside"], t)
    # what the reaction consumed: a hatched block at the same scale
    tall = WHOLE * run["lost"] / 100 / (2 * FLASK)
    low = 150
    ax.add_patch(Rectangle((right, low), 2 * FLASK, tall, facecolor=mix(LOSS, amount=0.82), edgecolor=mix(LOSS, amount=0.35),
                           linewidth=0, hatch="/////", zorder=3))
    ax.add_patch(Rectangle((right, low), 2 * FLASK, tall, facecolor="none", edgecolor=LOSS, linewidth=0.9, zorder=4))
    label(ax, right + FLASK, low + tall / 2, t["share"].format(run["lost"]), 12, "#7E2235", ha="center", weight="bold", bbox=dict(
        facecolor=mix(LOSS, amount=0.90), edgecolor="none", boxstyle="round,pad=0.18"))
    label(ax, right + FLASK, low - 14, t["lost"], SMALL, "#7E2235", ha="center")


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    for k, run in enumerate(CASES):
        setup(ax, 180 * k, run, t["case"][k], t, np.random.default_rng(4))
    ax.plot([172, 172], [FOOT, 268], color=fs.HAIR, linewidth=0.7, zorder=1)
    fs.save(fig, "ch10_column_and_bottle", lang)


for case in CASES:
    print({k: round(case[k], 1) for k in ("out", "kept", "lost")})
for lang in LABELS:
    draw(lang)
