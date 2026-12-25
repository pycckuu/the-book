"""
Chapter 2: why three neighbours ended up so different (schematic).

To scale: the radii of the disks and the widths of the light beams (today's
sunlight per square metre). Everything below the dashed band is a mechanism,
not a dated history; no rate is shown.
"""

import numpy as np

import figstyle as fs
from ch2_plate import BLUE, GOLD, LIGHT, RUST, WATER, cloud, dot, drop, line, shape, wash
from figstyle import CHEM, HAIR, HEAD, INK, SMALL, SOFT, label, mix

# NASA planetary fact sheets: orbit (AU), radius (km), mass (Earth = 1), sunlight (W/m2)
PLANETS = ((0.72, 6051.8, 0.82, 2601), (1.00, 6371.0, 1.00, 1361), (1.52, 3389.5, 0.11, 586))
CENTERS = (57, 175, 293)
LABELS = {
    "en": dict(
        names=("Venus", "Earth", "Mars"), mass="{} of Earth’s mass", earth="mass of the Earth = 1",
        start="How much water and carbon each one started with is not known",
        causes=("If there was an ocean:\nmore vapor, more heat,\nstill more vapor",
                "Warmer: rain and rock\ntake up CO₂ faster,\nand it cools again",
                "Weaker gravity: gas escapes\nmore easily. In thin air\neven cold water can boil"),
        hydrogen="hydrogen\nescapes", uv="ultraviolet\nsplits water", volcano="CO₂", rock="CO₂ into rock", gas="gas escapes",
        now=("Dry, 460 °C, 92 bar", "Oceans, 15 °C, 1 bar", "Ice, −60 °C, 0.006 bar"), clue="Evidence",
        clues=("100 to 150 times more\ndeuterium in hydrogen\nthan on Earth", "a trace of water in\ncrystals 4.3 billion\nyears old",
               "too much heavy argon;\nmagnetized rocks;\ndry river valleys")),
    "ru": dict(
        names=("Венера", "Земля", "Марс"), mass="{} массы Земли", earth="масса Земли = 1",
        start="Сколько воды и углерода было у каждой вначале, неизвестно",
        causes=("Если был океан:\nбольше пара, жарче,\nещё больше пара",
                "Теплеет: дождь и породы\nбыстрее связывают CO₂,\nи снова холодает",
                "Притяжение слабее, газ\nуходит, воздух редеет:\nкипит и холодная вода"),
        hydrogen="водород\nуходит", uv="ультрафиолет\nрасщепляет воду", volcano="CO₂", rock="CO₂ в породу", gas="газ уходит",
        now=("Сухо, 460 °C, 92 bar", "Океаны, 15 °C, 1 bar", "Лёд, −60 °C, 0.006 bar"), clue="Свидетельства",
        clues=("дейтерия в водороде\nв 100–150 раз больше,\nчем на Земле", "след воды\nв кристаллах возрастом\n4.3 млрд лет",
               "избыток тяжёлого аргона,\nнамагниченные породы,\nсухие речные долины")),
}
HEIGHT, HALF = 392, 56


