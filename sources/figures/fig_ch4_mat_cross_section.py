"""
Chapter 4: a hypothetical anoxygenic mat in cross-section (schematic).

Left to right: who lives in each layer, a window onto the cells with the light
that reaches them, and the sulfur loop that crosses the layers. Both lit layers
make elemental sulfur and organic matter. The dashed step is the oxidation to
sulfate that the displayed equations do not include. Cell shapes are symbols.
"""

import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle, PathPatch
from matplotlib.path import Path as MPath

import figstyle as fs
from figstyle import FILL, INK, SMALL, TEXT, WIDTH, arrow, chem, label, mix, route

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        water="water", red="red and far-red", nir="near-infrared",
        green="Green canopy", green_who="green sulfur bacteria", green_light="absorption peaks\nnear 720–750 nm",
        pink="Pink middle", pink_who="purple bacteria", pink_light="often absorb\naround 800–900 nm",
        dark="Dark basement", ferm="fermenters", srb="sulfate reducers", mg="methanogens",
        organic="organic matter", step="phototrophs,\nlight", assumed="further\noxidation\n(assumed)",
        reduced="sulfate reduction"),
    "ru": dict(
        water="вода", red="красный и\nдальний красный", nir="ближний\nинфракрасный",
        green="Зелёный полог", green_who="зелёные серные\nбактерии", green_light="пики поглощения\nоколо 720–750 nm",
        pink="Розовая середина", pink_who="пурпурные бактерии", pink_light="часто поглощают\nоколо 800–900 nm",
        dark="Тёмный подвал", ferm="ферментирующие", srb="сульфатредукторы", mg="метаногены",
        organic="органическое\nвещество", step="фототрофы,\nсвет", assumed="дальнейшее\nокисление\n(допущение)",
        reduced="сульфатредукция"),
}

HEIGHT = 330
TOP, MID, LOW = 278, 211, 144                   # mean height of the layer boundaries
X0, X1 = 112, 246                               # window with cells
x = np.linspace(-2, WIDTH + 2, 500)
INKS = dict(green="#3A6B35", pink="#85396A", dark="#4B3D30")
RED, NIR = "#C24A1B", "#7A1F3D"


def boundary(level, amp, seed):
    rng = np.random.default_rng(seed)
    y = np.zeros_like(x)
    for k in range(1, 8):
        y += np.sin(2 * np.pi * k * x / WIDTH * 1.3 + rng.uniform(0, 6.3)) / k ** 0.8
    return level + amp * y / np.abs(y).max()


EDGES = [boundary(TOP, 3.5, 5), boundary(MID, 3, 8), boundary(LOW, 3.5, 3), np.full_like(x, -3)]
SHADES = [("#D5E8CB", "#A9CB9C"), ("#EFD6E2", "#D3A6BD"), ("#B5A696", "#7D6E60")]
LINES = ["#6E9E63", "#A9668B", "#54473B"]


def level(i, at):
    return np.interp(at, x, EDGES[i])


def strength(at):
    """1 in the window with cells, near 0 under the words on both sides."""
    at = np.asarray(at, float)
    return 1 / (1 + np.exp(-(at - X0) / 5)) / (1 + np.exp((at - X1) / 5))


