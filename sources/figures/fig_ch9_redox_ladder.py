"""
Chapter 9: the redox ladder in a sediment core (schematic).

Each spindle marks the depths where one electron acceptor dominates; it is
widest where that process leads and thins out where neighbours take over. Pale
bands carry each depth range back to a bracket on the core, so the overlap
named in the caption can be seen. Thickness, width, sediment shading and cells
are symbols: nothing is measured and nothing is an energy scale.
"""

import numpy as np
from matplotlib.patches import Circle, Ellipse, PathPatch, Rectangle

import figstyle as fs
from figstyle import FILL, INK, SMALL, SOFT, TEXT, arrow, chem, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        depth="depth", water="water",
        names=("aerobic respiration", "nitrate reduction", "manganese reduction", "iron reduction",
               "sulfate reduction", "methanogenesis")),
    "ru": dict(
        depth="глубина", water="вода",
        names=("аэробное дыхание", "восстановление нитрата", "восстановление марганца", "восстановление железа",
               "сульфатредукция", "метаногенез")),
}

HEIGHT, FLOOR = 334, 294                        # page height, sediment surface
CORE0, CORE1 = 24, 84
# key, acceptor and one product, centre depth, half-height
ZONES = [
    ("o2", r"O_2 \rightarrow H_2O", 276, 18),
    ("no3", r"NO_3^{-} \rightarrow N_2", 246, 26),
    ("mn", r"Mn(IV) \rightarrow Mn^{2+}", 210, 31),
    ("fe", r"Fe(III) \rightarrow Fe^{2+}", 170, 36),
    ("so4", r"SO_4^{2-} \rightarrow H_2S", 110, 52),
    ("ch4", r"CO_2 \rightarrow CH_4", 50, 44),
]
STEP0, STEP, HALF = 124, 29.5, 13.5


def core(ax, rng):
    """A clear tube with neutral, evenly graded sediment."""
    y = np.linspace(5, FLOOR, 500)
    x = np.linspace(-1, 1, 120)
    t = ((FLOOR - y) / (FLOOR - 5))[:, None]
    ramp = np.array(mix("#E6DFD3", amount=0)) * (1 - t) + np.array(mix("#A7A29B", amount=0)) * t
    shade = 1 - 0.17 * np.abs(x) ** 2.6
    ax.imshow(np.clip(ramp[:, None, :] * shade[None, :, None], 0, 1), extent=(CORE0, CORE1, 5, FLOOR), origin="lower",
              aspect="auto", zorder=3)
    ax.set(xlim=(0, fs.WIDTH), ylim=(0, HEIGHT))
    xs = np.linspace(CORE0, CORE1, 80)
    for level in np.arange(12, FLOOR - 4, 7.2):
        wave = level + 0.7 * np.sin(xs / 7 + level / 11) + 0.35 * np.sin(xs / 3.1 + level)
        ax.plot(xs, wave, color="#7F786E", linewidth=0.4, alpha=0.38, zorder=3.2)
    gx, gy = rng.uniform(CORE0 + 1.5, CORE1 - 1.5, 900), rng.uniform(7, FLOOR - 2, 900)
    ax.scatter(gx, gy, s=rng.uniform(0.15, 0.9, 900), color="#6F685E", alpha=0.45, linewidths=0, zorder=3.3)
    ax.add_patch(Rectangle((CORE0, FLOOR), CORE1 - CORE0, 21, facecolor="#D6E8F3", linewidth=0, zorder=2))
    ax.plot([CORE0, CORE1], [FLOOR + 21] * 2, color=TEXT["o2"], linewidth=0.9, zorder=4)
    ax.plot([CORE0, CORE1], [FLOOR] * 2, color="#8A8073", linewidth=0.9, zorder=4)
    for side in (CORE0, CORE1):
        ax.plot([side, side], [5, FLOOR + 33], color="#7C878E", linewidth=1.4, zorder=6, solid_capstyle="round")
    ax.plot([CORE0, CORE1], [5, 5], color="#7C878E", linewidth=1.4, zorder=6)
    ax.plot([CORE0 + 4.5] * 2, [11, FLOOR + 28], color="white", linewidth=2.0, alpha=0.45, zorder=5)
    ax.add_patch(Ellipse(((CORE0 + CORE1) / 2, FLOOR + 33), CORE1 - CORE0, 6, facecolor="white", edgecolor="#7C878E",
                         linewidth=1.1, zorder=6))


