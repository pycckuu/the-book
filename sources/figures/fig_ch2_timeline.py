"""
Chapter 2: the first billion years on one clock (published ages).

Earth and Mars share the time axis. Filled marks are measured ages of
materials, the open diamond is one model's date for the Moon-forming impact.
The small drawings are symbols, not sections of real samples.
"""

import numpy as np
from matplotlib.patches import Ellipse, PathPatch

import figstyle as fs
from ch2_plate import BLUE, DASH, RUST, WATER, crystal, dot, drop, line, shape, wash
from figstyle import HEAD, INK, SMALL, SOFT, label

# ages in billions of years, with their sources
SOLIDS = 4.567                  # Connelly et al. 2012, doi:10.1126/science.1226919
IMPACT, IMPACT_PM = 4.47, 0.03  # Jacobson et al. 2014, doi:10.1038/nature13172, one model
OLDEST = 4.404                  # Wilde et al. 2001, doi:10.1038/35051550
TRACE = 4.30                    # oldest clearly high d18O, see ch2_zircon_oxygen.csv
ARCHEAN = 4.031                 # International Chronostratigraphic Chart 2024/12
ISUA = (3.8, 3.7)               # Rosing 1999, doi:10.1126/science.283.5402.674; Schidlowski 1988, doi:10.1038/333313a0
VALLEYS = (4.0, 3.7)            # interval used in the chapter, Carr and Head 2010
REEF = 3.43                     # Allwood et al. 2006, doi:10.1038/nature04764
END = 3.4

LABELS = {
    "en": dict(
        solids="First solids", solids2="4.567 billion years ago,\ngrains in the disk around\nthe young Sun",
        impact="Moon-forming impact", impact2="about 4.47, one model",
        oldest="Oldest crystal", oldest2="zircon, 4.404",
        trace="Trace of water\nin zircon, from 4.3", isua="Isua", isua2="rocks 3.8 to 3.7\nIs the graphite in them\nas old as the rock?",
        reef="Layered reef", reef2="Strelley Pool, 3.43\nBuilt by microbes?",
        hadean="Hadean", archean="Archean", axis="billion years ago",
        mars="Mars: river valleys", mars2="water flowed, at least at times"),
    "ru": dict(
        solids="Первые твёрдые зёрна", solids2="4.567 млрд лет назад,\nв диске вокруг\nмолодого Солнца",
        impact="Удар и рождение Луны", impact2="около 4.47, одна модель",
        oldest="Древнейший кристалл", oldest2="циркон, 4.404",
        trace="След воды\nв цирконах, с 4.3", isua="Исуа", isua2="породы от 3.8 до 3.7\nСтолько же лет\nграфиту в них?",
        reef="Слоистый риф", reef2="Стрелли-Пул, 3.43\nРабота микробов?",
        hadean="Гадей", archean="Архей", axis="миллиардов лет назад",
        mars="Марс: речные долины", mars2="вода текла, хотя бы временами"),
}
Y = 82


def x(age):
    return 10 + (SOLIDS - age) * 328 / (SOLIDS - END)


def disk(ax, c, y):
    rng = np.random.default_rng(16)
    for k in (1, 0.83, 0.65, 0.49):
        ax.add_patch(Ellipse((c, y), 56 * k, 16 * k, angle=12, facecolor="none", edgecolor="#DBB478", linewidth=0.6, zorder=3))
    for k, (r, color) in enumerate(((10, "#FCE4A8"), (8, "#F5BB43"), (6.6, "#FFDC73"))):
        dot(ax, c, y, r, color, z=4 + k)
    for a, r in rng.uniform([0, 11], [np.pi * 2, 28], (65, 2)):
        dx = r * np.cos(a)
        dy = r * np.sin(a) * 0.3 + 0.21 * dx
        if dy < 0 or abs(dx) > 10:
            dot(ax, c + dx, y + dy, rng.uniform(0.36, 1.15), rng.choice(["#AA7044", "#D4A45C", "#795239"]))
    dot(ax, c + 17, y + 0.4, 2.4, "#9D764E")


