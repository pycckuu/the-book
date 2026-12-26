"""
Figure for Chapter 4: the imagined mat as one circuit. Two sunlit layers send
organic matter down, fermenters turn it into hydrogen, and two groups compete
for the hydrogen; one of them sends sulfide back up. Only paths are drawn:
cell counts and arrow widths carry no amounts. Dashed arrows are the additional
oxidation of elemental sulfur to sulfate, shown for a green sulfur bacterium by
Holkenbrink et al. 2011, https://doi.org/10.1099/mic.0.044669-0.

Run:  python sources/figures/fig_ch4_mat_cross_section.py
"""

import numpy as np

import figstyle as fs
from ch2_plate import GOLD, dot, line, wash
from figstyle import FILL, INK, TEXT, chem, label, mix

H = 292
LEAF, ROSE = "#345E33", "#713359"
OCHRE = "#AD713C"
WORDS = {
    "en": (
        "light",
        "Green sulfur\nbacteria",
        "Purple sulfur\nbacteria",
        "organic\nmatter",
        "Fermenters",
        "Sulfate reducers",
        "Methanogens",
        "sulfate\nfrom the water",
    ),
    "ru": (
        "свет",
        "Зелёные\nсерные бактерии",
        "Пурпурные\nсерные бактерии",
        "органическое\nвещество",
        "Микробы, вызывающие\nброжение",
        "Сульфатредукторы",
        "Метаногены",
        "сульфат\nиз воды",
    ),
}


def mat(ax, rng):
    """Undulating boundaries with the pigment concentrated round the cells."""
    wash(ax, 0, 245, 350, H, ["#C9E2EE", "#FFFFFF"])
    x = np.linspace(0, 350, 501)
    edges = [
        h + 1.7 * np.sin(0.043 * x + i) + np.sin(0.11 * x + 2 * i) + 0.55 * np.cos(0.17 * x + i)
        for i, h in enumerate((255, 210, 164))
    ] + [np.zeros_like(x)]
    colours = (fs.GREEN, fs.PURPLE, "#997755")
    for i, col in enumerate(colours):
        upper, lower = edges[i : i + 2]
        clip = ax.fill_between(x, lower, upper, color=mix(col, amount=0.89), lw=0)
        # Keep the wash smooth underneath the type. All texture is in the open areas.
        a = np.linspace(0, 1, 100)[:, None]
        bump = np.exp(-(((x - 144) / 57) ** 2))
        tint = (0.13 + 0.1 * a + 0.29 * bump * (1 - a * 0.47)) if i < 2 else (0.17 + 0.17 * a + 0 * bump)
        rgb = 1 - tint[:, :, None] * (1 - np.array(mix(col, amount=0)))
        im = ax.imshow(rgb, extent=(0, 350, lower.min(), upper.max()), aspect="auto", zorder=1.5)
        im.set_clip_path(clip.get_paths()[0], ax.transData)
        line(ax, list(zip(x, upper)), mix(col, "black", 0.13), 0.8, z=3)
        if i < 2:
            for j in range(1, 7):
                xx = x[(x > 96) & (x < 195)]
                yy = np.interp(xx, x, lower + (upper - lower) * j / 7) + np.sin(0.22 * xx + j) * 0.58
                line(ax, list(zip(xx, yy)), col, 0.43, z=2, alpha=0.36)

            def clear(px, py):
                return abs(px - 149) > 8 and (py < 232 or abs(px - 149) > 19)

            for px, py in fs.scatter_points(
                rng, (101, 192, lower.max() + 5, upper.min() - 5), 9 if i == 0 else 11, clear
            ):
                cell(ax, px, py, 8.2 + i * 2, 3.8 + i * 2, rng.uniform(-1.5, 1.5), col)
            ax.scatter(
                rng.uniform(98, 195, 180),
                rng.uniform(lower.max() + 1, upper.min() - 1, 180),
                c=col,
                s=rng.uniform(0.15, 1.1, 180),
                alpha=0.5,
                lw=0,
                zorder=3,
            )
    # Fine seams and grains of the dark layer; faint, and no cells among them.
    for j, y0 in enumerate(np.arange(14, 160, 13)):
        line(ax, list(zip(x, y0 + 1.8 * np.sin(0.045 * x + 1.7 * j) + 0.8 * np.sin(0.13 * x + j))), "#BCA789", 0.5,
             z=2, alpha=0.30)
    n = 700
    ax.scatter(rng.uniform(0, 350, n), rng.uniform(1, 158, n), c=rng.choice(["#AD8F70", "#FDF6E8", "#CEB290"], n),
               s=rng.uniform(0.1, 1.3, n), lw=0, zorder=2.5, alpha=0.7)
    ax.set(xlim=(0, 350), ylim=(0, H))


