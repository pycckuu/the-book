"""
Chapter 8: three porewater profiles beside a sediment core (schematic).

The curves are smooth functions chosen by eye: no measurement and no solution of
a balance. Their bends agree with one, though: sulfate falls most steeply at the
top and is used up all the way down, and methane rises into the zone where it goes. Each has its own relative scale, so there are no numbers on either
axis, and the passage from sulfate to methane is a soft band without a mark at
the point where the lines happen to cross.
"""

import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.patches import Ellipse, Rectangle

import figstyle as fs
from figstyle import FILL, INK, SMALL, SOFT, TEXT, arrow, chem, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(depth="depth", water="water", x="relative concentration", own="each curve on its own scale",
               o2="oxygen", so4="sulfate", ch4="methane", smt="gradual\ntransition"),
    "ru": dict(depth="глубина", water="вода", x="относительная концентрация", own="у каждой кривой своя шкала",
               o2="кислород", so4="сульфат", ch4="метан", smt="постепенный\nпереход"),
}

HEIGHT, FLOOR, BASE = 290, 238, 6               # page height, sediment surface, bottom of the core
CORE0, CORE1 = 24, 84
ZERO, SPAN = 112, 196                           # zero of the relative scales and their length
SMT, SOFTNESS = 0.66, 0.06                      # chosen by eye, as fractions of the core


def core(ax, rng):
    """The clear tube of the Chapter 9 core, with neutral sediment."""
    y, x = np.linspace(BASE, FLOOR, 500), np.linspace(-1, 1, 120)
    t = ((FLOOR - y) / (FLOOR - BASE))[:, None]
    ramp = np.array(mix("#E6DFD3", amount=0)) * (1 - t) + np.array(mix("#A7A29B", amount=0)) * t
    shade = 1 - 0.17 * np.abs(x) ** 2.6
    ax.imshow(np.clip(ramp[:, None, :] * shade[None, :, None], 0, 1), extent=(CORE0, CORE1, BASE, FLOOR), origin="lower",
              aspect="auto", zorder=3)
    xs = np.linspace(CORE0, CORE1, 80)
    for level in np.arange(BASE + 7, FLOOR - 4, 7.2):
        wave = level + 0.7 * np.sin(xs / 7 + level / 11) + 0.35 * np.sin(xs / 3.1 + level)
        ax.plot(xs, wave, color="#7F786E", linewidth=0.4, alpha=0.38, zorder=3.2)
    gx, gy = rng.uniform(CORE0 + 1.5, CORE1 - 1.5, 750), rng.uniform(BASE + 2, FLOOR - 2, 750)
    ax.scatter(gx, gy, s=rng.uniform(0.15, 0.9, 750), color="#6F685E", alpha=0.45, linewidths=0, zorder=3.3)
    ax.add_patch(Rectangle((CORE0, FLOOR), CORE1 - CORE0, 21, facecolor="#D6E8F3", linewidth=0, zorder=2))
    ax.plot([CORE0, CORE1], [FLOOR + 21] * 2, color=TEXT["o2"], linewidth=0.9, zorder=4)
    for side in (CORE0, CORE1):
        ax.plot([side, side], [BASE, FLOOR + 33], color="#7C878E", linewidth=1.4, zorder=6, solid_capstyle="round")
    ax.plot([CORE0, CORE1], [BASE, BASE], color="#7C878E", linewidth=1.4, zorder=6)
    ax.plot([CORE0 + 4.5] * 2, [BASE + 6, FLOOR + 28], color="white", linewidth=2.0, alpha=0.45, zorder=5)
    ax.add_patch(Ellipse(((CORE0 + CORE1) / 2, FLOOR + 33), CORE1 - CORE0, 6, facecolor="white", edgecolor="#7C878E",
                         linewidth=1.1, zorder=6))


