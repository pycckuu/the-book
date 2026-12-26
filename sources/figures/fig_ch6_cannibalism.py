"""
Chapter 6: cannibalism in Bacillus subtilis (schematic).

One patch of cells at three moments. The same cells keep their places, so the
reader can follow each of them. The depth of colour is the Spo0A response, which
is spread continuously over the patch. Shapes, numbers and distances are symbols.
"""

import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, PathPatch, Polygon

import figstyle as fs
from figstyle import FILL, INK, LOSS, SMALL, SOFT, TEXT, arrow, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        titles=("Varied response", "Toxin and lysis", "Uptake and delay"),
        notes=("one genome, food runs out", "some cells release a toxin", "before commitment to spores"),
        spo="Spo0A response", weak="weak", strong="strong", spread="follow the same cell\nfrom left to right",
        toxin="SDP toxin", maker="toxin producer", immune="immune survivor", killed="susceptible sibling,\nkilled and lysed",
        food="released nutrients", delay="Sporulation can wait.",
        back="If food returns,\ngrowth may resume.", none="If not, spores are\nthe last resort."),
    "ru": dict(
        titles=("Разный ответ", "Токсин и лизис", "Питание и отсрочка"),
        notes=("геном один, пища на исходе", "часть клеток выделяет токсин", "до необратимого перехода"),
        spo="Ответ Spo0A", weak="слабый", strong="сильный", spread="проследите за одной\nклеткой слева направо",
        toxin="токсин SDP", maker="выделяет токсин", immune="клетка с иммунитетом", killed="восприимчивая сестра,\nубита и лизирована",
        food="питательные вещества", delay="Споры можно отложить.",
        back="Если пища вернётся, рост\nможет возобновиться.", none="Если нет, остаётся\nспорообразование."),
}

HEIGHT, BOTTOM = 234, 12                        # page height and the level of its lower edge
SIDE, FOOT = 106, 102                           # patch size and its lower edge
LEFT = (4, 122, 240)
CELL = "#1F6F78"                                # living cells, the teal of the Chapter 3 plate
SOIL = "#F4F0E8"
# position in the patch, direction and Spo0A response of every cell
CELLS = [(18, 88, 0.35, 0.92), (44, 92, -0.25, 0.30), (70, 86, 0.75, 0.62), (92, 92, -0.5, 0.12),
         (32, 68, -0.7, 0.08), (56, 65, 0.15, 0.97), (87, 66, 0.3, 0.78),
         (14, 47, 1.2, 0.55), (40, 43, 0.5, 0.42), (68, 42, -0.55, 0.20), (93, 40, 1.0, 0.88),
         (22, 18, -0.2, 0.83), (50, 17, 0.9, 0.04), (76, 17, -0.15, 0.70)]
KILLED = [i for i, c in enumerate(CELLS) if c[3] < 0.25]          # without enough immunity
MAKERS = [i for i, c in enumerate(CELLS) if c[3] > 0.75]


def shade(response):
    return mix("#E3EFEF", CELL, response)


def bacillus(ax, x, y, a, response, immune=False, maker=False, k=1.0, z=8):
    """A rod whose colour is its response; survivors carry a second outline, toxin producers a mark."""
    if maker:
        ax.add_patch(Circle((x, y), 2.7 * k, facecolor="white", linewidth=0, zorder=z + 1))
        toxin(ax, x, y, 2.0 * k, z + 2)
    if immune:
        ax.add_patch(PathPatch(fs.smooth(fs.rod(x, y, 22.6 * k, 11.2 * k, a), closed=True), facecolor="white",
                               edgecolor=CELL, linewidth=0.8, zorder=z - 0.1))
    ax.add_patch(PathPatch(fs.smooth(fs.rod(x, y, 19 * k, 7.6 * k, a), closed=True), facecolor=shade(response),
                           edgecolor=mix(CELL, "#000000", 0.35), linewidth=0.5, zorder=z))