def layers(ax, rng):
    t = np.linspace(0, 1, 200)[:, None] ** 1.3
    water = np.array(mix("#C9E0ED", amount=0)) * (1 - t) + t
    ax.imshow(water[:, None, :], extent=(0, WIDTH, TOP - 8, HEIGHT), origin="lower", aspect="auto", zorder=0)
    xs = np.linspace(0, WIDTH, 400)
    for i, (upper, lower) in enumerate(SHADES):
        outline = MPath(np.vstack([np.c_[x, EDGES[i]], np.c_[x, EDGES[i + 1]][::-1]]))
        t = np.linspace(0, 1, 160)[:, None]
        ramp = np.array(mix(upper, amount=0)) * (1 - t) + np.array(mix(lower, amount=0)) * t
        image = 1 - (1 - ramp[:, None, :]) * (0.46 + 0.54 * strength(xs))[None, :, None]
        im = ax.imshow(image, extent=(0, WIDTH, EDGES[i + 1].min(), EDGES[i].max()), aspect="auto", zorder=1,
                       interpolation="bilinear")
        im.set_clip_path(PathPatch(outline, transform=ax.transData))

        # laminae of the matrix follow both boundaries and fade under the words
        for f in np.arange(0.07, 0.99, 0.075 if i < 2 else 0.05):
            y = EDGES[i] * (1 - f) + EDGES[i + 1] * f
            y = y + np.sin(x / (9 + 5 * f) + 40 * f) + 0.5 * np.sin(x / 4.1 + 9 * f)
            pts = np.c_[x, y]
            color = np.tile(np.r_[mix(LINES[i], amount=0), 1.0], (len(x) - 1, 1))
            color[:, 3] = (0.05 + 0.36 * strength(x[:-1])) * rng.uniform(0.6, 1)
            ax.add_collection(LineCollection(np.stack([pts[:-1], pts[1:]], 1), colors=color,
                                             linewidths=rng.uniform(0.3, 0.7), zorder=2))
        # fine particles held by the matrix
        n = 620 if i < 2 else 900
        gx, f = rng.normal((X0 + X1) / 2, 42, n), rng.uniform(0.02, 0.98, n)
        gy = level(i, gx) * (1 - f) + level(i + 1, gx) * f
        ok = (strength(gx) > 0.25) & (gy > 1)
        tint = np.where(rng.random(n)[:, None] < 0.5, [mix(LINES[i], amount=0.1)], [mix(upper, amount=0.75)])
        ax.scatter(gx[ok], gy[ok], s=rng.uniform(0.15, 1.3, ok.sum()), c=tint[ok], alpha=0.75, linewidths=0, zorder=2.5)
        ax.plot(x, EDGES[i], color=mix(LINES[i], "#000000", 0.12), linewidth=1.0 if i == 0 else 0.7, zorder=3)
    ax.set(xlim=(0, WIDTH), ylim=(0, HEIGHT))


def body(ax, px, py, length, width, a, color, z):
    """A symbolic cell with a soft highlight along one side."""
    fs.cell(ax, fs.rod(px, py, length, width, a), color, z)
    shift = width * 0.17 * np.array([-np.sin(a), np.cos(a)])
    shine = fs.rod(px, py, length * 0.62, 0.55, a) + shift
    ax.add_patch(PathPatch(fs.smooth(shine, closed=True), facecolor=mix(color, amount=0.72), linewidth=0, zorder=z + 0.1))


# one recipe per guild, used in the window and as the small sign beside its name
def green_cell(ax, px, py, a, z=8, k=1.0):
    body(ax, px, py, 7.6 * k, 3.7 * k, a, fs.GREEN, z)


def purple_cell(ax, px, py, a, z=8, k=1.0):
    body(ax, px, py, 10.4 * k, 6.2 * k, a, fs.PURPLE, z)


def fermenter(ax, px, py, a, z=8, k=1.0):
    body(ax, px, py, 10.8 * k, 3.4 * k, a, "#B06F35", z)


def reducer(ax, px, py, a, z=8, k=1.0):
    fs.cell(ax, fs.rod(px, py, 11 * k, 3.4 * k, a, curve=0.6), "#E0AC28", z)


def methanogen(ax, px, py, a, z=8, k=1.0):
    for dx, dy in ((-1.9, -0.7), (1.8, -1.2), (0.2, 1.9)):
        ax.add_patch(Circle((px + k * dx, py + k * dy), 2.1 * k, facecolor=mix(FILL["ch4"], amount=0.30),
                            edgecolor="#1E1F22", linewidth=0.45, zorder=z))
        ax.add_patch(Circle((px + k * (dx - 0.5), py + k * (dy + 0.6)), 0.55 * k, facecolor="#C9CACC", linewidth=0,
                            zorder=z + 0.1))


