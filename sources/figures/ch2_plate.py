"""Drawing helpers shared by the Chapter 2 figures. One canvas unit is one printed point."""

import csv
from pathlib import Path

import numpy as np
from matplotlib.patches import Circle, PathPatch, Polygon

import figstyle as fs
from figstyle import mix

DATA = Path(__file__).with_name("data")
WATER, LIGHT = "#3F6C8F", "#D9A21B"             # as in the cold trap figure
BLUE, RUST, GOLD, VIOLET = "#214D70", "#89421C", "#785600", "#634368"
DASH = (0, (3, 2))


def table(name):
    """Rows of a small CSV file; lines that start with # name the source."""
    with (DATA / f"{name}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def line(ax, points, color=fs.SOFT, width=0.65, style="-", z=4, **kw):
    return ax.plot(*np.asarray(points, float).T, color=color, linewidth=width, linestyle=style,
                   solid_capstyle="round", zorder=z, **kw)[0]


def shape(ax, points, color, edge="none", width=0.55, z=5, smooth=False, **kw):
    look = dict(facecolor=color, edgecolor=edge, linewidth=width, joinstyle="round", zorder=z, **kw)
    return ax.add_patch(PathPatch(fs.smooth(points, closed=True), **look) if smooth else Polygon(points, **look))


def dot(ax, x, y, r, color, edge="none", width=0.65, z=8, **kw):
    return ax.add_patch(Circle((x, y), r, facecolor=color, edgecolor=edge, linewidth=width, zorder=z, **kw))


def wash(ax, x0, y0, x1, y1, colors, z=0):
    """A vertical wash of colour, bottom colour first."""
    rgb = np.array([mix(c, amount=0) for c in colors])
    at = np.linspace(0, 1, len(colors))
    image = np.stack([np.interp(np.linspace(0, 1, 350), at, channel) for channel in rgb.T], -1)
    ax.imshow(image[:, None], extent=(x0, x1, y0, y1), origin="lower", aspect="auto", zorder=z)


def drop(ax, x, y, s=1.0, color=WATER, z=9, **kw):
    points = np.array([(0, 4.2), (1.7, 0.6), (1.5, -1.2), (0, -2.2), (-1.5, -1.2), (-1.7, 0.6)]) * s + (x, y)
    shape(ax, points, color, z=z, smooth=True, **kw)


def cloud(ax, puffs, z=8):
    for color, dy in ((mix(WATER, amount=0.6), -1.6), ("#FCFEFF", 0)):
        for x, y, r in puffs:
            dot(ax, x, y + dy, r, color, z=z)
        z += 0.1


CRYSTAL = np.array([(-0.82, 0.76), (-0.28, 1.39), (0.19, 1.52), (0.79, 0.88), (0.86, -0.87), (0.23, -1.34),
                    (-0.48, -1.18), (-0.79, -0.67)])


def crystal(ax, x, y, size, angle=0.0, z=8):
    """A zoned zircon, symbolic."""
    c, s = np.cos(angle), np.sin(angle)
    points = CRYSTAL * size @ np.array([[c, s], [-s, c]])
    zones = ((1, "#E7D7BD"), (0.9, "#F7EEDA"), (0.84, "#D0B898"), (0.74, "#EDE2D0"), (0.66, "#DBC1A1"),
             (0.6, "#F7EBD9"), (0.49, "#AF9296"), (0.38, "#C9B0AE"), (0.25, "#DEC8C0"))
    for k, (scale, color) in enumerate(zones):
        shape(ax, points * scale + (x, y), color, mix("#664630", amount=0.38 if k else 0), 0.28 if k else 0.66, z + 0.1 * k)
