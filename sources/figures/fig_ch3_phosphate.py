"""
Chapter 3: phosphate and salt in Last Chance Lake, all water samples of Haas et al. 2024
(data/ch3_lake_phosphate.csv). Typical natural water (about 1e-6 M) and the range used in
phosphorylation experiments (0.1 to 1 M) are from the introduction of the same paper.
"""

import numpy as np

import figstyle as fs
from ch3_plate import (BLUE, BODY, GOLD, HAIR, HEAD, INK, SEA, SOFT, WATER, center, curve, dot, label, line, mix,
                       render, route, shape, table, wash)

LEFT, RIGHT, LOW, HIGH = 46, 342, 34, 178        # plot frame, pt
SEAWATER = 35                                    # g/L


def x(salt):
    return LEFT + (np.log10(salt) - np.log10(0.4)) * (RIGHT - LEFT) / (np.log10(800) - np.log10(0.4))


def y(phosphate):
    return LOW + 4 + (np.log10(phosphate) + 3.3) * (HIGH - LOW - 4) / 6.3


def shore(ax, ru, base):
    say = (lambda en, r: r) if ru else (lambda en, r: en)
    wash(ax, 0, base, 350, base + 74, ["#FFF0D7", "#F3F8FC", "#FFFFFF"])
    up = lambda points: [(a, b + base) for a, b in points]
    shape(ax, up([(0, 0), (0, 49), (18, 52), (38, 40), (55, 43), (90, 23), (128, 19), (174, 13), (275, 10),
                  (325, 29), (350, 36), (350, 0)]), "#C09870", z=2)
    shape(ax, up([(0, 0), (0, 19), (68, 16), (171, 6), (266, 3), (325, 17), (350, 19), (350, 0)]), "#957357", z=3)
    shape(ax, up([(93, 23), (310, 23), (275, 10), (181, 10)]), mix(SEA, amount=0.27), z=5)
    line(ax, up([(94, 23), (309, 23)]), WATER, 0.7, z=6)
    for j, (color, width) in enumerate((("#336387", 3), ("#B1D7E8", 2))):
        curve(ax, up([(0, 27 + j), (30, 31 + j), (48, 27 + j), (64, 30 + j), (81, 25 + j), (99, 22 + j),
                      (132, 21 + j)]), color, width, 7 + j)
    for i in range(42):
        dot(ax, 177 + 2.35 * i, base + 9.7 + 1.24 * np.sin(i * 2.4), 0.95, "#FDF0D1", "#795338", 0.24)
    for c in (177, 194, 211):
        route(ax, up([(c, 27), (c - 2, 34), (c + 1, 41), (c, 47)]), WATER, width=0.8, head=4)
    center(ax, 190, base + 58, say("water evaporates", "вода испаряется"), BODY, BLUE, True)
    center(ax, 70, base + 60, say("spring water", "вода из родников"), BODY, INK, True)
    line(ax, up([(72, 54), (72, 30)]), INK, z=11)
    center(ax, 295, base + 60, say("calcium settles out\nas carbonate", "кальций оседает\nв виде карбоната"), BODY, INK, True)
    line(ax, up([(275, 48), (275, 32), (257, 13)]), INK, z=11)


def draw(ru):
    fig, ax = fs.canvas(262)
    say = (lambda en, r: r) if ru else (lambda en, r: en)
    shore(ax, ru, 188)
    shape(ax, [(LEFT, y(100)), (RIGHT, y(100)), (RIGHT, y(1000)), (LEFT, y(1000))], "#FBEFD1", z=1)
    label(ax, LEFT + 6, (y(100) + y(1000)) / 2, say("used in experiments that attach phosphate: 100 to 1000",
          "столько берут в опытах, где присоединяют фосфат: 100–1000"), BODY, GOLD, weight="bold")
    for power in range(-3, 4):
        value = 10.0 ** power
        line(ax, [(LEFT - 3, y(value)), (LEFT, y(value))], SOFT)
        label(ax, LEFT - 6, y(value), f"{value:g}", BODY, SOFT, ha="right")
        if power not in (-3, 2, 3):
            line(ax, [(LEFT, y(value)), (RIGHT, y(value))], HAIR, 0.4, z=1)
    for salt in (1, 10, 100):
        line(ax, [(x(salt), LOW), (x(salt), LOW - 3)], SOFT)
        center(ax, x(salt), LOW - 11, f"{salt:g}", BODY, SOFT)
    line(ax, [(LEFT, HIGH), (LEFT, LOW), (RIGHT, LOW)], SOFT, 0.7)
    center(ax, (LEFT + RIGHT) / 2, 8, say("salt in the water, grams per liter", "соль в воде, граммов на литр"), BODY, INK)
    label(ax, 9, (LOW + HIGH) / 2, say("phosphate, mM", "фосфат, mM"), BODY, INK, ha="center", rotation=90)
    line(ax, [(LEFT, y(0.001)), (RIGHT, y(0.001))], BLUE, 0.8, (0, (3, 2)), z=2)
    label(ax, RIGHT, y(0.001) + 8, say("most natural waters: about 0.001", "обычная природная вода: около 0.001"), BODY, BLUE, ha="right")
    line(ax, [(x(SEAWATER), LOW), (x(SEAWATER), LOW + 5)], SOFT, 1.2)
    center(ax, x(SEAWATER), LOW - 11, say("sea: 35", "море: 35"), BODY, SOFT)
    rows = sorted((float(r["phosphate_mM"]), float(r["salinity_g_per_L"])) for r in table("ch3_lake_phosphate"))
    for value, salt in rows:
        ends = value in (rows[0][0], rows[-1][0])
        dot(ax, x(salt), y(value), 3.6 if ends else 2.8, BLUE if ends else mix(WATER, amount=0.25), "white", 0.6, z=9)
    low, high = rows[0], rows[-1]
    shape(ax, [(x(low[1]) - 8, y(0.1) - 3), (x(low[1]) + 72, y(0.1) - 3), (x(low[1]) + 72, y(0.1) + 3), (x(low[1]) - 8, y(0.1) + 3)], "white", z=3)
    line(ax, [(x(low[1]), y(low[0]) + 11), (x(low[1]), y(low[0]) + 5)], SOFT, 0.6)
    label(ax, x(low[1]) - 6, y(low[0]) + 24, say("nearly fresh water\nat the shore: 0.0057", "почти пресная вода\nу берега: 0.0057"), BODY, INK, weight="bold")
    label(ax, x(high[1]) - 34, y(high[0]) + 5, say("brine: 37", "рассол: 37"), BODY, INK, weight="bold", ha="right")
    line(ax, [(x(high[1]) - 31, y(high[0]) + 4), (x(high[1]) - 5, y(high[0]) + 1)], SOFT, 0.6)
    return fig


if __name__ == "__main__":
    render("ch3_phosphate", draw)
