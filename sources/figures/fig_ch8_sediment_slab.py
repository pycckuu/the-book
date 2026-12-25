"""
Chapter 8: the thin slab of sediment behind the balance equation (schematic).

Symbols and signs follow the chapter: depth x grows downward, a downward flux
is positive, a reaction that makes the substance is positive, and the amount
per unit volume of bulk sediment is phi times the porewater concentration.
Grains, dots and arrow widths are drawn, not measured.
"""

import numpy as np
from matplotlib.patches import Circle, PathPatch, Polygon, Rectangle

import figstyle as fs
from figstyle import GREEN, INK, LOSS, SMALL, SOFT, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        water="water", sediment="sediment", depth="depth $x$", enter="flux in", leave="flux out", grain="grains",
        pore="pore water:\nshare of volume $\\phi$,\nconcentration $C$", react="reactions",
        made="make it", used="use it up", store="rate of storage", amount="$\\hat{C}=\\phi C$, amount per\nvolume of sediment"),
    "ru": dict(
        water="вода", sediment="осадок", depth="глубина $x$", enter="поступление", leave="вынос", grain="зёрна",
        pore="поровая вода:\nдоля объёма $\\phi$,\nконцентрация $C$", react="реакции",
        made="образуют", used="расходуют", store="накопление", amount="$\\hat{C}=\\phi C$, количество\nна объём осадка"),
}

HEIGHT = 248
FORMULA = 9.6
CORE = (30, 75, 10, 230)                        # left, right, bottom, top of the core
FLOOR = 204                                     # sediment surface in the core
THIN = (126, 135)                               # the slab in the core
X0, X1, Y0, Y1 = 126, 260, 70, 190              # the magnified slab
DX, DY = 11, 9                                  # its visible top and side
WATER, PORE = "#3F6C8F", "#D3E6F1"
GRAINS = ("#DCC5A0", "#D2B78E", "#E4D2B4", "#CDB494")
MADE, USED = (171, 146), (219, 108)             # the two pores where reactions are drawn


def grain(ax, rng, x, y, r, z, clip):
    a = np.linspace(0, 2 * np.pi, 9)[:-1] + rng.uniform(0, 1)
    shape = np.c_[np.cos(a), np.sin(a)] * (r * rng.uniform(0.84, 1.1, 8))[:, None] * (1, rng.uniform(0.82, 1)) + (x, y)
    color = GRAINS[rng.integers(len(GRAINS))]
    patch = PathPatch(fs.smooth(shape, closed=True), facecolor=color, edgecolor=mix(color, "#000000", 0.22),
                      linewidth=0.6, zorder=z)
    ax.add_patch(patch)
    patch.set_clip_path(clip)


def dot(ax, x, y, z=9):
    ax.add_patch(Circle((x, y), 1.9, facecolor=WATER, edgecolor="white", linewidth=0.5, zorder=z))


def shaft(ax, x, start, tip, width):
    """A vertical arrow for the flux."""
    way, half, wing, head = np.sign(tip - start), width / 2, 3 + 0.9 * width, 5 + width
    ax.add_patch(Polygon([(x - half, start), (x - half, tip - way * head), (x - wing, tip - way * head), (x, tip),
                          (x + wing, tip - way * head), (x + half, tip - way * head), (x + half, start)],
                         closed=True, facecolor=mix(WATER, amount=0.12), edgecolor="white", linewidth=0.8, zorder=12))