def zones(ax, right):
    """Tints that melt into each other: oxygen, sulfate, methane."""
    d = np.linspace(0, 1, 400)
    top = 1 / (1 + np.exp((d - 0.10) / 0.022))
    low = 1 / (1 + np.exp(-(d - SMT) / (0.8 * SOFTNESS)))
    parts = {"o2": top, "so4": (1 - top) * (1 - low), "ch4": low}
    color = sum(np.array(mix(FILL[k], amount=0))[None, :] * w[:, None] for k, w in parts.items())
    for a, b, strength, z in ((CORE0, CORE1, 0.24, 3.5), (CORE1, right, 0.17, 0.5)):
        image = np.ones((400, 1, 4))
        image[:, 0, :3], image[..., 3] = color, strength
        ax.imshow(image, extent=(a, b, BASE, FLOOR), origin="upper", aspect="auto", zorder=z, interpolation="bilinear")


def draw(lang):
    t, rng = LABELS[lang], np.random.default_rng(6)
    fig, ax = fs.canvas(HEIGHT)
    right = 344
    core(ax, rng)
    zones(ax, right)
    ax.set(xlim=(0, fs.WIDTH), ylim=(0, HEIGHT))
    label(ax, (CORE0 + CORE1) / 2, FLOOR + 11, t["water"], SMALL, TEXT["o2"], ha="center", style="italic")
    arrow(ax, (11, FLOOR), (11, BASE + 3), SOFT)
    label(ax, 11, (FLOOR + BASE) / 2, t["depth"], fs.BODY, SOFT, rotation=90, ha="center",
          bbox=dict(facecolor="white", edgecolor="none", pad=2.5))
    ax.plot([CORE0, right], [FLOOR] * 2, color="#8A8073", linewidth=0.9, zorder=4)
    ax.plot([ZERO] * 2, [BASE, FLOOR], color=SOFT, linewidth=0.6, zorder=2)
    label(ax, ZERO, HEIGHT - 12, t["x"], fs.BODY, INK)
    label(ax, ZERO, HEIGHT - 24, t["own"], SMALL, SOFT)
    arrow(ax, (ZERO, FLOOR + 14), (right - 6, FLOOR + 14), SOFT)
    label(ax, ZERO - 4, FLOOR + 14, "0", fs.BODY, SOFT, ha="right")

    d = np.linspace(0, 1, 800)
    above, below = (SOFTNESS * np.logaddexp(0, side * (SMT - d) / SOFTNESS) for side in (1, -1))
    sulfate = above * (1 + 0.9 * np.exp(-d / 0.35))
    curves = dict(o2=np.exp(-d / 0.035), so4=0.90 * sulfate / sulfate[0], ch4=0.98 * (1 - np.exp(-below / 0.13)))
    y = FLOOR - (FLOOR - BASE) * d
    for key, c in curves.items():
        color = mix(FILL["so4"], TEXT["so4"], 0.25) if key == "so4" else TEXT[key]
        points = np.column_stack([ZERO + SPAN * c, y])         # the tails fade into the axis: small, never cut to zero
        ax.add_collection(LineCollection(np.stack([points[:-1], points[1:]], axis=1), linewidth=2.2, zorder=8, capstyle="butt",
                                         colors=[mix(color, amount=1 - min(1, v / 0.05)) for v in c[1:]],
                                         alpha=[min(1, v / 0.05) for v in c[1:]]))

    def name(x, at, key, formula, **kw):
        label(ax, x, at, chem(formula), fs.CHEM + 0.5, TEXT[key], **kw)
        label(ax, x, at - 13, t[key], fs.BODY, INK, **kw)

    name(154, 217, "o2", "O_2")
    name(188, 158, "so4", "SO_4^{2-}")
    name(236, 37, "ch4", "CH_4", ha="right")
    label(ax, right - 6, FLOOR - (FLOOR - BASE) * SMT, t["smt"], SMALL, INK, ha="right", style="italic")
    fs.save(fig, "ch8_porewater_profile", lang)


for lang in LABELS:
    draw(lang)