def lysed(ax, x, y, a, k=1.0, z=8):
    """A burst cell: hatched, its outline open at one end."""
    shape = fs.smooth(fs.rod(x, y, 19 * k, 7.6 * k, a), closed=True)
    ax.add_patch(PathPatch(shape, facecolor=mix(LOSS, amount=0.88), edgecolor=mix(LOSS, amount=0.35), linewidth=0,
                           hatch="//////", zorder=z))
    ax.add_patch(PathPatch(shape, facecolor="none", edgecolor=LOSS, linewidth=0.9, linestyle=(0, (3, 1.6)), zorder=z + 0.1))


def ghost(ax, x, y, a):
    ax.add_patch(PathPatch(fs.smooth(fs.rod(x, y, 19, 7.6, a), closed=True), facecolor="none", edgecolor=mix(LOSS, amount=0.55),
                           linewidth=0.6, linestyle=(0, (2, 2)), zorder=6))


def toxin(ax, x, y, r=1.35, z=10):
    ax.add_patch(Polygon([(x, y + r), (x + r, y), (x, y - r), (x - r, y)], facecolor=LOSS, linewidth=0, zorder=z))


def food(ax, x, y, r=1.15):
    ax.add_patch(Circle((x, y), r, facecolor=mix(FILL["organic"], amount=0.35), edgecolor=TEXT["organic"], linewidth=0.45, zorder=9))


def distance(i, x, y):
    """From a point to the axis of one cell."""
    cx, cy, a, _ = CELLS[i]
    u = np.clip((x - cx) * np.cos(a) + (y - cy) * np.sin(a), -5.8, 5.8)
    return np.hypot(x - cx - u * np.cos(a), y - cy - u * np.sin(a))


def clear(x, y, gap):
    """Is the point inside the patch and at least gap away from every cell axis?"""
    return 4 < x < SIDE - 4 and 4 < y < SIDE - 4 and all(distance(i, x, y) >= gap for i in range(len(CELLS)))


def uptake(i, j):
    """Ends of an arrow from a burst cell to the outline of a survivor."""
    start, stop = np.array(CELLS[i][:2], float), np.array(CELLS[j][:2], float)
    u = (stop - start) / np.hypot(*(stop - start))
    while distance(j, *stop) < 7.6:
        stop = stop - 0.2 * u
    return start + 2 * u, stop


def nearest(i, among):
    return sorted(among, key=lambda j: np.hypot(CELLS[i][0] - CELLS[j][0], CELLS[i][1] - CELLS[j][1]))