def width(u):
    return HALF * np.cos(np.pi * np.clip(u, -1, 1) / 2) ** 0.75


def dweller(ax, rng, key, x, y):
    """One symbolic cell; bent rods and clusters as in the Chapter 4 mat."""
    a = rng.uniform(0, np.pi)
    if key == "ch4":
        for dx, dy in ((-1.7, -0.7), (1.7, -1.0), (0.2, 1.7)):
            ax.add_patch(Circle((x + dx, y + dy), 1.9, facecolor="#F1F1F2", edgecolor=TEXT["ch4"], linewidth=0.5,
                                zorder=9))
        return
    shape = fs.rod(x, y, 9.8, 2.7, a * 2, curve=0.6) if key == "so4" else fs.rod(x, y, 7.4, 3.1, a)
    ax.add_patch(PathPatch(fs.smooth(shape, closed=True), facecolor=mix(FILL[key], amount=0.86), edgecolor=TEXT[key],
                           linewidth=0.5, zorder=9))


def band(ax, key, x, mid, tall):
    """The depth range: tinted on the core, bracketed beside it, pale up to the spindle."""
    t = np.linspace(-1, 1, 160)
    profile = np.clip((1 - np.abs(t)) / 0.35, 0, 1) ** 0.8
    for (a, b), strength, z in (((CORE0, CORE1), 0.24, 3.5), ((CORE1, x), 0.17, 1)):
        image = np.ones((160, 1, 4))
        image[..., :3] = mix(FILL[key], amount=0)
        image[:, 0, 3] = strength * profile
        ax.imshow(image, extent=(a, b, mid - tall, mid + tall), origin="lower", aspect="auto", zorder=z,
                  interpolation="bilinear")
    ax.set(xlim=(0, fs.WIDTH), ylim=(0, HEIGHT))


def draw(lang):
    t, rng = LABELS[lang], np.random.default_rng(6)
    fig, ax = fs.canvas(HEIGHT)
    core(ax, rng)
    label(ax, (CORE0 + CORE1) / 2, FLOOR + 11, t["water"], SMALL, TEXT["o2"], ha="center", style="italic")
    arrow(ax, (11, FLOOR), (11, 8), SOFT, width=1.1)
    label(ax, 11, 150, t["depth"], fs.BODY, SOFT, rotation=90, ha="center",
          bbox=dict(facecolor="white", edgecolor="none", pad=2.5))

    for i, (key, formula, mid, tall) in enumerate(ZONES):
        x = STEP0 + i * STEP
        band(ax, key, x, mid, tall)
        # brackets alternate between two tracks: neighbours overlap in depth
        track = CORE1 + (6 if i % 2 == 0 else 13)
        ax.plot([track - 2.6, track, track, track - 2.6], [mid + tall - 0.5] * 2 + [mid - tall + 0.5] * 2, color=TEXT[key],
                linewidth=1.2, zorder=6, solid_joinstyle="miter", solid_capstyle="butt")

        y = np.linspace(mid - tall, mid + tall, 160)
        w = width((y - mid) / tall)
        ax.fill_betweenx(y, x - w, x + w, facecolor=mix(FILL[key], amount=0.48), edgecolor=TEXT[key], linewidth=0.8,
                         zorder=7)

        def keep(a, b):
            return abs(a - x) < width((b - mid) / tall) - (6.3 if key == "so4" else 4.8)

        spacing = 9.8 if key == "so4" else 8.0
        for cx, cy in fs.scatter_points(rng, (x - HALF, x + HALF, mid - tall, mid + tall), spacing, keep):
            dweller(ax, rng, key, cx, cy)
        label(ax, x + HALF + 6, mid + 13, chem(formula), fs.CHEM, TEXT[key])
        label(ax, x + HALF + 6, mid, t["names"][i], fs.BODY, INK)
    fs.save(fig, "ch9_redox_ladder", lang)


for lang in LABELS:
    draw(lang)
