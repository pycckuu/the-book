"""
Cover, social card and favicon, English and Russian.

An imagined section through mud: each layer has the colour its substance has in
every figure of the book, from oxygen at the top to methane at the bottom. The
layers and cells are decoration, not data; thicknesses are not to scale.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch
from matplotlib.transforms import Affine2D

import figstyle as fs
from figstyle import FILL, INK, SOFT, mix

PAPER = "#F6F2E9"
LAYERS = ["o2", "no3", "mn", "fe", "so4", "ch4"]
TITLES = {
    "en": dict(title=["The", "Invisible", "Architects"], sub="How Microbes Built the World", author="Igor Markelov"),
    "ru": dict(title=["Невидимые", "архитекторы"], sub="Как микробы построили мир", author="Игорь Маркелов"),
}


def page(w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100, facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    return fig, ax


def wave(x, w, seed):
    """A smooth uneven boundary, the same for the same seed."""
    rng = np.random.default_rng(seed)
    return sum(a * np.sin(2 * np.pi * (n * x / w + p))
               for n, a, p in zip((0.8, 1.7, 3.1, 5.3), (1, .55, .28, .12), rng.random(4)))


def cell(ax, kind, x, y, size, angle, color):
    turn = Affine2D().rotate_deg(angle).translate(x, y) + ax.transData
    if kind == "coccus":
        ax.add_patch(Circle((0, 0), size * .5, fc=color, ec="none", transform=turn))
    elif kind == "pair":
        for s in (-1, 1):
            ax.add_patch(Circle((s * size * .42, 0), size * .42, fc=color, ec="none", transform=turn))
    elif kind == "chain":
        for i in range(5):
            ax.add_patch(FancyBboxPatch(((i - 2.5) * size * .95, -size * .22), size * .78, size * .44,
                         boxstyle=f"round,pad=0,rounding_size={size * .2}", fc=color, ec="none", transform=turn))
    else:
        ax.add_patch(FancyBboxPatch((-size * .8, -size * .29), size * 1.6, size * .58,
                     boxstyle=f"round,pad=0,rounding_size={size * .28}", fc=color, ec="none", transform=turn))


def mud(ax, x0, x1, top, amp, size, seed=4, keep_clear=(0, 0)):
    """Layers from `top` (the mud surface) to the bottom edge, filled with cells.

    No cell enters the lower left corner of width and height `keep_clear`."""
    x, w = np.linspace(x0, x1, 500), x1 - x0
    share = np.cumsum([0, .115, .12, .125, .15, .2, .29])
    edges = [top * (1 - s) + amp * wave(x - x0, w, seed + i) * (1 if i else .7) for i, s in enumerate(share)]
    edges[-1] = np.zeros_like(x)
    kinds = {"o2": ["rod", "coccus"], "no3": ["rod", "pair"], "mn": ["coccus", "rod"],
             "fe": ["rod", "chain"], "so4": ["rod", "rod", "chain"], "ch4": ["coccus", "pair", "rod"]}
    rng = np.random.default_rng(seed)
    for i, name in enumerate(LAYERS):
        up, low = edges[i], edges[i + 1]
        ax.fill_between(x, low - (0 if i == 5 else amp * 2), up, color=FILL[name], linewidth=0, zorder=2 + i)
        placed = []
        for _ in range(9000):
            s = size * rng.uniform(.6, 1.25)
            a, b = rng.uniform(x0, x1), rng.uniform(low.min(), up.max())
            room = size * 1.15
            if not np.interp(a, x, low) + room < b < np.interp(a, x, up) - room:
                continue
            kind = rng.choice(kinds[name])
            reach = s * {"chain": 2.6, "rod": 1.1, "pair": 1.1}.get(kind, .8)
            if a - reach < keep_clear[0] and b - reach < keep_clear[1]:
                continue
            if any(np.hypot(a - c, b - d) < reach + e + size * .7 for c, d, e in placed):
                continue
            placed.append((a, b, reach))
            dark = name == "ch4"
            tint = mix(FILL[name], "#FFFFFF", rng.uniform(.28, .62) if not dark else rng.uniform(.18, .5))
            n = len(ax.patches)
            cell(ax, kind, a, b, s, rng.uniform(-40, 40) if kind != "chain" else rng.uniform(-14, 14), tint)
            for p in ax.patches[n:]:
                p.set_zorder(2.5 + i)


def write(ax, x, y, text, px, color=INK, **kw):
    return ax.text(x, y, text, fontsize=px * .72, color=color, va="baseline", **{"ha": "left", **kw})


def fit(ax, x, y, text, px, width, **kw):
    """Text no wider than `width`; returns the size used."""
    t = write(ax, x, y, text, px, **kw)
    wide = t.get_window_extent(ax.figure.canvas.get_renderer()).width
    t.set_fontsize(px * .72 * min(1, width / wide))
    return px * min(1, width / wide)


def cover(lang):
    t = TITLES[lang]
    fig, ax = page(1600, 2560)
    mud(ax, 0, 1600, 1460, 24, 40, keep_clear=(900, 230))
    px = 232 if lang == "en" else 200
    y = 2220 if lang == "en" else 2130
    for line in t["title"]:
        fit(ax, 130, y, line, px, 1340, weight="bold", family="PT Serif")
        y -= px * 1.04
    write(ax, 136, y + px * .3, t["sub"], 80, SOFT, family="PT Sans")
    write(ax, 136, 120, t["author"], 84, "#FFFFFF", family="PT Sans", zorder=30)
    return fig


def card(lang):
    t = TITLES[lang]
    fig, ax = page(1200, 630)
    mud(ax, 0, 1200, 250, 8, 13)
    fit(ax, 70, 440, " ".join(t["title"]), 88, 1060, weight="bold", family="PT Serif")
    write(ax, 74, 358, t["sub"], 44, SOFT, family="PT Sans")
    write(ax, 74, 298, t["author"], 30, SOFT, family="PT Sans")
    return fig


def icon():
    fig, ax = page(64, 64)
    fig.patch.set_alpha(0)
    for i, name in enumerate(LAYERS):
        ax.fill_between([0, 64], 64 - (i + 1) * 64 / 6, 64 - i * 64 / 6, color=FILL[name], linewidth=0)
    cell(ax, "rod", 32, 32, 26, 30, "#FFFFFF")
    return fig


for lang, folder in fs.BOOK.items():
    for name, draw in (("cover", cover), ("social-card", card)):
        figure = draw(lang)
        figure.savefig(folder / f"{name}.png", dpi=100, facecolor=PAPER)
        plt.close(figure)
icon().savefig(fs.BOOK["en"] / "favicon.png", dpi=100, transparent=True)