def impact(ax, c, y):
    dot(ax, c, y, 15, "#E98841", RUST, 0.6, 6)
    dot(ax, c, y, 12, "#FFCF72", z=7)
    dot(ax, c, y, 10, "#AD5434", z=7)
    for i in (3, 7, 10):
        line(ax, [(c - 22 + i, y + 22), (c - 15 + i, y + 14)], "#E8A661", 0.8)
    dot(ax, c - 12, y + 13, 6, "#945336", RUST, 0.5, 8)
    shape(ax, np.array([[-8, 4], [-14, 6], [-9, 9], [-10, 16], [-6, 11], [3, 16], [-2, 10], [3, 6], [-4, 7]]) + (c, y), "#FFE5A1", z=9)
    for u, v, r in ((-14, 1, 1.2), (-21, 6, 0.86), (-4, 19, 0.78), (1, 20, 1), (8, 17, 1.43), (12, 19, 0.8), (-20, -2, 1.3)):
        dot(ax, c + u, y + v, r, "#D5793A")


def folded_rock(ax, c, y):
    clip = shape(ax, np.array([(-22, 8), (-15, 16), (15, 14), (22, 7), (18, -12), (-8, -16), (-20, -11)]) + (c, y),
                 "#A6ADB0", SOFT, 0.65)
    u = np.linspace(-25, 25, 80)
    for k in range(-6, 7):
        dark = k % 3 == 0
        line(ax, np.c_[c + u, y + 4 * k + 5 * np.sin(u / 6.5) + 0.15 * u], ("#4A4F55" if dark else "#D1D8D8" if k % 3 == 1 else "#7C868D"),
             1.7 if dark else 1.2, z=6, clip_path=clip)
    line(ax, np.array([(-22, 8), (-15, 16), (15, 14), (22, 7), (18, -12), (-8, -16), (-20, -11), (-22, 8)]) + (c, y), SOFT, 0.65, z=7)


def reef(ax, c, y):
    u = np.linspace(-26, 26, 300)
    for i in range(10):
        h = y - 14 + i * 1.35 + (1 + 0.03 * i) * (7 * np.exp(-((u + 17) / 6) ** 2) + 15 * np.exp(-((u + 1) / 7) ** 2)
                                                 + 10 * np.exp(-((u - 16) / 7) ** 2))
        shape(ax, [(c - 26, y - 16), *zip(c + u, h), (c + 26, y - 16)], ("#BD986C", "#E4C89E", "#DAC1A4")[i % 3], "#78563D", 0.54, 16 - i)