def globe(ax, i, c, y, r):
    """Invented clouds, continents and craters, clipped to a shaded sphere."""
    base = ("#EABA69", "#6797BA", "#D3885D")[i]
    clip = dot(ax, c, y, r, base, z=4)

    def patch(points, color, z=5):
        shape(ax, np.array(points) * r + (c, y), color, z=z, smooth=True, clip_path=clip)

    if i == 0:
        for j, h in enumerate((-0.91, -0.7, -0.49, -0.35, -0.11, 0.16, 0.29, 0.58, 0.73)):
            a = 0.12 if j % 2 else 0.06
            patch([(-1.3, h), (-0.5, h + 0.02), (0.12, h - 0.09), (0.57, h), (0.88, h + 0.17), (1.2, h + 0.2), (0.92, h + 0.1 - a),
                   (0.4, h - 0.09 - a), (0.02, h - 0.1 - a), (-0.57, h - 0.4 * a - 0.08), (-1.3, h - 0.14)], ("#E2A253", "#FBDFA0", "#FFF1C9")[j % 3])
    elif i == 1:
        for points in ([(-1, 0.52), (-0.59, 0.77), (-0.4, 0.64), (-0.05, 0.63), (-0.22, 0.44), (-0.41, 0.37), (-0.5, 0.18), (-0.4, 0.05),
                        (-0.22, -0.03), (-0.42, -0.01), (-0.69, 0.13), (-0.76, 0.32)],
                       [(-0.4, 0.01), (-0.18, -0.05), (-0.08, -0.18), (0.1, -0.22), (0.03, -0.39), (-0.19, -0.59), (-0.29, -0.83),
                        (-0.34, -0.6), (-0.33, -0.36), (-0.49, -0.18)],
                       [(0.42, 0.23), (0.25, 0.03), (0.4, -0.17), (0.57, -0.19), (0.69, -0.45), (0.85, -0.37), (1.2, 0.17), (0.76, 0.19)],
                       [(0.29, 0.44), (0.5, 0.63), (0.7, 0.82), (1.07, 0.6), (0.98, 0.08), (0.54, 0.32), (0.39, 0.28)]):
            patch(points, "#ABBA88")
        patch([(0.44, 0.16), (0.33, 0.03), (0.62, -0.03), (0.97, 0.03), (0.8, 0.17)], "#E1C28E")
        patch([(-0.81, -0.77), (-0.26, -0.98), (0.16, -0.85), (0.91, -0.77), (0, -1.3)], "#EAF5FA")
        for x, h in ((-0.52, 0.47), (0.11, 0.76), (0.72, 0.55), (-0.8, -0.4), (0.45, -0.58), (0.04, 0.04)):
            patch([(x - 0.54, h - 0.1), (x - 0.25, h + 0.056), (x, h + 0.07), (x + 0.19, h - 0.02), (x + 0.52, h), (x + 0.21, h - 0.1),
                   (x - 0.11, h + 0.008)], "#E0EFF7", 6)
    else:
        patch([(-0.94, -0.5), (-0.53, -0.42), (-0.29, -0.1), (0.26, -0.17), (0.42, 0.11), (0.96, 0.18), (0.66, -0.32), (0.46, -0.38),
               (0.27, -0.63), (-0.15, -0.5), (-0.48, -0.64)], "#AA5439")
        patch([(-0.65, 0.85), (0.04, 0.72), (0.72, 0.83), (0.2, 1.3), (-0.42, 1.1)], "#E7EFF1")
        for u, v, k in ((-0.5, 0.31, 0.16), (-0.24, 0.53, 0.08), (0.45, -0.5, 0.23), (0.56, 0.39, 0.09), (-0.18, -0.78, 0.09)):
            dot(ax, c + u * r, y + v * r, k * r, "#BC693E", "#E29C73", 0.55, 5, clip_path=clip)
    a, b = np.meshgrid(*([np.linspace(-1, 1, 320)] * 2))
    light = np.clip(-0.32 * a + 0.55 * b + 0.77 * np.sqrt(np.clip(1 - a * a - b * b, 0, 1)), 0, 1)
    shade = np.zeros((*a.shape, 4))
    shade[:, :, :3] = mix("#142435", amount=0)
    shade[:, :, 3] = 0.46 * (1 - light) ** 1.35
    ax.imshow(shade, extent=(c - r, c + r, y - r, y + r), origin="lower", aspect="auto", zorder=7, clip_path=clip)
    dot(ax, c, y, r, "none", mix(base, INK, 0.45), 0.55, 8)


def beam(ax, c, width, top, tip):
    w = width / 2
    shape(ax, [(c - w, top), (c + w, top), (c + w, tip + 5), (c + w + 2, tip + 5), (c, tip), (c - w - 2, tip + 5), (c - w, tip + 5)], "#F1C659", z=2)


def molecule(ax, x, y, turn):
    for k in (turn - 0.91, turn + 0.91):
        dot(ax, x + 3 * np.cos(k), y + 3 * np.sin(k), 1.6, "white", INK, 0.55, 9)
    dot(ax, x, y, 2.4, WATER, BLUE, 0.4, 10)