def wave(ax, x0, y0, y1, period, color, fades_from, amp=3.6):
    """A light ray; its swing shrinks below fades_from, where cells absorb it."""
    y = np.linspace(y0, y1 + 5, 600)
    left = np.clip((y - y1) / (fades_from - y1), 0, 1) ** 0.7
    swing = amp * np.clip((y0 - y) / 6, 0, 1) * (0.25 + 0.75 * left) * np.clip((y - y1 - 5) / 5, 0, 1)
    wx = x0 + swing * np.sin(2 * np.pi * (y0 - y) / period)
    ax.plot(wx, y, color="white", linewidth=3.2, alpha=0.85, zorder=13, solid_capstyle="round")
    ax.plot(wx, y, color=color, linewidth=1.25, zorder=14)
    arrow(ax, (x0, y1 + 6), (x0, y1), color, head=6, z=14, halo="white")


def draw(lang):
    t, rng = LABELS[lang], np.random.default_rng(12)
    fig, ax = fs.canvas(HEIGHT)
    layers(ax, rng)

    # x, tip, period, colour, layer that absorbs: one red ray passes the canopy
    rays = [(144, 236, 9, RED, 0), (164, 191, 9, RED, 0), (209, 180, 11.5, NIR, 1), (230, 163, 11.5, NIR, 1)]
    sink = [(120, 247), (131, 183)]             # organic matter leaves both lit layers
    f0, h2, s1, m1 = (127, 80), (170, 72), (209, 98), (209, 46)      # basement cells joined by arrows
    clear = [(133, 196, 101, 140), (110, 160, 66, 97), (152, 200, 38, 108),
             (194, 224, 86, 111), (194, 250, 34, 58), (150, 206, 14, 44)]

    def free(px, py, i, pad):
        inside = level(i + 1, px) + pad < py < level(i, px) - pad
        fade = min(px - X0, X1 - px)
        lit = all(abs(px - r[0]) > 7.8 or py < r[1] - 5 for r in rays)
        path = all(abs(px - s[0]) > 6.5 or not 88 < py < s[1] + 7 for s in sink)
        open_ = i < 2 or not any(a < px < b and c < py < d for a, b, c, d in clear)
        return inside and lit and path and open_ and (fade > 8 or rng.random() < 0.25 + fade / 14)

    def turn():
        return rng.uniform(0, 2 * np.pi)

    for px, py in fs.scatter_points(rng, (X0, X1, MID - 4, TOP + 4), 8.0, lambda a, b: free(a, b, 0, 5)):
        green_cell(ax, px, py, turn())
    for px, py in fs.scatter_points(rng, (X0, X1, LOW - 4, MID + 4), 11.2, lambda a, b: free(a, b, 1, 6.6)):
        purple_cell(ax, px, py, turn())
    guilds = [fermenter, reducer, methanogen]
    for n, (px, py) in enumerate(fs.scatter_points(rng, (X0, X1, 8, LOW + 4), 11.4, lambda a, b: free(a, b, 2, 7.4))):
        guilds[n % 3](ax, px, py, turn())

    for x0, y1, period, color, i in rays:
        wave(ax, x0, HEIGHT - 27, y1, period, color, level(i, x0))
    label(ax, 154, HEIGHT - 13, t["red"], SMALL, "#9C3710", ha="center")
    label(ax, 220, HEIGHT - 13, t["nir"], SMALL, NIR, ha="center")
    label(ax, 10, HEIGHT - 33, t["water"], SMALL, TEXT["o2"], style="italic")

    # who lives here
    def entry(y, name, color, who, light, sign, a):
        label(ax, 10, y, name, fs.HEAD, color, weight="bold")
        two = "\n" in who
        sign(ax, 16, y - (19 if two else 15), a, z=9)
        label(ax, 25, y - (19 if two else 15), who, SMALL, INK)
        label(ax, 10, y - (39 if two else 33), light, SMALL, INK)

    entry(264, t["green"], INKS["green"], t["green_who"], t["green_light"], green_cell, 0.5)
    entry(195, t["pink"], INKS["pink"], t["pink_who"], t["pink_light"], purple_cell, 0.4)
    label(ax, 10, 126, t["dark"], fs.HEAD, INKS["dark"], weight="bold")
    for y, sign, who in ((109, fermenter, "ferm"), (94, reducer, "srb"), (79, methanogen, "mg")):
        sign(ax, 16, y, 0.4, z=9)
        label(ax, 25, y, t[who], SMALL, INK)

    # hand-overs in the basement
    for px, start in sink:
        arrow(ax, (px, start), (px, 91), TEXT["organic"], width=1.4, halo="white")
    pill = dict(bbox=dict(facecolor="#E3DAD0", edgecolor="none", boxstyle="round,pad=0.22,rounding_size=0.5", alpha=0.92))
    label(ax, 142, 120, t["organic"], SMALL, "#3E2917", **pill)
    for sign, at, a in ((fermenter, f0, 0.12), (reducer, s1, 0.5), (methanogen, m1, 0)):
        sign(ax, *at, a, z=10, k=1.45)
    arrow(ax, (138, 79), (159, 73), INK, halo="white")
    label(ax, *h2, chem("H_2"), fs.CHEM, INK, ha="center", **pill)
    arrow(ax, (179, 79), (199, 93), INK, bend=-0.12, halo="white")
    arrow(ax, (179, 65), (199, 51), INK, bend=0.12, halo="white")
    label(ax, 166, 27, chem("CO_2"), fs.CHEM, INK, ha="center", **pill)
    arrow(ax, (181, 28), (201, 39), INK, bend=-0.12, halo="white")
    arrow(ax, (219, 46), (250, 46), TEXT["ch4"], halo="white")
    label(ax, 254, 46, chem("CH_4"), fs.CHEM, TEXT["ch4"])

    # sulfur loop: both lit layers oxidize sulfide, the basement returns it
    rail, s0, so4, low = 262, 309, 333, 84
    label(ax, rail, low, chem("H_2S"), 10.5, TEXT["h2s"], ha="center")
    for y in (156, 236):
        route(ax, [(rail, low + 9), (rail, y - 40), (rail, y - 12), (rail + 3, y - 3), (rail + 12, y), (s0 - 9, y)],
              TEXT["h2s"], width=1.5)
        label(ax, s0, y, chem("S^0"), 10.5, TEXT["so4"], ha="center")
        label(ax, rail + 4, y + 14, t["step"], SMALL, INK)
    label(ax, so4 - 3, 200, chem("SO_4^{2-}"), 10.5, TEXT["so4"], ha="center")
    route(ax, [(s0 + 8, 235), (so4 - 4, 229), (so4, 211)], TEXT["so4"], width=1.4, dashed=True)
    route(ax, [(s0 + 8, 158), (so4 - 11, 169), (so4 - 9, 190)], TEXT["so4"], width=1.4, dashed=True)
    down = so4 + 7
    route(ax, [(down, 189), (down, 160), (down, 125), (down - 5, 99), (down - 24, 87), (rail + 15, low)], TEXT["so4"], width=1.5)
    words = label(ax, 344, 67, t["reduced"], SMALL, INK, ha="right")
    reducer(ax, 344 - fs.width_of(words) - 9, 67, 0.4, z=9)
    label(ax, 313, 195.5, t["assumed"], SMALL, INK, ha="right")
    fs.save(fig, "ch4_mat_cross_section", lang)


for lang in LABELS:
    draw(lang)