def valleys(ax, right):
    wash(ax, 0, 0, right, 50, ["#DEB592", "#F6E2CF", "#FFFFFF"])
    for cx, cy, r in ((15, 30, 7), (98, 31, 4), (80, 9, 7), (58, 40, 3), (10, 8, 3)):
        ax.add_patch(Ellipse((cx, cy), 2 * r, 1.45 * r, facecolor="#D5A784", edgecolor="#F4DEC8", linewidth=1))
    for points, width in (([(32, 48), (39, 34), (46, 28), (49, 18), (37, 9), (33, 0)], 3.3), ([(76, 48), (72, 35), (62, 29), (49, 18)], 1.9),
                          ([(103, 40), (83, 24), (68, 23), (62, 21), (49, 18)], 1.5), ([(4, 17), (15, 18), (32, 14), (43, 13)], 1.4),
                          ([(25, 39), (28, 30), (40, 22), (48, 21)], 1.4), ([(82, 45), (77, 35), (73, 33)], 1.1)):
        for dy, color, w, z in ((-0.9, "#FFF1E2", width + 1, 7), (0, "#915439", width, 8)):
            ax.add_patch(PathPatch(fs.smooth(np.array(points) + (0, dy)), edgecolor=color, linewidth=w, facecolor="none", zorder=z, capstyle="round"))


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(238)

    for a, b, color, name in ((SOLIDS, ARCHEAN, "#F7E5D1", t["hadean"]), (ARCHEAN, END, "#D9E8ED", t["archean"])):
        shape(ax, [(x(a), Y - 15), (x(b), Y - 15), (x(b), Y - 2), (x(a), Y - 2)], color, z=0)
        label(ax, (x(a) + x(b)) / 2, Y - 8.5, name, weight="bold", ha="center")
    line(ax, [(x(SOLIDS), Y), (x(END), Y)], INK, 0.85)
    for age in (4.5, 4.4, 4.3, 4.2, 4.1, 4.0, 3.9, 3.8, 3.7, 3.6, 3.5, 3.4):
        line(ax, [(x(age), Y - 15), (x(age), Y - 17)], SOFT)
        if round(age * 10) % 2 == 0:
            label(ax, x(age), Y - 23, f"{age:.1f}", SMALL, SOFT, ha="center")
    label(ax, 338, Y - 33, t["axis"], SMALL, SOFT, ha="right")

    def mark(age, path):
        line(ax, [(x(age), Y), *path], SOFT, 0.68)
        dot(ax, x(age), Y, 2.65, BLUE, "white", 0.5)

    mark(SOLIDS, [(x(SOLIDS), 203), (18, 211)])
    disk(ax, 33, 217)
    label(ax, 66, 230, t["solids"], HEAD, weight="bold")
    label(ax, 66, 209, t["solids2"], SMALL, SOFT)

    m = x(IMPACT)
    line(ax, [(m, Y), (m, 153)], RUST, 0.85, DASH)
    line(ax, [(x(IMPACT + IMPACT_PM), Y), (x(IMPACT - IMPACT_PM), Y)], RUST, 2)
    shape(ax, [(m - 3.7, Y), (m, Y + 3.7), (m + 3.7, Y), (m, Y - 3.7)], "white", RUST, 1.2, z=9)
    impact(ax, m, 165)
    label(ax, 66, 178, t["impact"], HEAD, RUST, weight="bold")
    label(ax, 66, 166, t["impact2"], SMALL, SOFT)

    mark(OLDEST, [(x(OLDEST), 137), (68, 137)])
    crystal(ax, 76, 137, 9, -0.32)
    label(ax, 90, 143, t["oldest"], HEAD, weight="bold")
    label(ax, 90, 131, t["oldest2"], SMALL, SOFT)

    line(ax, [(x(TRACE), Y), (x(TRACE), 101)], WATER, 0.85)
    dot(ax, x(TRACE), Y, 2.65, BLUE, "white", 0.5)
    drop(ax, x(TRACE), 105, 1.7)
    label(ax, x(TRACE) + 8, 105, t["trace"], SMALL, BLUE, weight="bold")

    a, b = x(ISUA[0]), x(ISUA[1])
    line(ax, [(a, Y), (b, Y)], BLUE, 3)
    line(ax, [(a, Y), (a, 112), (204, 128), (204, 194)], SOFT, 0.68)
    for c in (a, b):
        dot(ax, c, Y, 2.4, BLUE)
    folded_rock(ax, 212, 209)
    label(ax, 242, 230, t["isua"], HEAD, weight="bold")
    label(ax, 242, 209, t["isua2"], SMALL, SOFT)

    mark(REEF, [(x(REEF), 112), (318, 119)])
    reef(ax, 312, 136)
    label(ax, 280, 150, t["reef"], HEAD, weight="bold", ha="right")
    label(ax, 280, 134, t["reef2"], SMALL, SOFT, ha="right")

    valleys(ax, 112)
    a, b = x(VALLEYS[0]), x(VALLEYS[1])
    line(ax, [(a, 38), (b, 38)], RUST, 1.35, DASH)
    for c in (a, b):
        line(ax, [(c, 35), (c, 41)], RUST, 0.9)
    for c in (a, b):
        line(ax, [(c, 44), (c, 54)], RUST, 0.45, (0, (1, 2)), z=1)
    label(ax, 124, 24, t["mars"], HEAD, RUST, weight="bold")
    label(ax, 124, 12, t["mars2"], SMALL, SOFT)
    fs.save(fig, "ch2_timeline", lang)


if __name__ == "__main__":
    for language in LABELS:
        draw(language)
