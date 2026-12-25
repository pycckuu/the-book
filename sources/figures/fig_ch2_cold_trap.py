"""
Chapter 2: an effective cold trap beside a weak one (schematic).

Both columns share the same water, sky and light; only the cold layer differs.
The width of the pale stream says "more" or "less", not how much. Neither
column is a particular planet or a particular time.
"""

import numpy as np
from matplotlib.patches import Circle, PathPatch, Polygon

import figstyle as fs
from figstyle import INK, SMALL, SOFT, WIDTH, label, mix

# all words in the figure, one dictionary per language; pairs are (effective, weak)
LABELS = {
    "en": dict(
        trap=("effective\ncold trap", "weak\ncold trap"),
        does=("most vapor\ncondenses", "much vapor\npasses through"),
        back=("water\nreturns", "less\nreturns"), vapor="water\nvapor rises", water="liquid water",
        light="light splits\nwater", escape="hydrogen\ncan escape",
        upper="upper atmosphere", lower="lower atmosphere"),
    "ru": dict(
        trap=("эффективная\nхолодная ловушка", "слабая\nхолодная ловушка"),
        does=("большая часть пара\nконденсируется", "много пара\nпроходит выше"),
        back=("вода\nвозвращается", "возвращается\nменьше"), vapor="водяной пар\nподнимается", water="жидкая вода",
        light="свет расщепляет\nводу", escape="водород может\nуйти в космос",
        upper="верхняя атмосфера", lower="нижняя атмосфера"),
}

HEIGHT = 276
PANEL = 171                                     # width of one column; the gap is 8
SEA, BASE, TOP, END = 27, 114, 168, 216         # water, cold layer, end of the vapour stream
STREAM, HALF = 48, 29                           # centre and half-width of the rising vapour
WATER, LIGHT = "#3F6C8F", "#D9A21B"


def ease(u):
    u = np.clip(u, 0, 1)
    return u * u * (3 - 2 * u)


def grade(ax, x0, y0, y1, stops, z):
    """A vertical wash of colour through the stops (height, colour)."""
    y = np.linspace(y0, y1, 300)
    rgb = np.array([mix(c, amount=0) for _, c in stops])
    wash = np.stack([np.interp(y, [s[0] for s in stops], rgb[:, k]) for k in range(3)], -1)[:, None]
    ax.imshow(wash, extent=(x0, x0 + PANEL, y0, y1), origin="lower", aspect="auto", zorder=z)


def hydrogen(ax, x, y, r=1.9, z=12):
    ax.add_patch(Circle((x, y), r, facecolor="white", edgecolor=INK, linewidth=0.7, zorder=z))


def water(ax, x, y, turn, z=11):
    """One water molecule: an oxygen atom with two hydrogens."""
    for a in (turn - 0.91, turn + 0.91):
        hydrogen(ax, x + 3.4 * np.cos(a), y + 3.4 * np.sin(a), z=z)
    ax.add_patch(Circle((x, y), 2.9, facecolor=WATER, edgecolor=mix(WATER, "#000000", 0.35), linewidth=0.6, zorder=z + 0.1))


def drop(ax, x, y, s=1.0):
    shape = np.array([(0, 4.2), (1.7, 0.6), (1.5, -1.2), (0, -2.2), (-1.5, -1.2), (-1.7, 0.6)]) * s + (x, y)
    ax.add_patch(PathPatch(fs.smooth(shape, closed=True), facecolor=mix(WATER, amount=0.25), linewidth=0, zorder=9))


def flake(ax, x, y, r=2.6):
    for a in np.pi * np.arange(3) / 3 + np.pi / 6:
        ax.plot([x - r * np.cos(a), x + r * np.cos(a)], [y - r * np.sin(a), y + r * np.sin(a)],
                color=mix(WATER, amount=0.2), linewidth=0.7, solid_capstyle="round", zorder=9)


def cloud(ax, puffs, z):
    for color, dy in ((mix(WATER, amount=0.66), -1.6), ("#F4F8FB", 0)):
        for x, y, r in puffs:
            ax.add_patch(Circle((x, y + dy), r, facecolor=color, linewidth=0, zorder=z))
        z += 0.1


def shaft(ax, x, start, tip, width, color, z=9):
    """A vertical arrow; its width says more or less."""
    way, half, wing, head = np.sign(tip - start), width / 2, 2.2 + width, 5.5 + 1.5 * width
    ax.add_patch(Polygon([(x - half, start), (x - half, tip - way * head * 0.8), (x - wing, tip - way * head), (x, tip),
                          (x + wing, tip - way * head), (x + half, tip - way * head * 0.8), (x + half, start)],
                         closed=True, facecolor=color, linewidth=0, zorder=z))


def wave(ax, start, end, swing=2.6, turns=6):
    """A ray of light: a wavy line with a plain arrowhead."""
    a, b = np.array(start, float), np.array(end, float)
    along = (b - a) / np.hypot(*(b - a))
    side = np.array([-along[1], along[0]])
    t = np.linspace(0, 1, 260)[:, None]
    line = a + t * (b - 6 * along - a) + side * swing * np.sin(2 * np.pi * turns * t) * np.minimum(1, 8 * (1 - t))
    ax.plot(*line.T, color=LIGHT, linewidth=1.3, zorder=10, solid_capstyle="round")
    ax.add_patch(Polygon([b, b - 6.5 * along + 2.7 * side, b - 6.5 * along - 2.7 * side], closed=True, facecolor=LIGHT,
                         linewidth=0, zorder=10))