def core(ax, t, rng):
    left, right, low, high = CORE
    tube = Rectangle((left, low), right - left, high - low, facecolor="#D6E8F1", linewidth=0, zorder=1)
    ax.add_patch(tube)
    s = np.linspace(0, 1, 200)[:, None, None]
    mud = np.array(mix("#A98F6C", amount=0)) * (1 - s) + np.array(mix("#DDCBA9", amount=0)) * s
    ax.imshow(mud, extent=(left, right, low, FLOOR), origin="lower", aspect="auto", zorder=2)
    for x, y in fs.scatter_points(rng, (left + 2, right - 2, low + 2, FLOOR - 2), 4.6):
        ax.add_patch(Circle((x, y), rng.uniform(0.5, 1.1), facecolor=mix("#8A6F4B", amount=rng.uniform(0, 0.5)),
                            linewidth=0, alpha=0.55, zorder=2.1))
    ax.add_patch(Rectangle((left, THIN[0]), right - left, THIN[1] - THIN[0], facecolor="#F1E4C8", edgecolor=INK, linewidth=1.0,
                           zorder=4))
    for x in np.linspace(left + 4, right - 4, 9):
        ax.add_patch(Circle((x, rng.uniform(THIN[0] + 2.8, THIN[1] - 2.8)), 1.4, facecolor=GRAINS[1], linewidth=0, zorder=4.1))
    ax.plot([left, left, right, right], [high, low, low, high], color=mix(SOFT, amount=0.25), linewidth=1.2, zorder=5)
    middle = (left + right) / 2
    label(ax, middle, 218, t["water"], SMALL, "#1D4A66", ha="center")
    label(ax, middle, 172, t["sediment"], SMALL, INK, ha="center", bbox=dict(
        facecolor="#D3BF9B", edgecolor="none", boxstyle="round,pad=0.2"))
    # the depth axis starts at the sediment surface and points down
    ax.plot([19, 19], [FLOOR, 16], color=INK, linewidth=0.9, zorder=6)
    ax.add_patch(Polygon([(19, 10), (16.4, 17), (19, 15.8), (21.6, 17)], closed=True, facecolor=INK, linewidth=0, zorder=6))
    ax.plot([16, 22], [FLOOR] * 2, color=INK, linewidth=0.9, zorder=6)
    ax.plot([16, left], [THIN[1]] * 2, color=INK, linewidth=0.7, linestyle=(0, (2, 1.6)), zorder=6)
    label(ax, 8, 64, t["depth"], SMALL, INK, ha="center", rotation=90)


