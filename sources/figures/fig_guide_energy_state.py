"""
Modeling volume: reversible conversion A <-> B and its available energy (calculated, synthetic).

The saved forward run with 100 s steps, 0 to 80000 s. Top: concentrations of A
and B. Bottom: Gibbs availability still left; the band above the curve, up to
the initial value, is the part already dissipated. Dashes are the independent
references saved on 401 common snapshots. No model is run here.
"""

import csv
import io
import zipfile

import numpy as np

import figstyle as fs
from figstyle import BODY, HAIR, INK, SMALL, SOFT, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        state="Concentration, mol/m", energy="Available Gibbs energy, J", x="hours since the start",
        total="A + B = 1 throughout", ref="dashes: independent references",
        left="still available", used="already dissipated", start="at the start: {} J"),
    "ru": dict(
        state="Концентрация, mol/m", energy="Доступная энергия Гиббса, J", x="часы от начала расчёта",
        total="A + B = 1 всё время", ref="штрихи: независимые эталоны",
        left="ещё доступно", used="уже рассеяно", start="в начале: {} J"),
}

ARCHIVE = fs.ROOT / "courses/energy-constraints/model/saved-results.zip"
A, A_TEXT, B, B_TEXT = "#3F6C8F", "#2F5674", "#B0743A", "#85531F"
ENERGY, ENERGY_TEXT = "#7A4E6D", "#683F5C"
HEIGHT, HOUR = 288, 3600.0
X0, X1, SPAN = 24, 338, 80000 / HOUR
C0, C1 = 172, 264                                # points at 0 and 1 mol/m3
E0, E2 = 32, 128                                 # points at 0 and 2 J


def saved():
    with zipfile.ZipFile(ARCHIVE) as z:
        with z.open("results-r2/step-ledger.csv") as f:
            rows = [r for r in csv.DictReader(io.TextIOWrapper(f)) if r["run_id"] == "forward:100s"]
        with z.open("results-r2/comparison.csv") as f:
            pairs = [r for r in csv.DictReader(io.TextIOWrapper(f))
                     if r["run_id"] == "forward:100s" and r["support_id"] == "snapshots-401"]
    t, a, b, g, d = np.array([[float(r[k]) for k in ("time_s", "c_A", "c_B", "G_ex", "D_state")] for r in rows]).T
    assert np.array_equal(t, np.arange(0, 80001, 100)) and np.allclose(a + b, 1) and np.allclose(g + d, g[0])
    reference = {}
    for name, own in (("c_A", a), ("c_B", b), ("G_ex", g)):
        when, value = np.array([[float(r["time_s"]), float(r["reference_value"])] for r in pairs if r["quantity"] == name]).T
        assert len(when) == 401
        reference[name] = when / HOUR, value
        print(f"{name}: largest gap to the reference {np.max(np.abs(own[np.searchsorted(t, when)] - value)):.5f}")
    return dict(t=t / HOUR, c_A=a, c_B=b, G_ex=g, ref=reference)


RUN = saved()


def tx(hours):
    return X0 + (X1 - X0) * np.asarray(hours) / SPAN


def cy(c):
    return C0 + (C1 - C0) * np.asarray(c)


def ey(joule):
    return E0 + (E2 - E0) * np.asarray(joule) / 2


def curve(ax, name, y, color):
    """The saved run as a broad pale line, its reference as dark dashes on top."""
    ax.plot(tx(RUN["t"]), y(RUN[name]), color=mix(color, amount=0.42), linewidth=3.2, solid_capstyle="butt", zorder=4)
    when, value = RUN["ref"][name]
    ax.plot(tx(when), y(value), color=mix(color, "#000000", 0.35), linewidth=0.9, linestyle=(0, (3, 2)), zorder=5)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    title = label(ax, X0, HEIGHT - 9, t["state"], BODY + 0.4, INK, weight="bold")
    label(ax, X0 + fs.width_of(title) + 0.4, HEIGHT - 6, "3", fs.SMALLEST, INK, weight="bold")
    label(ax, X0, ey(2) + 25, t["energy"], BODY + 0.4, INK, weight="bold")

    for y, values, top in ((cy, (0, 0.5, 1), 1), (ey, (0, 1, 2), 2)):
        for hour in range(0, 21, 5):
            ax.plot([tx(hour)] * 2, [y(0), y(top)], color=mix(HAIR, amount=0.45), linewidth=0.5, zorder=1)
            if y is ey:
                label(ax, tx(hour), y(0) - 8, str(hour), BODY, SOFT, ha="center")
        for value in values:
            ax.plot([X0, X1], [y(value)] * 2, color=mix(HAIR, amount=0.3) if value else SOFT,
                    linewidth=0.5 if value else 0.6, zorder=1)
            label(ax, X0 - 5, y(value), format(value, "g"), BODY, SOFT, ha="right")
    label(ax, (X0 + X1) / 2, 9, t["x"], BODY, INK, ha="center")

    # top: A turns into B
    curve(ax, "c_A", cy, A)
    curve(ax, "c_B", cy, B)
    label(ax, tx(13), cy(0.8) - 11, "B", BODY + 2, B_TEXT, weight="bold", ha="center")
    label(ax, tx(13), cy(0.2) + 12, "A", BODY + 2, A_TEXT, weight="bold", ha="center")
    label(ax, X1 - 2, cy(0.5) + 7, t["total"], SMALL, SOFT, ha="right")
    label(ax, X1 - 2, cy(0) + 8, t["ref"], SMALL, INK, ha="right")

    # bottom: one falling curve; what is above it, up to the start, is already dissipated
    g, first = RUN["G_ex"], RUN["G_ex"][0]
    ax.fill_between(tx(RUN["t"]), ey(g), ey(first), color=mix(ENERGY, amount=0.88), linewidth=0, zorder=0.5)
    ax.fill_between(tx(RUN["t"]), ey(0), ey(g), color=mix(ENERGY, amount=0.55), linewidth=0, zorder=2)
    curve(ax, "G_ex", ey, ENERGY)
    ax.plot([X0, X1], [ey(first)] * 2, color=ENERGY, linewidth=0.8, zorder=3)
    label(ax, X1, ey(first) + 7, t["start"].format(format(first, ".2f")), SMALL, ENERGY_TEXT, ha="right")
    for hour in (1, 3, 10):
        now = g[np.searchsorted(RUN["t"], hour)]
        assert np.isclose(RUN["t"][np.searchsorted(RUN["t"], hour)], hour)
        fs.arrow(ax, (tx(hour), ey(first)), (tx(hour), ey(now) + 3), ENERGY_TEXT, width=0.8, head=5)
        label(ax, tx(hour), ey(first) + 7, format(100 * (1 - now / first), ".1f") + "%", BODY, ENERGY_TEXT, weight="bold",
              ha="center")
    label(ax, tx(10.7), ey(1.0) + 7, t["used"], BODY + 0.4, ENERGY_TEXT, weight="bold")
    label(ax, tx(4.1), ey(0.70), t["left"], BODY + 0.4, ENERGY_TEXT, weight="bold")
    ax.plot([tx(4.5), tx(3.75)], [ey(0.70) - 6, ey(0.09)], color=ENERGY_TEXT, linewidth=0.6, zorder=6)
    fs.save(fig, "energy-state-and-availability", lang, fs.GUIDE)


for lang in LABELS:
    draw(lang)