def column(ax, x0, weak, t, seed):
    """One atmosphere; x0 is its left edge."""
    rng = np.random.default_rng(seed)
    through = 20.0 if weak else 4.2             # half-width of the stream above the cold layer
    grade(ax, x0, 0, HEIGHT, ((0, "#EAF2F5"), (BASE, "#DCEAF1"), (TOP, "#D9DFEC"), (228, "#C9CCE0"), (HEIGHT, "#B9BCD6")), 0)
    grade(ax, x0, 0, SEA, ((0, "#86AEC8"), (SEA, "#A9CADC")), 6)
    layer = "#FAE8D2" if weak else "#C3E2F3"
    y = np.linspace(BASE - 8, TOP + 8, 200)
    rgba = np.zeros((200, 1, 4))
    rgba[..., :3] = mix(layer, amount=0)
    rgba[:, 0, 3] = 0.95 * ease((y - y[0]) / 14) * ease((y[-1] - y) / 14)
    ax.imshow(rgba, extent=(x0, x0 + PANEL, y[0], y[-1]), origin="lower", aspect="auto", zorder=1)

    # the vapour stream narrows where it condenses and fades where light splits it
    y = np.linspace(SEA, END + 14, 400)
    half = HALF + (through - HALF) * ease((y - BASE + 4) / 46)
    u = np.linspace(-1, 1, 160) * (HALF + 2)
    veil = np.zeros((len(y), len(u), 4))
    veil[..., :3] = mix(WATER, amount=0.36)
    veil[..., 3] = 0.55 * ease((half[:, None] - np.abs(u) + 1.5) / 3) * ease((END + 14 - y) / 26)[:, None]
    ax.imshow(veil, extent=(x0 + STREAM + u[0], x0 + STREAM + u[-1], y[0], y[-1]), origin="lower", aspect="auto", zorder=3)

    def clear(px, py):
        inside = abs(px) < np.interp(py, y, half) - 4.8
        return inside and not (abs(px) < 30 and 50 < py < 76) and not (abs(px) < 8 and 70 < py < 104) and (
            weak or px < 11 or py < 92)

    if weak:
        spots = fs.scatter_points(rng, (-HALF, HALF, SEA + 8, END - 6), 12.2, clear)
    else:
        low = fs.scatter_points(rng, (-HALF, HALF, SEA + 8, BASE + 16), 12.2, clear)
        spots = np.vstack([low, [(0.3, 158), (-0.3, 192)]])
    for px, py in spots:
        water(ax, x0 + STREAM + px, py, rng.uniform(0, 2 * np.pi))
    shaft(ax, x0 + STREAM, 76, 97, 1.8, mix(WATER, "#000000", 0.25), z=12)
    label(ax, x0 + STREAM, 63, t["vapor"], SMALL, mix(WATER, "#000000", 0.45), ha="center", weight="bold")

    # condensation and return
    if weak:
        cloud(ax, [(x0 + a, b, r) for a, b, r in ((86, 110, 5), (94, 113, 7), (103, 110.5, 5.5))], 7)
        fall, thick = [(92, 94), (100, 79), (91, 63), (101, 47)], 1.1
    else:
        cloud(ax, [(x0 + a, b, r) for a, b, r in ((66, 109, 6), (76, 113, 9), (89, 115, 11), (103, 114, 10), (117, 112, 9),
                                                  (130, 109, 6.5), (97, 108, 9), (110, 108, 8))], 7)
        fall, thick = [(80, 92), (89, 85), (99, 93), (81, 73), (92, 67), (101, 75), (84, 54), (95, 50), (102, 58),
                       (82, 38), (91, 35), (101, 40)], 2.6
    for k, (a, b) in enumerate(fall):
        (flake if b > 78 else drop)(ax, x0 + a, b)
    shaft(ax, x0 + 113, 92, SEA + 3, thick, WATER)
    side = 0 if weak else 1
    label(ax, x0 + 121, 58, t["back"][side ^ 1], SMALL, mix(WATER, "#000000", 0.45))
    label(ax, x0 + 85, 155, t["trap"][side ^ 1], fs.BODY, "#8A4B12" if weak else "#1F557A", weight="bold")
    label(ax, x0 + 85, 134, t["does"][side ^ 1], SMALL, INK)
    label(ax, x0 + PANEL / 2, 11, t["water"], SMALL, "#1B3B50", ha="center")

    # the same light in both columns
    for k in range(3):
        wave(ax, (x0 + 167, 238 - 13 * k), (x0 + 78, 222 - 13 * k))
    label(ax, x0 + 98, 183, t["light"], SMALL, "#6B4E00")

    # hydrogen released and leaving
    free = ((-12, 224), (5, 219), (-5, 236), (12, 233), (-14, 249), (10, 247), (-9, 262), (12, 263)) if weak else ((-6, 226),
                                                                                                          (7, 247))
    for a, b in free:
        hydrogen(ax, x0 + STREAM + a, b, 2.3)
    shaft(ax, x0 + STREAM, 212 if weak else 218, HEIGHT - 5, 2.6 if weak else 1.0, INK)
    label(ax, x0 + STREAM + 22, 259, t["escape"], SMALL, INK)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    column(ax, 0, False, t, 5)
    column(ax, WIDTH - PANEL, True, t, 11)
    label(ax, 9, (SEA + BASE) / 2, t["lower"], SMALL, SOFT, ha="center", rotation=90)
    label(ax, 9, 207, t["upper"], SMALL, SOFT, ha="center", rotation=90)
    fs.save(fig, "ch2_cold_trap", lang)


for lang in LABELS:
    draw(lang)
