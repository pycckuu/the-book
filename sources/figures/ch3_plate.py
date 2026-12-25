"""Drawing helpers shared by the Chapter 3 figures. One canvas unit is one printed point."""

import numpy as np
from matplotlib.patches import FancyBboxPatch, PathPatch

import figstyle as fs
from ch2_plate import BLUE, GOLD, LIGHT, RUST, WATER, crystal, dot, drop, line, shape, table, wash
from figstyle import BODY, HAIR, HEAD, INK, SOFT, arrow, label, mix, route

TEAL, SEA = "#1F6F78", "#7FB3AE"                # the RNA strand of the RNA-world plate
IRON, SULFUR = fs.FILL["fe"], fs.FILL["so4"]


def curve(ax, points, color=SOFT, width=0.7, z=5, **kw):
    ax.add_patch(PathPatch(fs.smooth(points), edgecolor=color, facecolor="none", linewidth=width,
                           capstyle="round", zorder=z, **kw))


def center(ax, x, y, text, size=BODY, color=INK, bold=False, **kw):
    return label(ax, x, y, text, size, color, weight="bold" if bold else "normal", ha="center", **kw)


def hydrogen(ax, x, y):
    for dx in (-1.6, 1.6):
        dot(ax, x + dx, y, 2, "white", BLUE, 0.75, z=14)


def render(name, draw):
    for lang in ("en", "ru"):
        fs.save(draw(lang == "ru"), name, lang)