def draw(lang):
    t, rng = LABELS[lang], np.random.default_rng(21)
    fig, ax = fs.canvas(HEIGHT)
    core(ax, t, rng)

    # from the thin slab to the magnified one
    ax.add_patch(Polygon([(CORE[1], THIN[0]), (CORE[1], THIN[1]), (X0, Y1), (X0, Y0)], closed=True, facecolor="#EDF3F6",
                         linewidth=0, zorder=0.5))
    for a, b in zip(THIN, (Y0, Y1)):
        ax.plot([CORE[1], X0], [a, b], color=mix(SOFT, amount=0.35), linewidth=0.7, zorder=0.6)

    # the magnified slab: pore water, grains, dissolved substance
    face = Rectangle((X0, Y0), X1 - X0, Y1 - Y0, facecolor=PORE, linewidth=0, zorder=3)
    ax.add_patch(face)
    top = Polygon([(X0, Y1), (X1, Y1), (X1 + DX, Y1 + DY), (X0 + DX, Y1 + DY)], closed=True, facecolor="#E9E3D5",
                  edgecolor=INK, linewidth=1.0, joinstyle="round", zorder=5)
    side = Polygon([(X1, Y0), (X1, Y1), (X1 + DX, Y1 + DY), (X1 + DX, Y0 + DY)], closed=True, facecolor="#CFC4AF",
                   edgecolor=INK, linewidth=1.0, joinstyle="round", zorder=5)
    ax.add_patch(top)
    ax.add_patch(side)

    def solid(x, y):
        return all(np.hypot(x - a, y - b) > 22 for a, b in (MADE, USED))

    seeds = fs.scatter_points(rng, (X0 - 4, X1 + 4, Y0 - 4, Y1 + 4), 19.5, solid)
    radii = []
    for k, p in enumerate(seeds):
        near = np.sort(np.hypot(*(np.delete(seeds, k, 0) - p).T))[0]
        radii.append(min(12.5, near / 2 * 0.98))
        grain(ax, rng, *p, radii[-1], 4, face)
    ax.add_patch(Rectangle((X0, Y0), X1 - X0, Y1 - Y0, facecolor="none", edgecolor=INK, linewidth=1.0, zorder=6))

    def wet(x, y):
        return (np.all(np.hypot(*(seeds - (x, y)).T) > np.array(radii) * 1.1 + 2.4)
                and all(np.hypot(x - a, y - b) > 12 for a, b in (MADE, USED)))

    for x, y in fs.scatter_points(rng, (X0 + 4, X1 - 4, Y0 + 4, Y1 - 4), 7.0, wet):
        dot(ax, x, y)

    # reactions in two pores: one makes the substance, one uses it up
    for (x, y), sign, color in ((MADE, "+", mix(GREEN, "#000000", 0.35)), (USED, "\u2212", LOSS)):
        ax.add_patch(Circle((x, y), 8.2, facecolor="white", edgecolor=color, linewidth=1.1, zorder=10))
        label(ax, x - 2.7, y + 0.2, sign, fs.CHEM, color, ha="center", weight="bold")
        if sign == "+":
            dot(ax, x + 3.6, y, 11)
        else:
            ax.add_patch(Circle((x + 3.6, y), 1.9, facecolor="white", edgecolor=WATER, linewidth=0.8,
                                linestyle=(0, (1.2, 0.9)), zorder=11))

    # fluxes across the upper and the lower face
    middle = (X0 + X1) / 2 + 3
    shaft(ax, middle, 240, Y1 + 4, 7)
    shaft(ax, middle, Y0 - 3, 24, 4.5)
    deep = mix(WATER, "#000000", 0.30)
    for y, word, formula in ((223, t["enter"], "$F(x)$"), (45, t["leave"], "$F(x+\\Delta x)$")):
        word = label(ax, middle + 15, y, word, fs.BODY, deep, weight="bold")
        label(ax, middle + 15 + fs.width_of(word) + 5, y, formula, FORMULA, deep)

    # faces and thickness
    label(ax, X0 - 4, Y1 + 6, "$x$", FORMULA, INK, ha="right")
    label(ax, X0 - 2, Y0 - 9, "$x+\\Delta x$", FORMULA, INK, ha="right")
    ax.plot([X0 - 8] * 2, [Y0 + 4, Y1 - 4], color=INK, linewidth=0.9, zorder=6)
    for tip, way in ((Y1, -1), (Y0, 1)):
        ax.add_patch(Polygon([(X0 - 8, tip), (X0 - 10.4, tip + way * 6.5), (X0 - 8, tip + way * 5.4),
                              (X0 - 5.6, tip + way * 6.5)], closed=True, facecolor=INK, linewidth=0, zorder=6))
    label(ax, X0 - 13, (Y0 + Y1) / 2, "$\\Delta x$", FORMULA, INK, ha="right")

    # what is inside
    right = X1 + DX + 7
    label(ax, right, 181, t["grain"], SMALL, "#6B4F22")
    label(ax, right, 158, t["pore"], SMALL, "#1D4A66")
    for start, end in ((181, (257, 173)), (167, (256.5, 161.5))):
        ax.plot([right - 2.5, end[0]], [start, end[1]], color=INK, linewidth=0.7, zorder=13)
        ax.add_patch(Circle(end, 1.1, facecolor=INK, linewidth=0, zorder=13))
    react = label(ax, right, 133, t["react"], fs.BODY, INK, weight="bold")
    label(ax, right + fs.width_of(react) + 4, 133, "$\\Sigma R_i$", FORMULA, INK)
    label(ax, right, 121, "+", fs.BODY, mix(GREEN, "#000000", 0.35), weight="bold")
    label(ax, right + 8, 121, t["made"], SMALL, INK)
    label(ax, right, 111, "\u2212", fs.BODY, LOSS, weight="bold")
    label(ax, right + 8, 111, t["used"], SMALL, INK)
    label(ax, right, 92, t["store"], fs.BODY, INK, weight="bold")
    label(ax, right, 79, "$\\partial\\hat{C}/\\partial t$", FORMULA, INK)
    label(ax, right, 61, t["amount"], SMALL, INK)
    fs.save(fig, "ch8_sediment_slab", lang)


for lang in LABELS:
    draw(lang)
