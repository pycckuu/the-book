"""
Chapter 8: sulfate and methane for three supplies of organic carbon (calculated).

Draws data/ch8_coupled_profiles.csv, which ch8_coupled_model.py writes; no model
run is needed here. The zero of each panel stands a little inside its frame, so
that methane near zero is seen as a line of its own.
"""

import csv
from pathlib import Path

import numpy as np

import figstyle as fs
from figstyle import FILL, HAIR, INK, SMALL, SOFT, TEXT, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        titles=("Half the supply", "Reference", "Double the supply"), supply=("{} mol/m", "per year"),
        so4="sulfate", ch4="methane", none="methane\nnear zero", equal="equal at\n≈{:.0f} cm",
        x="concentration in porewater, mmol/L", y="depth, cm"),
    "ru": dict(
        titles=("Вдвое меньше", "Исходный расчёт", "Вдвое больше"), supply=("{} mol/m", "в год"),
        so4="сульфат", ch4="метан", none="метана\nпочти нет", equal="равны на\n≈{:.0f} cm",
        x="концентрация в поровой воде, mmol/L", y="глубина, cm"),
}

CASES = {"half supply": "0.5", "reference": "1", "double supply": "2"}
HEIGHT = 286
TOP, BOTTOM = 246, 36                           # depth 0 and 400 cm
START, WIDE, GAP = 34, 98, 10                   # panels
ZERO, UNIT = 5, 2.06                            # zero inside the frame, points per mmol/L

with open(Path(__file__).resolve().parent / "data/ch8_coupled_profiles.csv") as f:
    rows = list(csv.DictReader(f))
PROFILES = {c: np.array([[float(r[k]) for k in ("depth_cm", "sulfate_mM", "methane_mM")]
                         for r in rows if r["case"] == c]).T for c in CASES}


def crossing(case):
    """Depth where methane first exceeds sulfate, None if it never does."""
    z, so4, ch4 = PROFILES[case]
    i = int(np.argmax(ch4 > so4))
    return np.interp(0, (ch4 - so4)[i - 1:i + 1], z[i - 1:i + 1]) if i else None


def py(cm):
    return TOP - (TOP - BOTTOM) * np.asarray(cm) / 400


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    label(ax, 7, (TOP + BOTTOM) / 2, t["y"], fs.BODY, INK, rotation=90, ha="center")
    label(ax, START + (3 * WIDE + 2 * GAP) / 2, 8, t["x"], fs.BODY, INK, ha="center")
    for cm in range(0, 401, 100):
        label(ax, START - 4, py(cm), str(cm), fs.BODY, SOFT, ha="right")

    for n, (case, supply) in enumerate(CASES.items()):
        left = START + n * (WIDE + GAP)

        def px(c):
            return left + ZERO + UNIT * np.asarray(c)

        label(ax, left, HEIGHT - 13, t["titles"][n], fs.BODY + 0.4, INK, weight="bold", va="baseline")
        first = label(ax, left, HEIGHT - 26, t["supply"][0].format(supply), SMALL, SOFT, va="baseline")
        edge = left + fs.width_of(first) + 0.3
        label(ax, edge, HEIGHT - 23, "2", fs.SMALLEST, SOFT, va="baseline")
        label(ax, edge + 6.2, HEIGHT - 26, t["supply"][1], SMALL, SOFT, va="baseline")

        for cm in range(0, 401, 100):
            ax.plot([left, left + WIDE], [py(cm)] * 2, color=mix(HAIR, amount=0.2), linewidth=0.5, zorder=1)
        for c in (0, 20, 40):
            ax.plot([px(c)] * 2, [BOTTOM, TOP], color=mix(HAIR, amount=0.2), linewidth=0.5, zorder=1)
            label(ax, px(c), BOTTOM - 9, str(c), fs.BODY, SOFT, ha="center")
        ax.plot([left, left, left + WIDE], [TOP, BOTTOM, BOTTOM], color="#8A8F94", linewidth=0.6, zorder=2)

        z, so4, ch4 = PROFILES[case]
        for values, key in ((so4, "so4"), (ch4, "ch4")):
            ax.fill_betweenx(py(z), px(0), px(values), facecolor=mix(FILL[key], amount=0.80), linewidth=0, zorder=0.5)
        ax.plot(px(so4), py(z), color=mix(FILL["so4"], TEXT["so4"], 0.25), linewidth=2.0, zorder=4, solid_capstyle="butt")
        ax.plot(px(ch4), py(z), color=TEXT["ch4"], linewidth=2.0, zorder=5, solid_capstyle="butt")

        depth = crossing(case)
        if depth:
            ax.plot([px(0), left + WIDE], [py(depth)] * 2, color=INK, linewidth=0.8, linestyle=(0, (3, 2)), zorder=6)
            label(ax, left + WIDE, py(depth) + (11 if n == 1 else -11), t["equal"].format(5 * round(depth / 5)), SMALL, INK, ha="right",
                  halo="white")

    def names(case, cm, column, text, dx, key, **kw):
        n = list(CASES).index(case)
        c = np.interp(cm, PROFILES[case][0], PROFILES[case][column])
        label(ax, START + n * (WIDE + GAP) + ZERO + UNIT * c + dx, py(cm), text, **{"size": fs.BODY + 0.4, "color": TEXT[key], "weight": "bold", **kw})

    names("half supply", 90, 1, t["so4"], 9, "so4")
    names("half supply", 21, 2, t["none"], 5, "ch4", size=SMALL)
    names("reference", 22, 1, t["so4"], 10, "so4")
    names("reference", 260, 2, t["ch4"], 6, "ch4")
    names("double supply", 230, 2, t["ch4"], -6, "ch4", ha="right")
    fs.save(fig, "ch8_coupled_profiles", lang)


for lang in LABELS:
    draw(lang)
for case in CASES:
    z, so4, ch4 = PROFILES[case]
    print(f"{case:14} surface {so4[0]:.1f}  at {z[-1]:.0f} cm: sulfate {so4[-1]:.3f} methane {ch4[-1]:.3f}  "
          f"largest methane {ch4.max():.3f}  equal at {crossing(case)}")
