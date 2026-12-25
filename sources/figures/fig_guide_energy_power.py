"""
Modeling volume: gross conversion, its signed net and dissipated power (calculated, synthetic).

The saved forward run with 100 s steps, 0 to 80000 s. Top: conversion added up
separately in each direction; the shaded gap is the signed net. Bottom: power
at the end of every saved interval, so the curve starts at 100 s. No model is
run here.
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
        gross="Converted since the start, mmol", power="Dissipated power, mW", x="hours since the start",
        plus="gross forward, from A to B", minus="gross reverse, from B to A", net="net = forward − reverse",
        first="{} mW at 100 s, the end of the first saved interval"),
    "ru": dict(
        gross="Превращено с начала расчёта, mmol", power="Мощность диссипации, mW", x="часы от начала расчёта",
        plus="валовое прямое, из A в B", minus="валовое обратное, из B в A", net="чистое = прямое − обратное",
        first="{} mW на 100 s, в конце первого сохранённого интервала"),
}

ARCHIVE = fs.ROOT / "courses/energy-constraints/model/saved-results.zip"
A, A_TEXT, B, B_TEXT = "#3F6C8F", "#2F5674", "#B0743A", "#85531F"      # each direction in the colour it uses up
ENERGY, ENERGY_TEXT = "#7A4E6D", "#683F5C"
HEIGHT, HOUR = 296, 3600.0
X0, X1, SPAN = 24, 338, 80000 / HOUR
N0, N1 = 126, 210                                # points at 0 and 1 mmol
P0, P4 = 32, 92                                 # points at 0 and 0.4 mW


def saved():
    with zipfile.ZipFile(ARCHIVE) as z, z.open("results-r2/step-ledger.csv") as f:
        rows = [r for r in csv.DictReader(io.TextIOWrapper(f)) if r["run_id"] == "forward:100s"]
    t, plus, minus, net, power = np.array([[float(r[k]) for k in ("time_s", "Xi_plus", "Xi_minus", "xi_net", "P_diss")]
                                           for r in rows]).T
    assert np.array_equal(t, np.arange(0, 80001, 100)) and np.allclose(plus - minus, net) and plus[0] == minus[0] == 0
    return t / HOUR, 1000 * plus, 1000 * minus, 1000 * net, 1000 * power


TIME, PLUS, MINUS, NET, POWER = saved()


def tx(hours):
    return X0 + (X1 - X0) * np.asarray(hours) / SPAN


def ny(mmol):
    return N0 + (N1 - N0) * np.asarray(mmol)


def py(milliwatt):
    return P0 + (P4 - P0) * np.asarray(milliwatt) / 0.4


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    label(ax, X0, HEIGHT - 9, t["gross"], BODY + 0.4, INK, weight="bold")
    label(ax, X0, py(0.4) + 15, t["power"], BODY + 0.4, INK, weight="bold")
    for y, values, top in ((ny, (0, 0.5, 1, 1.5), 1.78), (py, (0, 0.2, 0.4), 0.4)):
        for hour in range(0, 21, 5):
            ax.plot([tx(hour)] * 2, [y(0), y(top)], color=mix(HAIR, amount=0.45), linewidth=0.5, zorder=1)
            if y is py:
                label(ax, tx(hour), y(0) - 8, str(hour), BODY, SOFT, ha="center")
        for value in values:
            ax.plot([X0, X1], [y(value)] * 2, color=mix(HAIR, amount=0.3) if value else SOFT,
                    linewidth=0.5 if value else 0.6, zorder=1)
            label(ax, X0 - 5, y(value), format(value, "g"), BODY, SOFT, ha="right")
    label(ax, (X0 + X1) / 2, 9, t["x"], BODY, INK, ha="center")

    # top: two totals that only grow, and a gap that levels off
    ax.fill_between(tx(TIME), ny(MINUS), ny(PLUS), color=mix(INK, amount=0.90), linewidth=0, zorder=2)
    ax.plot(tx(TIME), ny(PLUS), color=A, linewidth=1.8, solid_capstyle="butt", zorder=5)
    ax.plot(tx(TIME), ny(MINUS), color=B, linewidth=1.8, solid_capstyle="butt", zorder=5)
    for total, hour, away, words, ink in ((PLUS, 9.6, 9, t["plus"], A_TEXT), (MINUS, 15.5, -10, t["minus"], B_TEXT)):
        near = np.interp([hour - 2.5, hour, hour + 2.5], TIME, total)
        slope = np.degrees(np.arctan2(ny(near[2]) - ny(near[0]), tx(5) - tx(0)))
        label(ax, tx(hour), ny(near[1]) + away, words, BODY, ink, weight="bold", ha="center", rotation=slope,
              rotation_mode="anchor")
    for hour in (2, 5, 10, 20):
        i = np.searchsorted(TIME, hour)
        assert np.isclose(TIME[i], hour)
        low, high = ny(MINUS[i]) + 1.5, ny(PLUS[i]) - 1.5
        for a, b in ((low, high), (high, low)):
            fs.arrow(ax, (tx(hour), (a + b) / 2), (tx(hour), b), INK, width=0.7, head=4)
        label(ax, tx(hour) + 4, (low + high) / 2, format(NET[i], ".3f"), BODY, INK, weight="bold")
    label(ax, tx(15.8), (ny(np.interp(15.8, TIME, MINUS)) + ny(np.interp(15.8, TIME, PLUS))) / 2, t["net"], SMALL, INK,
          ha="center")

    # bottom: the first saved interval ends at 100 s; the state at t = 0 belongs to no interval
    ax.plot(tx(TIME[1:]), py(POWER[1:]), color=ENERGY, linewidth=1.8, zorder=5)
    ax.scatter([tx(TIME[1])], [py(POWER[1])], s=15, facecolor=ENERGY, edgecolor="white", linewidth=0.5, zorder=6)
    ax.plot([tx(TIME[1]) + 4, tx(1.5)], [py(POWER[1])] * 2, color=ENERGY_TEXT, linewidth=0.6, zorder=6)
    label(ax, tx(1.65), py(POWER[1]), t["first"].format(format(POWER[1], ".3f")), SMALL, ENERGY_TEXT, halo="white")
    fs.save(fig, "energy-gross-net-and-power", lang, fs.GUIDE)


for lang in LABELS:
    draw(lang)
print(f"end: forward {PLUS[-1]:.3f}, reverse {MINUS[-1]:.3f}, net {NET[-1]:.3f} mmol; power at 100 s {POWER[1]:.4f} mW")
