"""
Modeling volume: a saturating rate and the depletion it causes (calculated, synthetic).

Top: the two laws q/qmax = s/(1+s) and q/qmax = s, with s = S/K, evaluated as
smooth curves; the saved grid points lie on them. The saved point s = 0, q = 0
has no place on a logarithmic axis. Bottom: the saved low and high runs, each
divided by its own start and its own time window, with the independent
references. No model is run here.
"""

import csv
import io
import zipfile

import numpy as np
from matplotlib.patches import Rectangle

import figstyle as fs
from figstyle import BODY, HAIR, INK, SMALL, SOFT, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        rate="Rate, share of the capacity", x1="substrate S as a multiple of K (logarithmic axis)",
        law="saturation law", linear="low-substrate\napproximation", limit="capacity limit", half="S = K: half the capacity",
        near_line="approximation\nwithin 5%", near_limit="capacity limit\nwithin 5%",
        left="Substrate left, share of the start", x2="time within each run's own window, t/T",
        high="high start, S/K = 100", low="low start, S/K = 0.01", window="window T = {} {}",
        ref="dashes: independent references", end="about 1% left", hour="h", day="days"),
    "ru": dict(
        rate="Скорость, доля предельной", x1="субстрат S в единицах K (логарифмическая ось)",
        law="закон насыщения", linear="приближение\nмалых S", limit="предельная скорость",
        half="S = K: половина предела",
        near_line="приближение:\nошибка до 5%", near_limit="предел:\nошибка до 5%",
        left="Остаток субстрата, доля начального", x2="время в долях собственного окна расчёта, t/T",
        high="высокий старт, S/K = 100", low="низкий старт, S/K = 0.01", window="окно T = {} {}",
        ref="штрихи: независимые эталоны", end="осталось около 1%", hour="h", day="сут"),
}

MODEL = fs.ROOT / "courses/saturation-kinetics/model"
COOL, COOL_TEXT, WARM, WARM_TEXT = "#3F6C8F", "#2F5674", "#B0743A", "#85531F"
HEIGHT = 300
X0, X1 = 24, 331
RATE0, RATE1, RATE_TOP = 196, 272, 1.12          # points at rate 0 and 1; top of the axis
LEFT0, LEFT1 = 57, 141                           # points at share 0 and 1
S0, S1 = 0.0075, 135                             # logarithmic axis


def rate_table():
    with open(MODEL / "results/rate-curve.csv") as f:
        s, q, line = np.array([[float(r["S_over_K"]), float(r["q_over_qmax"]), float(r["q_linear_mol_m3_s"]) / 1e-5]
                               for r in csv.DictReader(f)]).T
    assert np.allclose(q, s / (1 + s)) and np.allclose(line, s) and s[0] == q[0] == 0
    return s[1:], q[1:], line[1:]


def run(name):
    """Time as t/T, saved and reference concentration as shares of the start, and T in seconds."""
    with zipfile.ZipFile(MODEL / "saved-results.zip") as z, z.open(f"results/{name}-snapshots.csv") as f:
        t, s, ref = np.array([[float(r[k]) for k in ("time_s", "S_numerical_mol_m3", "S_reference_mol_m3")]
                              for r in csv.DictReader(io.TextIOWrapper(f))]).T
    assert len(t) == 401 and np.isclose(ref[-1] / ref[0], 0.01) and np.max(np.abs(s - ref)) / s[0] < 0.005
    return dict(t=t / t[-1], s=s / s[0], ref=ref / ref[0], window=t[-1])


GRID = rate_table()
RUNS = {name: run(name) for name in ("low", "high")}


def lx(s):
    return X0 + (X1 - X0) * np.log(np.asarray(s) / S0) / np.log(S1 / S0)


def tx(t):
    return X0 + (X1 - X0) * np.asarray(t)


def ry(q):
    return RATE0 + (RATE1 - RATE0) * np.asarray(q)


def ly(share):
    return LEFT0 + (LEFT1 - LEFT0) * np.asarray(share)


