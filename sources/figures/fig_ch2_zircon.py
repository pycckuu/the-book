"""
Chapter 2: how a crystal from magma can carry a trace of water.

Top: a possible history, schematic. Bottom: published oxygen isotope ratios of
zircons from the Jack Hills against their age (data/ch2_zircon_oxygen.csv).
"""

import numpy as np

import figstyle as fs
from ch2_plate import BLUE, RUST, WATER, crystal, dot, line, shape, table, wash
from figstyle import HAIR, HEAD, INK, SMALL, SOFT, label, mix

MANTLE, MANTLE_PM = 5.3, 0.6    # zircon in equilibrium with the mantle, 2 sigma; Valley et al. 2005, doi:10.1007/s00410-005-0025-8
LABELS = {
    "en": dict(
        steps=("Water alters rock\nnear the surface", "Later some of that\nrock may melt", "Zircon grows\nin the melt"),
        band="usual for zircon\nfrom the mantle", above="more oxygen-18:\na possible trace of water", oldest="oldest\ncrystal",
        first="4.3: measured\n7 times", x="age of the crystal, billion years", y=r"$\mathrm{δ^{18}O}$, ‰ VSMOW"),
    "ru": dict(
        steps=("Вода изменяет породу\nу поверхности", "Позже часть этой породы\nможет расплавиться", "В расплаве растёт\nкристалл циркона"),
        band="обычно для циркона\nиз мантии", above="больше кислорода-18:\nвозможный след воды", oldest="древнейший\nкристалл",
        first="4.3: измерен\n7 раз", x="возраст кристалла, млрд лет", y=r"$\mathrm{δ^{18}O}$, ‰ VSMOW"),
}
LEFT, RIGHT, BOTTOM, TOP = 34, 342, 30, 184
OLD, YOUNG, LOW, HIGH = 4.43, 3.89, 2.5, 9.0


def x(age):
    return LEFT + (OLD - age) * (RIGHT - LEFT) / (OLD - YOUNG)


def y(d18o):
    return BOTTOM + (d18o - LOW) * (TOP - BOTTOM) / (HIGH - LOW)