def cell(ax, x, y, length, width, a, col, curve=0):
    fs.cell(ax, fs.rod(x, y, length, width, a, curve), col)
    if not curve:
        shift = 0.16 * width * np.array([-np.sin(a), np.cos(a)])
        end = length * 0.21 * np.array([np.cos(a), np.sin(a)])
        p = np.array([x, y]) + shift
        line(ax, [p - end, p + end], mix(col, amount=0.82), 0.63, z=9)


def basement(ax):
    for x, y, a in [(53, 94, 0.6), (69, 102, -0.3), (77, 92, 0.5), (60, 86, -0.1)]:
        cell(ax, x, y, 15, 5.6, a, OCHRE)
    for x, y, a in [(213, 92, 0.24), (227, 101, -0.4), (233, 89, 0.63)]:
        cell(ax, x, y, 15, 4.7, a, FILL["so4"], curve=0.58)
    for x, y in [(175, 35), (183, 32), (191, 36), (180, 42), (188, 44)]:
        dot(ax, x, y, 4.05, mix(FILL["ch4"], amount=0.3), INK, 0.55)
        dot(ax, x - 1, y + 1, 1, "#C9CCCF", z=10)


# from, to: the course of each arrow; paths meet only at a substance or a cell
PATHS = {
    ("green", "fermenters"): [(96, 234), (86, 226), (81, 195), (62, 114)],
    ("purple", "fermenters"): [(97, 182), (87, 169), (75, 114)],
    ("fermenters", "hydrogen"): [(88, 95), (124, 95)],
    ("hydrogen", "reducers"): [(151, 95), (198, 95)],
    ("hydrogen", "methanogens"): [(139, 84), (146, 67), (167, 45)],
    ("carbon_dioxide", "methanogens"): [(121, 31), (161, 35)],
    ("methanogens", "methane"): [(201, 37), (245, 37)],
    ("water", "reducers"): [(338, 272), (338, 200), (338, 110), (322, 86), (290, 81), (250, 90)],
    ("reducers", "sulfide"): [(248, 102), (286, 106), (312, 127)],
    ("sulfide", "green_sulfur"): [(316, 152), (316, 186), (315, 215), (300, 230), (238, 232)],
    ("sulfide", "purple_sulfur"): [(316, 169), (302, 183), (276, 186), (238, 186)],
    ("green_sulfur", "sulfate"): [(218, 230), (202, 218), (199, 183), (207, 153)],
    ("purple_sulfur", "sulfate"): [(226, 177), (226, 165), (219, 153)],
    ("sulfate", "reducers"): [(214, 130), (219, 113)],
}
KIND = {"fermenters": "organic", "sulfide": "h2s", "green_sulfur": "h2s", "purple_sulfur": "h2s", "sulfate": "so4"}
FROM_WATER = ("water", "reducers"), ("sulfate", "reducers")
FURTHER = ("green_sulfur", "sulfate"), ("purple_sulfur", "sulfate")


def draw(lang):
    light, green, purple, organic, ferm, red, meth, water = WORDS[lang]
    fig, ax = fs.canvas(H)
    mat(ax, np.random.default_rng(126))
    for k in (-1, 0, 1):
        yy = np.linspace(273, 239 if k else 184, 80)
        xx = 149 + k * 12 + 1.6 * np.sin((yy - 273) * 0.4)
        fs.route(ax, list(zip(xx, yy)), GOLD, width=0.87, halo="white", head=4.5)
    label(ax, 149, 283, light, 9, GOLD, ha="center", weight="bold")
    label(ax, 7, 233, green, 8, LEAF, weight="bold")
    label(ax, 7, 187, purple, 8, ROSE, weight="bold")
    label(ax, 8, 138, organic, 8, TEXT["organic"])
    basement(ax)
    for x, y, s in [(64, 67, ferm), (224, 71, red), (183, 15, meth)]:
        label(ax, x, y, s, 9, INK, ha="center", weight="bold")
    label(ax, 331, 275, water, 8, GOLD, ha="right")
    for pair, path in PATHS.items():
        color = GOLD if pair in FROM_WATER else TEXT.get(KIND.get(pair[1]), INK)
        fs.route(ax, path, color, dashed=pair in FURTHER, width=1.35, head=6)
    dot(ax, 316, 169, 1.65, TEXT["h2s"])
    for x, y, s, c in [
        (137, 95, "H_2", INK),
        (107, 30, "CO_2", INK),
        (262, 37, "CH_4", INK),
        (226, 232, "S^0", GOLD),
        (226, 186, "S^0", GOLD),
        (213, 142, "SO_4^{2-}", GOLD),
        (316, 140, "H_2S", TEXT["h2s"]),
    ]:
        label(ax, x, y, chem(s), 11, c, ha="center")
    return fig


if __name__ == "__main__":
    for lang in WORDS:
        fs.save(draw(lang), "ch4_mat_cross_section", lang)
