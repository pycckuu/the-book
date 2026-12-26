"""
Chapter 1: one reaction in two pores of a rock (schematic).

Temperature, pressure and reactants are the same in both pores. Where water
carries the products away, Q is smaller and the reaction gives more energy.
Dots and arrow lengths show the order only; nothing here is measured, and the
picture says nothing about the rate.
"""

import numpy as np

import figstyle as fs
from ch2_plate import BLUE, WATER, dot, line, shape, wash

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(away="Products wash out", stay="Products build up", low="smaller $Q$", high="larger $Q$",
               more="more energy\nper reaction", less="less energy\nper reaction"),
    "ru": dict(away="Вода уносит продукты", stay="Продукты копятся", low="$Q$ меньше", high="$Q$ больше",
               more="отдача\nбольше", less="отдача\nменьше"),
}

DROP = "#563965"                                # the energy change, same colour in the landscape figure
W, H, BOTTOM = 169, 82, 94                      # one pore: width, height, lower edge
ZERO = 65                                       # height of the line where the energy change is zero

# the two rock faces; the space between them is pore water
ROOF = [(0, 51), (14, 53), (28, 62), (38, 63), (51, 72), (72, 69), (85, 72), (107, 69), (121, 61), (131, 60),
        (148, 50), (169, 53)]
BED = [(0, 33), (17, 30), (32, 21), (44, 20), (56, 13), (78, 16), (93, 10), (107, 12), (121, 20), (135, 23),
       (151, 34), (169, 35)]
FEW = [(34, 45), (72, 59), (91, 29), (108, 42), (132, 32), (155, 46)]
MANY = FEW + [(8, 39), (19, 48), (27, 37), (34, 29), (40, 36), (46, 56), (54, 25), (57, 63), (65, 29), (74, 22),
              (85, 45), (86, 63), (94, 54), (96, 39), (102, 21), (108, 32), (106, 60), (118, 47), (122, 54),
              (122, 28), (136, 47), (148, 39), (164, 41)]
FLOW = [[(3, 43), (19, 44), (42, 54), (61, 60)], [(84, 54), (101, 52), (132, 42), (166, 41)],
        [(24, 35), (53, 26), (76, 26)]]


def rock(ax, x0, rim, top, seed):
    """Facets and short mineral seams, the same in both pores."""
    rng = np.random.default_rng(seed)
    side = 1 if top else -1
    edge = np.array(rim, float) + (x0, BOTTOM)
    wall = edge.copy()
    wall[:, 1] = BOTTOM + (H if top else 0)
    wall[1:-1, 0] += rng.uniform(-5, 5, len(edge) - 2)
    line(ax, edge, "#F6FBFB", 3.2, z=2)
    palette = ["#B39476", "#D5B896", "#CCAB88", "#C29D7C", "#D9C197", "#BD9F83"]
    for i, (a, b) in enumerate(zip(edge, edge[1:])):
        d, c = wall[i:i + 2]
        color = palette[rng.integers(len(palette))]
        shape(ax, [a, b, c, d], color, color, 0.18, 3)
        p, q = a + 0.29 * (d - a), b + 0.17 * (c - b)
        k = 0.42 if (b[1] - a[1]) / (b[0] - a[0]) > -0.12 else 0.12
        tint = fs.mix(color, "#5A4739", 0.33 - k / 2) if top else fs.mix(color, "#FFF2C8", k + 0.16)
        shape(ax, [a, b, q, p], tint, z=4)
        shape(ax, [d, p, p + 0.52 * (q - p)], fs.mix(color, "#775943", 0.15), z=4)
        if i:
            line(ax, [d, a], "#896E55", 0.36, z=5)
        if i in (0, 2, 6, 9, 10):
            line(ax, [p + 0.27 * (d - p), 0.54 * p + 0.46 * q + [0, side * 3], q + 0.38 * (c - q)], "#EBD8BB", 0.77, z=5)
    line(ax, edge, "#735C4B", 0.7, z=6)


def microbe(ax, x, y):
    """The same symbolic cell in each pore."""
    fs.cell(ax, fs.rod(x, y, 37, 15, -0.28, 0.105), "#75ADA5", edge="#29554F")
    shape(ax, fs.rod(x, y, 33.8, 11.9, -0.28, 0.105), "#A4CDC3", "#427F75", 0.53, 9, smooth=True)
    along = np.linspace(-7, 7, 60)
    chain = 1.65 * np.sin(along * 0.79) - 0.28 * along + 0.45
    line(ax, np.c_[x + along, y + chain], "#327168", 1.6, z=10)
    line(ax, np.c_[x + along, y + chain + 0.34], "#FEFFEF", 0.87, z=11)
    for dx, dy in [(-12, 2), (-10, 5), (-8, 1), (-3, 4), (1, -2), (7, 1), (10, -5), (9, -2), (13, -3)]:
        dot(ax, x + dx, y + dy, 0.8, "#3C736D", z=10)


def pore(ax, x, products, flow):
    wash(ax, x, BOTTOM, x + W, BOTTOM + H, ["#C1DAE9", "#E1F1F7", "#B6D2E4"])
    rock(ax, x, ROOF, True, 17)
    rock(ax, x, BED, False, 8)
    microbe(ax, x + 62, BOTTOM + 42)
    for path in flow:
        fs.route(ax, np.array(path) + (x, BOTTOM), WATER, head=5.1, width=1.1, z=11)
    for dx, dy in products:
        dot(ax, x + dx, BOTTOM + dy, 2.45, BLUE, "white", 0.58, z=12)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(BOTTOM + H)
    for x, products, flow, fate, q, gain, stop in ((0, FEW, FLOW, "away", "low", "more", 9),
                                                   (fs.WIDTH - W, MANY, [], "stay", "high", "less", 35)):
        pore(ax, x, products, flow)
        center, middle = x + W / 2, (stop + ZERO) / 2
        fs.label(ax, center, 82, t[fate] + "   ·   " + t[q], 9, BLUE, ha="center", weight="bold")
        line(ax, [(x + 13, ZERO), (x + W - 13, ZERO)], fs.SOFT, 0.78)
        line(ax, [(center - 17, stop), (center + 17, stop)], DROP, 0.93)
        fs.arrow(ax, (center, ZERO), (center, stop + 0.4), DROP, head=7.1, width=1.85)
        fs.label(ax, center - 8, middle, "$ΔG$", 10, DROP, ha="right")
        fs.label(ax, center + 9, middle, t[gain], 8, DROP, weight="bold")
    fs.label(ax, fs.WIDTH / 2, ZERO, "$ΔG = 0$", 9, fs.INK, ha="center")
    fs.save(fig, "ch1_two_pores", lang)


for lang in LABELS:
    draw(lang)