def draw(lang):
    t, rng = LABELS[lang], np.random.default_rng(4)
    fig, ax = fs.canvas(HEIGHT, BOTTOM)
    head = FOOT + SIDE
    for n, left in enumerate(LEFT):
        ax.add_patch(FancyBboxPatch((left + 6, FOOT + 6), SIDE - 12, SIDE - 12, boxstyle="round,pad=6,rounding_size=9",
                                    facecolor=SOIL, edgecolor="#CFC6B6", linewidth=0.6, zorder=1))
        label(ax, left + 1, head + 24, str(n + 1), fs.HEAD, CELL, weight="bold", va="baseline")
        label(ax, left + 10, head + 24, t["titles"][n], fs.HEAD, INK, weight="bold", va="baseline")
        label(ax, left + 1, head + 9, t["notes"][n], SMALL, SOFT, va="baseline")
        if n:
            middle = FOOT + SIDE / 2
            ax.add_patch(Polygon([(left - 9, middle + 5), (left - 3, middle), (left - 9, middle - 5)], facecolor=SOFT,
                                 linewidth=0, zorder=5))

    for i, (x, y, a, response) in enumerate(CELLS):
        bacillus(ax, LEFT[0] + x, FOOT + y, a, response)
        for n in (1, 2):
            if i in KILLED:
                (lysed if n == 1 else ghost)(ax, LEFT[n] + x, FOOT + y, a)
            else:
                bacillus(ax, LEFT[n] + x, FOOT + y, a, response, immune=True, maker=i in MAKERS)

    # contents of the burst cells, and their way to the nearest toxin producers
    survivors = [j for j in range(len(CELLS)) if j not in KILLED]
    ways = [uptake(i, j) for i in KILLED for j in nearest(i, MAKERS)[:2] if np.hypot(CELLS[i][0] - CELLS[j][0], CELLS[i][1] - CELLS[j][1]) < 36]
    spilled = []
    for i in KILLED:
        kept = []
        while len(kept) < 8:
            r, way = rng.uniform(5, 17), rng.uniform(0, 2 * np.pi)
            p = np.array([CELLS[i][0] + r * np.cos(way), CELLS[i][1] + r * np.sin(way)])
            path = min(np.hypot(*(a + s * (b - a) - p)) for a, b in ways for s in np.linspace(0, 1, 15))
            if clear(*p, 5.6) and min(distance(j, *p) for j in survivors) > 7.6 and path > 3.6 and all(np.hypot(*(p - q)) > 3.4 for q in spilled + kept):
                kept.append(p)
        spilled += kept
        for n, some in ((1, kept[:5]), (2, kept)):
            for p in some:
                food(ax, LEFT[n] + p[0], FOOT + p[1])
    offset = np.array([LEFT[2], FOOT])
    for start, stop in ways:
        arrow(ax, start + offset, stop + offset, TEXT["organic"], width=1.0, head=5, z=12)

    # toxin spreads from the strong responders; more of it lies near them
    for x, y in fs.scatter_points(rng, (0, SIDE, 0, SIDE), 4.6, lambda x, y: clear(x, y, 7.6)):
        far = min(np.hypot(x - CELLS[j][0], y - CELLS[j][1]) for j in MAKERS)
        if rng.random() < 1.15 * np.exp(-far / 26) and all(np.hypot(*(q - (x, y))) > 3.4 for q in spilled):
            toxin(ax, LEFT[1] + x, FOOT + y)

    # under the first patch: the response is a spread
    left = LEFT[0]
    label(ax, left + 1, 88, t["spo"], fs.BODY, INK, weight="bold")
    for k, response in enumerate(np.linspace(0.04, 0.97, 6)):
        bacillus(ax, left + 9 + 17.6 * k, 74, 0, response, k=0.78)
    label(ax, left + 1, 58, t["weak"], SMALL, SOFT, va="baseline")
    label(ax, left + SIDE - 1, 58, t["strong"], SMALL, SOFT, ha="right", va="baseline")
    label(ax, left + 1, 40, t["spread"], SMALL, INK)

    # under the second: signs beside their names
    left = LEFT[1]
    toxin(ax, left + 7, 88, 2.0)
    label(ax, left + 17, 88, t["toxin"], SMALL, LOSS)
    bacillus(ax, left + 7, 76, 0, 0.9, immune=True, maker=True, k=0.62)
    label(ax, left + 17, 76, t["maker"], SMALL, INK)
    bacillus(ax, left + 7, 64, 0, 0.5, immune=True, k=0.62)
    label(ax, left + 17, 64, t["immune"], SMALL, INK)
    lysed(ax, left + 7, 47, 0, k=0.62)
    label(ax, left + 17, 47, t["killed"], SMALL, INK)
    for dx, dy in ((-2.6, -1.2), (2.4, -1.6), (0.2, 2.2)):
        food(ax, left + 7 + dx, 30 + dy, 1.3)
    label(ax, left + 17, 30, t["food"], SMALL, TEXT["organic"])

    # under the third: two conditional outcomes
    left = LEFT[2]
    label(ax, left + 1, 88, t["delay"], fs.BODY, INK, weight="bold")
    ax.plot([left + 5] * 2, [80, 27], color=SOFT, linewidth=0.9, linestyle=(0, (3.2, 2)), zorder=5)
    for y, words in ((63, "back"), (27, "none")):
        arrow(ax, (left + 5, y), (left + 15, y), SOFT, width=0.9, head=5)
        label(ax, left + 19, y, t[words], SMALL, INK)
    fs.save(fig, "ch6_cannibalism", lang)


for lang in LABELS:
    draw(lang)