def scene(ax, i, c, low, high, t):
    a, b = c - HALF, c + HALF
    wash(ax, a, low, b, high, (("#F9D7A6", "#FFEDCC", "#FFFFFF"), ("#C0DDED", "#E0EDF2", "#FFFFFF"), ("#F2DBCA", "#F3F4F6", "#FFFFFF"))[i])
    if i == 0:
        u = np.linspace(0, 1, 140)
        for j in range(2):
            line(ax, np.c_[a + 4 + u * 34, low + 53 - 10 * j - 9 * u + 1.55 * np.sin(8 * np.pi * u)], LIGHT, 1.2)
            fs.arrow(ax, (a + 37, low + 44.2 - 10 * j), (a + 42, low + 43 - 10 * j), LIGHT, head=3.8)
        for x, y, turn in ((-9, 40, 4), (-13, 27, 2), (-36, 22, 1), (6, 25, 5), (24, 21, 2), (43, 26, 0)):
            molecule(ax, c + x, low + y, turn)
        for x, y in ((8, 40), (17, 49), (6, 53), (26, 40)):
            dot(ax, c + x, low + y, 1.9, "white", INK, 0.6, 10)
        fs.arrow(ax, (c + 14, low + 58), (c + 22, low + 77), INK, bend=-0.07, head=5, dashed=True)
        label(ax, b - 3, low + 64, t["hydrogen"], SMALL, ha="right")
        label(ax, a + 3, low + 66, t["uv"], SMALL, GOLD)
        for j, color in enumerate(("#D99561", "#AE633C")):
            q = 5 * j
            shape(ax, [(a, low), (a, low + 13 - q), (a + 15, low + 17 - q), (a + 30, low + 11 - q), (a + 53, low + 12 - q), (a + 76, low + 18 - q),
                       (a + 86, low + 15 - q), (b, low + 11 - q), (b, low)], color, z=5 + j)
    elif i == 1:
        cloud(ax, [(c + u, low + v, r) for u, v, r in ((-18, 60, 6), (-9, 63, 8), (3, 64, 9), (14, 61, 7), (-3, 59, 8))])
        for x, y in ((-12, 46), (-5, 40), (3, 47), (9, 39), (-1, 32), (14, 48)):
            drop(ax, c + x, low + y, 0.75)
        rock = [(c - 16, low), (c - 8, low + 14), (c + 5, low + 23), (c + 14, low + 25), (c + 24, low + 32), (c + 34, low + 46), (c + 42, low + 46),
                (c + 49, low + 34), (b, low + 28), (b, low)]
        shape(ax, rock, "#A98566", "#765A43", 0.5, 7)
        shape(ax, [(c - 6, low), (c + 8, low + 13), (c + 26, low + 19), (b, low + 14), (b, low)], "#C2A080", z=7.2)
        wash(ax, a, low, c - 2, low + 13, ["#5686A8", "#A2C5D8"], z=6)
        shape(ax, [(c + 34, low + 46), (c + 42, low + 46), (c + 40, low + 43), (c + 36, low + 43)], "#C4532C", z=8)
        for x, y, r in ((39, 51, 3), (42, 57, 3.8), (40, 64, 4.4)):
            dot(ax, c + x, low + y, r, "#C9CDD0", z=8)
        label(ax, c + 40, low + 76, t["volcano"], SMALL, ha="center")
        fs.arrow(ax, (c + 24, low + 56), (c + 18, low + 28), INK, head=5, bend=0.12)
        label(ax, c + 21, low + 7, t["rock"], SMALL, "#15191C", ha="center", weight="bold")
    else:
        for x, y in ((-38, 41), (-19, 53), (-19, 38), (-8, 60), (2, 45), (32, 55), (3, 62), (16, 46), (40, 37), (-43, 57)):
            dot(ax, c + x, low + y, 1.3, mix(SOFT, amount=0.22))
        for x, y, dx in ((-28, 50, -8), (20, 58, 9)):
            fs.arrow(ax, (c + x, low + y), (c + x + dx, low + 77), INK, bend=0.1, head=5, dashed=True)
        label(ax, c - 2, low + 74, t["gas"], SMALL, ha="center")
        shape(ax, [(a, low), (a, low + 24), (a + 10, low + 34), (c - 39, low + 25), (c - 21, low + 17), (c + 9, low + 14), (c + 33, low + 21),
                   (c + 47, low + 32), (b, low + 28), (b, low)], "#BA704D")
        shape(ax, [(a, low + 11), (a, low + 20), (c - 20, low + 10), (c + 11, low + 8), (b, low + 23), (b, low + 14), (c + 20, low + 3), (c - 16, low + 4)], "#DA9162")
        shape(ax, [(c - 38, low + 24), (c - 8, low + 22), (c + 30, low + 23), (c + 37, low + 24), (c + 17, low + 16), (c - 15, low + 14)], "#E6F3FA", WATER, 0.55, 8)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT - 28, 28)
    wash(ax, 0, 320, 350, HEIGHT, ["white", "#FFF7DD", "#FDEFC3"])
    for i, (c, (orbit, radius, mass, light)) in enumerate(zip(CENTERS, PLANETS)):
        r = 29 * radius / PLANETS[1][1]
        label(ax, c, 382, f"{t['names'][i]}, {orbit:.2f} AU", HEAD, ha="center", weight="bold")
        label(ax, c, 369, f"{light} " + r"$\mathrm{W/m^{2}}$", CHEM - 0.5, GOLD, ha="center")
        beam(ax, c, 24 * light / PLANETS[1][3], 360, 303 + r + 3)
        globe(ax, i, c, 303, r)
        label(ax, c, 265, t["earth"] if i == 1 else t["mass"].format(mass), color=SOFT, ha="center")
        label(ax, c, 218, t["causes"][i], ha="center", weight="bold")
        scene(ax, i, c, 107, 198, t)
        label(ax, c, 95, t["now"][i], color=(RUST, BLUE, RUST)[i], ha="center", weight="bold")
        label(ax, c, 46, t["clues"][i], SMALL, INK, ha="center")
    shape(ax, [(2, 239), (348, 239), (348, 254), (2, 254)], "#FFFFFF", SOFT, 0.8, 3, linestyle=(0, (3, 2)))
    label(ax, 175, 246.3, t["start"], ha="center", weight="bold")
    line(ax, [(1, 84), (349, 84)], HAIR, 0.6)
    label(ax, 175, 73, t["clue"], HEAD, INK, ha="center", weight="bold")
    fs.save(fig, "ch2_three_planets", lang)


if __name__ == "__main__":
    for language in LABELS:
        draw(language)