def ruled(ax, y, first=False):
    ax.plot([X0, X1], [y, y], color=SOFT if first else mix(HAIR, amount=0.3), linewidth=0.6 if first else 0.5, zorder=1)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)

    # top: the laws and the saved points
    label(ax, X0, HEIGHT - 9, t["rate"], BODY + 0.4, INK, weight="bold")
    for q in (0, 0.5, 1):
        ruled(ax, ry(q), q == 0)
        label(ax, X0 - 5, ry(q), format(q, "g"), BODY, SOFT, ha="right")
    for s in (0.01, 0.1, 1, 10, 100):
        ax.plot([lx(s)] * 2, [RATE0, ry(RATE_TOP)], color=mix(HAIR, amount=0.45), linewidth=0.5, zorder=1)
        label(ax, lx(s), RATE0 - 8, format(s, "g"), BODY, SOFT, ha="center")
    label(ax, (X0 + X1) / 2, RATE0 - 21, t["x1"], BODY, INK, ha="center")
    for a, b, words in ((S0, 0.05, t["near_line"]), (20, S1, t["near_limit"])):
        ax.add_patch(Rectangle((lx(a), RATE0), lx(b) - lx(a), ry(RATE_TOP) - RATE0, linewidth=0, zorder=0.5,
                               facecolor=mix(COOL, amount=0.90)))
        label(ax, (lx(a) + lx(b)) / 2, ry(0.26), words, SMALL, SOFT, ha="center")
    s = np.geomspace(S0, S1, 600)
    ax.plot(lx(s), ry(s / (1 + s)), color=COOL, linewidth=1.8, solid_capstyle="butt", zorder=5)
    line = np.geomspace(S0, RATE_TOP, 400)
    ax.plot(lx(line), ry(line), color=INK, linewidth=0.9, linestyle=(0, (3, 2)), zorder=6)
    ax.plot([X0, X1], [ry(1)] * 2, color=INK, linewidth=0.9, linestyle=(0, (1, 1.8)), zorder=4)
    grid, law, linear = GRID
    on = linear <= 1
    ax.scatter(lx(grid[on]), ry(linear[on]), s=9, facecolor="white", edgecolor=INK, linewidth=0.7, zorder=7)
    ax.scatter(lx(grid), ry(law), s=13, facecolor=COOL, edgecolor="white", linewidth=0.5, zorder=8)
    label(ax, lx(3.6), ry(0.66), t["law"], BODY, COOL_TEXT, weight="bold")
    label(ax, lx(0.60) - 6, ry(0.78), t["linear"], BODY, INK, ha="right")
    label(ax, lx(1.5), ry(1) + 5.5, t["limit"], BODY, INK)
    label(ax, lx(1.12), ry(0.5) - 8, t["half"], SMALL, INK)

    # bottom: two runs, two clocks
    label(ax, X0, LEFT1 + 13, t["left"], BODY + 0.4, INK, weight="bold")
    for share in (0, 0.5, 1):
        ruled(ax, ly(share), share == 0)
        label(ax, X0 - 5, ly(share), format(share, "g"), BODY, SOFT, ha="right")
    clocks = (("low", COOL, COOL_TEXT, 3600, t["hour"]), ("high", WARM, WARM_TEXT, 86400, t["day"]))
    for part in (0, 0.25, 0.5, 0.75, 1):
        ax.plot([tx(part)] * 2, [LEFT0, LEFT1], color=mix(HAIR, amount=0.45), linewidth=0.5, zorder=1)
        label(ax, tx(part), LEFT0 - 8, format(part, "g"), BODY, SOFT, ha="center")
        for row, (name, _, ink, unit, word) in enumerate(clocks):
            clock = part * RUNS[name]["window"] / unit
            value = f"{clock:.{1 if clock >= 10 else 2}f}" if part else "0"
            label(ax, tx(part), LEFT0 - 19 - 11 * row, f"{value} {word}" if part else value, BODY, ink, ha="center")
    label(ax, (X0 + X1) / 2, LEFT0 - 45, t["x2"], BODY, INK, ha="center")
    for name, color, ink, unit, word in clocks:
        r = RUNS[name]
        ax.plot(tx(r["t"]), ly(r["s"]), color=mix(color, amount=0.42), linewidth=3.2, solid_capstyle="butt", zorder=4)
        ax.plot(tx(r["t"]), ly(r["ref"]), color=mix(color, "#000000", 0.35), linewidth=0.9, linestyle=(0, (3, 2)), zorder=5)
        x, y = (tx(0.50), ly(0.80)) if name == "high" else (tx(0.018), ly(0.185))
        label(ax, x, y, t[name], BODY, ink, weight="bold")
        label(ax, x, y - 10, t["window"].format(format(r["window"] / unit, ".1f"), word), SMALL, ink)
    label(ax, X1 - 2, ly(1) - 6.5, t["ref"], SMALL, INK, ha="right")
    label(ax, X1 - 2, ly(0.25), t["end"], SMALL, INK, ha="right")
    fs.save(fig, "saturation-rate-and-depletion", lang, fs.GUIDE)


for lang in LABELS:
    draw(lang)
for name, r in RUNS.items():
    print(f"{name:5} T = {r['window']:.0f} s, last share {r['s'][-1]:.5f}, largest gap to reference {np.max(np.abs(r['s'] - r['ref'])):.2e}")
