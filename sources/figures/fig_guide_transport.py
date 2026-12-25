"""
Modeling volume: a dissolved pulse in four column runs (calculated, synthetic).

Left: the share of its own dose that leaves the column per day. Every saved
interval is one step, from t = 0; one scale throughout, so equal areas are equal
shares. The dashed outline repeats the run without loss. Right: where the dose
was at the end of the 600000 s window. All values come from the saved ledgers.
"""

import csv
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

import figstyle as fs
from figstyle import HAIR, INK, LOSS, SMALL, SOFT, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        left="Leaving the column,\n% of the dose per day", right="Where the dose was\nafter 6.94 days, %",
        x="days since the feed began", feed="feed", ref="no parent loss, for comparison",
        out="left the column", lost="parent loss", dose="dose {} mol/m", twice="doubled dose {} mol/m",
        rows={"conservative": ("No parent loss", "the reference run"),
              "reactive": ("Parent loss", "a lower peak: part is lost"),
              "more-dispersion": ("Doubled dispersion", "a lower peak, yet nothing is lost"),
              "faster-flow": ("Doubled velocity", "earlier and sharper")}),
    "ru": dict(
        left="Выходит из колонки,\n% дозы в сутки", right="Где была доза\nчерез 6.94 суток, %",
        x="сутки от начала подачи", feed="подача", ref="без потерь, для сравнения",
        out="вышло", lost="потери вещества", dose="доза {} mol/m", twice="удвоенная доза {} mol/m",
        rows={"conservative": ("Без потерь", "исходный расчёт"),
              "reactive": ("Потери исходного вещества", "пик ниже: часть потеряна"),
              "more-dispersion": ("Удвоенная дисперсия", "пик ниже, но потерь нет"),
              "faster-flow": ("Удвоенная скорость", "раньше и острее")}),
}

DATA = Path(__file__).resolve().parents[2] / "courses/advection-dispersion/model/results"
DAY, FEED = 86400.0, 20000.0
TRACER = "#3F6C8F"
HEIGHT = 330
UNIT = 0.32                                    # points per (% of dose per day)
LEFT, RIGHT, SPAN = 26, 222, 4.0               # time axis: 0 to 4 days
BAR0, BAR1 = 242, 346
BASE = {"conservative": 254, "reactive": 192, "more-dispersion": 130, "faster-flow": 28}
TOP = {case: 230 if case == "faster-flow" else 100 for case in BASE}


def ledger(case):
    with open(DATA / f"{case}-pulse-budget.csv") as f:
        rows = list(csv.DictReader(f))
    a, b, flux, out, lost, kept, fed = np.array([[float(r[k]) for k in (
        "t_left_s", "t_right_s", "F_out_right_endpoint", "O", "B", "M_next", "I")] for r in rows]).T
    assert a[0] == 0 and np.array_equal(a[1:], b[:-1]) and b[-1] == 600000
    dose = fed[-1]
    run = dict(edges=np.r_[a, b[-1]] / DAY, rate=100 * flux * DAY / dose, dose=dose, out=100 * out[-1] / dose,
               lost=100 * lost[-1] / dose, kept=100 * kept[-1] / dose,
               late=100 * (out[-1] - np.interp(SPAN * DAY, b, out)) / dose)
    assert np.isclose(np.sum(run["rate"] * np.diff(run["edges"])), run["out"])      # area = exported share
    assert np.isclose(run["out"] + run["lost"] + run["kept"], 100)
    return run


CASES = {case: ledger(case) for case in BASE}


def px(day):
    return LEFT + (RIGHT - LEFT) * np.asarray(day) / SPAN