def history(ax, words, base):
    """Three vignettes; no real place or sample."""
    def up(points):
        return [(a, b + base - 131) for a, b in points]

    wash(ax, 0, base, 102, base + 63, ["#DED6C7", "#E2F0F6", "#FFFFFF"])
    wash(ax, 0, base + 6, 102, base + 43, ["#79A9C6", "#BDD9E8"], 1)
    for a, b, w in ((6, 170, 11), (31, 166, 19), (60, 171, 15), (72, 165, 11), (12, 161, 9)):
        line(ax, up([(a, b), (a + w, b)]), "white", 0.75, z=2)
    body = shape(ax, up([(0, 156), (8, 158), (25, 154), (36, 158), (48, 157), (60, 152), (70, 153), (90, 161), (102, 162), (102, 131), (0, 131)]),
                 "#C8B192", z=3)
    for h, color in ((151, "#E5CDB2"), (145, "#A78163"), (136, "#876950")):
        shape(ax, up([(0, h), (40, h - 3), (68, h - 7), (102, h + 3), (102, 131), (0, 131)]), color, z=4, clip_path=body)
    for i, (a, h) in enumerate(((18, 156), (37, 158), (59, 153), (86, 159))):
        crack = up([(a - 1, h), (a + 3, h - 6), (a - 1, h - 10), (a + 6, 133)])
        line(ax, crack, "#EFE7CF", 4, z=5)
        line(ax, crack, WATER, 1.35, z=6)
        line(ax, [crack[2], *up([(a - 6, h - 10), (a - 10, h - 14)])], WATER, 0.8, z=6)
        if i in (0, 2):
            fs.arrow(ax, *up([(a - 1, h + 11), (a, h - 1)]), BLUE, head=4.5, width=0.95, bend=-0.1)

    wash(ax, 126, base, 226, base + 63, ["#C7AB95", "#E5DAD1", "white"])
    shape(ax, up([(127, 136), (139, 154), (150, 157), (165, 163), (178, 161), (193, 165), (208, 158), (224, 138), (211, 133), (182, 132), (156, 133)]),
          "#DF8853", "#AE5630", 0.65, 5, True)
    shape(ax, up([(136, 138), (151, 153), (170, 159), (187, 156), (201, 160), (216, 139), (191, 144), (162, 138)]), "#F8BF72", z=6, smooth=True)
    for a, b, k in ((148, 173, 7), (157, 155, 4), (184, 149, 3), (195, 173, 5), (211, 165, 3)):
        shape(ax, up(np.array([[-1, 0.35], [-0.3, 1], [1, 0.55], [0.55, -0.77], [-0.6, -1]]) * k + (a, b)), "#DFCEB1", "#664630", 0.52, 8)
        line(ax, up([(a - k * 0.7, b + k * 0.48), (a, b), (a + 0.19 * k, b - 0.8 * k)]), WATER, 0.7, z=9)
    fs.arrow(ax, *up([(169, 177), (170, 156)]), RUST, bend=0.13, head=5)

    wash(ax, 250, base, 350, base + 63, ["#D9936B", "#FCE2B5", "white"])
    for a, b, k, turn in ((274, 158, 8, 0.64), (326, 147, 6, -0.63), (302, 157, 14, -0.25), (337, 169, 4, 0.65)):
        crystal(ax, a, b + base - 131, k, turn)
    for a in (105, 229):
        fs.arrow(ax, *up([(a, 154), (a + 18, 154)]), INK, head=5, width=0.95)
    for a, text in zip((51, 176, 300), words):
        label(ax, a, base + 63, text, ha="center", weight="bold")


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(278)
    history(ax, t["steps"], 200)

    spots = table("ch2_zircon_oxygen")
    age = np.array([float(r["age_Ma"]) / 1000 for r in spots])
    d18o = np.array([float(r["d18O_permil"]) for r in spots])
    analyses = np.array([int(r["analyses"]) for r in spots])
    shape(ax, [(LEFT, y(MANTLE - MANTLE_PM)), (RIGHT, y(MANTLE - MANTLE_PM)), (RIGHT, y(MANTLE + MANTLE_PM)), (LEFT, y(MANTLE + MANTLE_PM))], "#E9E4DC", z=0)
    for v in range(3, 10):
        line(ax, [(LEFT, y(v)), (RIGHT, y(v))], HAIR, 0.4, z=0.5)
        label(ax, LEFT - 5, y(v), str(v), SMALL, SOFT, ha="right")
    for v in (4.4, 4.3, 4.2, 4.1, 4.0, 3.9):
        line(ax, [(x(v), BOTTOM), (x(v), BOTTOM - 2.5)], SOFT)
        label(ax, x(v), BOTTOM - 8, f"{v:.1f}", SMALL, SOFT, ha="center")
    line(ax, [(LEFT, BOTTOM), (RIGHT, BOTTOM)], SOFT)
    label(ax, (LEFT + RIGHT) / 2, 8, t["x"], ha="center")
    label(ax, 9, (BOTTOM + TOP) / 2, t["y"], fs.CHEM - 0.7, rotation=90, ha="center")

    inside = (d18o > LOW) & (d18o < HIGH)
    high = d18o > round(MANTLE + MANTLE_PM, 2)
    for group, color, z in ((inside & ~high, "#8B7E70", 5), (inside & high, WATER, 6)):
        ax.scatter(x(age[group]), y(d18o[group]), s=7.5, facecolor=color, edgecolor="white", linewidth=0.3, alpha=0.85, zorder=z)
    print(f"{inside.sum()} of {len(age)} spots drawn, {high.sum()} above the mantle band; older than 4.3 Ga: "
          f"{high[age > 4.3].sum()} of {(age > 4.3).sum()}")

    old = np.argmax(age)
    first = np.flatnonzero((np.abs(age - 4.299) < 1e-6) & (analyses == 7))[0]
    for k, color in ((old, "#5E5144"), (first, BLUE)):
        dot(ax, x(age[k]), y(d18o[k]), 3.6, "none", color, 1, z=9)
    label(ax, x(age[old]) - 6, y(3.55), t["oldest"], SMALL, "#5E5144", weight="bold")
    line(ax, [(x(age[old]), y(d18o[old]) - 4), (x(age[old]), y(3.95))], "#5E5144", 0.6)
    label(ax, x(age[first]) - 7, y(d18o[first]) + 11, t["first"], SMALL, BLUE, weight="bold", ha="right", halo="white")
    label(ax, LEFT + 4, y(8.45), t["above"], color=BLUE, weight="bold", halo="white")
    label(ax, x(4.262), y(3.5), t["band"], SMALL, "#5E5144", halo="white")
    line(ax, [(x(4.275), y(3.9)), (x(4.29), y(4.85))], "#5E5144", 0.6)
    fs.save(fig, "ch2_zircon", lang)


if __name__ == "__main__":
    for language in LABELS:
        draw(language)