def steps(ax, run, base, **kw):
    n = np.searchsorted(run["edges"], SPAN)
    edges = np.minimum(run["edges"][:n + 1], SPAN)
    ax.stairs(base + run["rate"][:n] * UNIT, px(edges), baseline=base if kw.get("fill") else None, **kw)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    label(ax, LEFT, HEIGHT - 13, t["left"], fs.BODY, INK, weight="bold")
    label(ax, BAR0, HEIGHT - 13, t["right"], fs.BODY, INK, weight="bold")

    for day in range(5):
        for case, base in BASE.items():
            ax.plot([px(day)] * 2, [base, base + TOP[case] * UNIT], color=mix(HAIR, amount=0.45), linewidth=0.5, zorder=1)
        label(ax, px(day), BASE["faster-flow"] - 8, str(day), fs.BODY, SOFT, ha="center")
    label(ax, (LEFT + RIGHT) / 2, 7, t["x"], fs.BODY, INK, ha="center")

    for case, base in BASE.items():
        run = CASES[case]
        name, note = t["rows"][case]
        head = base + TOP[case] * UNIT + 10
        title = label(ax, LEFT, head, name, fs.BODY + 0.4, INK, weight="bold")
        label(ax, LEFT + fs.width_of(title) + 6, head - 0.3, note, SMALL, SOFT)
        for value in (0, 100, 200)[:3 if TOP[case] > 200 else 2]:
            ax.plot([LEFT, RIGHT], [base + value * UNIT] * 2, linewidth=0.6 if value == 0 else 0.5, zorder=1.1,
                    color=SOFT if value == 0 else mix(HAIR, amount=0.3))
            label(ax, LEFT - 5, base + value * UNIT, str(value), fs.BODY, SOFT, ha="right")

        steps(ax, run, base, fill=True, color=mix(TRACER, amount=0.68), linewidth=0, zorder=2)
        steps(ax, run, base, color=TRACER, linewidth=1.5, zorder=4)
        if case != "conservative":
            steps(ax, CASES["conservative"], base, color=INK, linewidth=0.8, linestyle=(0, (3, 2)), zorder=5)

        # the dose at the end of the window, as one bar
        low, high = base + 1, base + 18
        split = BAR0 + (BAR1 - BAR0) * run["out"] / 100
        dose = label(ax, BAR0, high + 7, t["twice" if case == "faster-flow" else "dose"].format(format(run["dose"], "#.3g")),
                     SMALL, INK)
        label(ax, BAR0 + fs.width_of(dose) + 0.4, high + 10, "2", fs.SMALLEST, INK)
        ax.add_patch(Rectangle((BAR0, low), split - BAR0, high - low, facecolor=mix(TRACER, amount=0.68), linewidth=0,
                               zorder=3))
        value = dict(size=fs.BODY + 1, color=INK, weight="bold", ha="center")
        if run["lost"] > 0:
            ax.add_patch(Rectangle((split, low), BAR1 - split, high - low, facecolor=mix(LOSS, amount=0.82),
                                   edgecolor=mix(LOSS, amount=0.35), linewidth=0, hatch="/////", zorder=3))
            ax.plot([split] * 2, [low, high], color=LOSS, linewidth=0.8, zorder=4)
            label(ax, (split + BAR1) / 2, (low + high) / 2, format(run["lost"], ".1f"), zorder=21,
                  bbox=dict(facecolor=mix(LOSS, amount=0.90), edgecolor="none", boxstyle="round,pad=0.16"), **value)
            label(ax, BAR1, low - 7, t["lost"], SMALL, LOSS, ha="right")
            label(ax, (BAR0 + split) / 2, (low + high) / 2, format(run["out"], ".1f"), **value)
        else:
            label(ax, (BAR0 + split) / 2, (low + high) / 2, "≈100", **value)
        ax.add_patch(Rectangle((BAR0, low), BAR1 - BAR0, high - low, facecolor="none", edgecolor=TRACER, linewidth=0.8,
                               zorder=5))
        assert run["kept"] < 0.01                  # what is still inside is too thin to draw

    # signs explained once, where they first appear
    base = BASE["conservative"]
    label(ax, BAR0, base - 6, t["out"], SMALL, "#2F5674")
    ax.add_patch(Rectangle((LEFT, base - 1.2), px(FEED / DAY) - LEFT, 2.4, facecolor=INK, linewidth=0, zorder=6))
    label(ax, LEFT + 2, base + 9, t["feed"], SMALL, INK)
    base = BASE["reactive"]
    label(ax, px(1.86), base + 23, t["ref"], SMALL, INK)
    ax.plot([px(1.45), px(1.81)], [base + 23] * 2, color=INK, linewidth=0.5, zorder=5)
    fs.save(fig, "transport-breakthrough-and-budget", lang, fs.GUIDE)


for lang in LABELS:
    draw(lang)
for case, run in CASES.items():
    print(f"{case:16} out {run['out']:.4f}  lost {run['lost']:.4f}  kept {run['kept']:.5f}  after day 4 {run['late']:.3f} %")
