"""
Figure for Chapter 4: how the surface of a living mat becomes a band inside a
stone. Top: one modern way of growing, after Reid et al. 2000,
https://doi.org/10.1038/35023158 (sand settles on cyanobacteria; in a pause a
microbial film leaves a thin carbonate crust; new sand buries it). Bottom: a
separate, invented cut through a rock with features that Allwood et al. 2009,
https://doi.org/10.1073/pnas.0903323106, describe at Strelley Pool. Nothing is
drawn to scale or after a specimen.

Run:  python sources/figures/fig_ch4_stromatolite.py
"""

import numpy as np

import figstyle as fs
from ch2_plate import BLUE, dot, line, shape, wash
from ch3_plate import curve
from figstyle import HAIR, INK, SOFT, label, mix

WORDS = {
    "en": (
        ("Mat catches grains", "A thin crust forms", "More grains settle"),
        "carbonate",
        "buried crust",
        "Strelley Pool",
        "mineral bands",
        "traces of organic matter",
    ),
    "ru": (
        ("Мат задерживает песчинки", "Возникает тонкая корка", "Оседает новый песок"),
        "карбонат",
        "корка под песком",
        "Стрелли-Пул",
        "слои минералов",
        "следы органики",
    ),
}
H, B, W = 266, 136, 106
BROWN, DEEP, TEAL = "#64462F", "#425939", "#1A7173"
GRAINS = ["#D1AA73", "#F1D9AD", "#C5976B", "#EFD4A6", "#E3BA84", "#AB7955"]


def outline(x, y, r, turn, rng):
    a = np.linspace(0, 2 * np.pi, 8, endpoint=False) + turn
    s = r * rng.uniform(0.81, 1.15, len(a))
    return np.c_[x + s * np.cos(a), y + 0.77 * s * np.sin(a)]


def grain(ax, x, y, r, rng, col=None, z=5):
    colour = col or rng.choice(GRAINS)
    p = outline(x, y, r, rng.uniform(0, 2), rng)
    shape(ax, p, colour, mix(colour, BROWN, 0.7), 0.38, z=z, smooth=True)
    curve(
        ax,
        [(x - 0.51 * r, y + 0.14 * r), (x - 0.24 * r, y + 0.37 * r), (x + 0.16 * r, y + 0.39 * r)],
        mix(colour, amount=0.65),
        0.46,
        z=z + 0.2,
    )


def bed(x):
    return B + 28 + 11 * np.sin(0.028 * x + 0.11) + 1.5 * np.sin(0.14 * x) + 0.85 * np.cos(0.28 * x)


def sheet(ax, x, lower, upper, col, z):
    shape(ax, np.vstack((np.c_[x, upper], np.c_[x, lower][::-1])), col, z=z)


def live(ax, off, h, rng):
    """Filaments embedded in a translucent surface film."""
    x = np.linspace(0, W, 220)
    y = bed(x) + h
    sheet(ax, off + x, y - 3, y + 6 + 1.4 * np.sin(0.24 * x), "#759D7E", 9)
    line(ax, list(zip(off + x, y + 6 + 1.4 * np.sin(0.24 * x))), DEEP, 0.66, z=9)
    for i in range(10):
        xx = np.linspace(i * 10 + 0.95, i * 10 + 14, 12)
        xx = xx[xx < W - 1]
        yy = bed(xx) + h + 2 + 2.25 * np.sin(0.46 * xx + i * 0.69 + 0.91 * np.sin(i * 2))
        coords = np.c_[off + xx, yy]
        line(ax, coords, DEEP, 2.1, z=10)
        line(ax, coords, "#D6E4A8", 1.22, z=10.1)
        for j in range(2, len(coords) - 1, 2):
            axis = coords[j + 1] - coords[j - 1]
            n = np.array([-axis[1], axis[0]]) / np.linalg.norm(axis) * 0.94
            line(ax, [coords[j] - n, coords[j] + n], DEEP, 0.4, z=10.2)
    for _ in range(82):
        u = rng.uniform(1, W - 1)
        dot(ax, off + u, bed(u) + h + rng.uniform(-2, 4), rng.uniform(0.24, 0.63), DEEP, z=9.4)


def slice_at(ax, off, stage):
    x = np.linspace(0, W, 240)
    y = bed(x)
    rng = np.random.default_rng(108)
    wash(ax, off, B, off + W, H - 20, ["#9FCDDD", "#DAEDF1", "#FCFEFF"])
    for j in (5, 25, 55, 80) if stage == "trap" else (5, 97):
        a = B + 90 + 4 * np.sin(j)
        line(ax, [(off + j, a), (off + min(j + 12, 105), a)], "white", 0.84, z=2)
    # The same substrate and grains are retained in all views.
    sheet(ax, off + x, x * 0 + B, y + 4, "#D2AD83", 2)
    for i in range(4):
        yy = B + (y - B) * (0.05 + i * 0.13)
        sheet(ax, off + x, yy, yy + 1 + 0.47 * np.sin(0.15 * x + i), ["#AB8261", "#E2C49A"][i % 2], 3)
    for u, v in fs.scatter_points(rng, (3, W - 3, 3, 44), 5.7, lambda a, b: B + b < bed(a) - 4):
        grain(ax, off + u, B + v, rng.uniform(2.2, 3.8), rng)
    if stage == "trap":
        live(ax, off, 0, rng)
    seeds = np.random.default_rng(2345)
    for u in [5, 14, 23, 34, 44, 55, 66, 75, 84, 94, 102]:
        is_mark = u in (44, 55, 66)
        grain(
            ax, off + u, bed(u) + 0.5, 4.7 if is_mark else 3.2, seeds, "#B55225" if is_mark else None, z=11
        )
    if stage != "trap":
        rim = y + 6 + 0.58 * np.sin(0.38 * x)
        if stage == "cover":
            sheet(ax, off + x, rim + 2, y + 26, "#EBD6AE", 3)
            for u, v in fs.scatter_points(rng, (4, W - 4, 12, 24), 6.2):
                grain(ax, off + u, bed(u) + v, rng.uniform(2.4, 3.8), rng, z=7)
            live(ax, off, 26, rng)
        if stage == "pause":                 # the film of microbes in which the crust forms
            top = rim + 6.5 + 0.8 * np.sin(0.3 * x)
            sheet(ax, off + x, rim + 2, top, "#A9C3A2", 9)
            line(ax, list(zip(off + x, top)), DEEP, 0.55, z=9)
            for u in rng.uniform(1, W - 1, 70):
                dot(ax, off + u, np.interp(u, x, rim) + rng.uniform(3.8, 6), rng.uniform(0.3, 0.6), DEEP, z=9.4)
        # A pale microcrystalline carbonate seam with a dark rim.
        sheet(ax, off + x, rim - 1.6, rim + 3, "#FEFAE6", 12)
        for v in [-1.6, 3]:
            line(ax, list(zip(off + x, rim + v)), TEAL, 0.78, z=13)
        for u in np.arange(2, W - 1, 2.45):
            xx = off + u
            yy = bed(u) + 6 + 0.58 * np.sin(0.38 * u)
            line(ax, [(xx, yy - 0.52), (xx + rng.uniform(-0.75, 0.75), yy + 1.8)], "#B0BCA3", 0.48, z=13)
    if stage in ("trap", "cover"):
        for u, v in [(8, 73), (29, 91), (40, 78), (82, 84), (96, 66), (64, 74)]:
            if stage == "cover" and u > 33:
                continue
            if stage == "cover" and u == 29:
                u -= 7
            grain(ax, off + u, B + v + (7 if stage == "cover" and u == 8 else 0), 2.92, rng)
        for u in (12, 24 if stage == "cover" else 31):
            a = B + ((74 if stage == "cover" else 66) if u == 12 else 84)
            fs.arrow(
                ax, (off + u, a), (off + u, a - (7 if stage == "cover" else 12)), BLUE, width=0.77, head=4
            )


def fossil(ax):
    """Draw a separate broken slice with interrupted laminae and dark wisps.
    The bands are produced procedurally. They have no modern plate counterparts.
    """
    rim = np.array(
        [
            (4, 41),
            (16, 69),
            (21, 84),
            (43, 91),
            (65, 111),
            (94, 113),
            (108, 106),
            (133, 91),
            (155, 96),
            (183, 106),
            (210, 93),
            (220, 71),
            (233, 47),
            (223, 27),
            (195, 23),
            (179, 13),
            (137, 9),
            (116, 14),
            (83, 9),
            (36, 16),
            (19, 25),
        ]
    )
    shape(ax, rim + (3, -5), "#886644", BROWN, 0.63, z=1)
    for i in range(11, 19):
        u, v = rim[i : i + 2]
        shape(ax, [u, v, v + (3, -5), u + (3, -5)], ["#926B4C", "#BA8E65", "#68493B"][i % 3], z=2)
    clip = shape(ax, rim, "#C5A378", BROWN, 0.82, z=3)

    def surface(x, k):
        bump = 39 * np.exp(-(((x - 81 + 4 * np.sin(0.4 * k)) / 39) ** 2)) + 29 * np.exp(
            -(((x - 182) / 32) ** 2)
        )
        return (
            k
            + bump * (0.72 + 0.005 * k)
            + 2 * np.sin(x * 0.115 + k * 0.11)
            + 0.8 * np.sin(x * 0.29 + k * 0.21)
            + 0.53 * np.sin(x * 0.77 + k * 0.28)
        )

    rng = np.random.default_rng(172)
    x = np.linspace(1, 236, 600)
    bottom = -42.0
    while bottom < 112:
        height = rng.uniform(1.7, 6.6)
        top = bottom + height
        lo, hi = surface(x, bottom), surface(x, top)
        col = rng.choice(["#D3B68D", "#E6CAA0", "#92705A", "#BC8E61", "#AF8358", "#CEAA80", "#E5D2AF"])
        shape(ax, np.vstack((np.c_[x, hi], np.c_[x, lo][::-1])), col, "#906741", 0.32, z=4, clip_path=clip)
        line(ax, list(zip(x, lo + 0.37 * (hi - lo))), mix(col, amount=0.34), 0.6, z=5, clip_path=clip)
        bottom = top
    for _ in range(125):
        u = rng.uniform(0, 225)
        w = rng.uniform(1.2, 5.6)
        k = rng.uniform(-20, 94)
        xx = np.linspace(u, u + w, 10)
        yy = surface(xx, k)
        line(
            ax,
            list(zip(xx, yy)),
            rng.choice(["#664836", "#FCEBD0"]),
            rng.uniform(0.25, 0.68),
            z=5.5,
            alpha=0.7,
            clip_path=clip,
        )
    # Organic remnants along part of a former interface, not a row of cells.
    for a, b, k in [(11, 42, 38), (46, 104, 38), (110, 121, 38), (142, 182, 16), (190, 226, 16)]:
        xx = np.linspace(a, b, 120)
        yy = surface(xx, k)
        width = (np.sin(np.linspace(0, np.pi, len(xx))) ** 0.6) * (1 + 0.5 * np.cos(xx * 0.53))
        shape(
            ax,
            np.vstack((np.c_[xx, yy - width], np.c_[xx, yy + width][::-1])),
            "#483429",
            z=7,
            clip_path=clip,
        )
    px, py = rng.uniform(3, 234, 2400), rng.uniform(8, 115, 2400)
    ax.scatter(
        px,
        py,
        c=rng.choice(["#6C5038", "#FDF0DC"], len(px)),
        s=rng.uniform(0.05, 0.63, len(px)),
        alpha=0.5,
        lw=0,
        zorder=6,
        clip_path=clip,
    )
    shape(ax, rim, "none", BROWN, 0.78, z=9)
    return [(201, surface(201, 51)), (205, surface(205, 16))]


def draw(lang):
    stages, crust, buried, place, bands, remnants = WORDS[lang]
    fig, ax = fs.canvas(H)
    for i, stage in enumerate(("trap", "pause", "cover")):
        start = i * 122
        slice_at(ax, start, stage)
        label(ax, start + 53, H - 8, stages[i], 8, INK, ha="center", weight="bold")
        if i:
            fs.arrow(ax, (start - 14, B + 54), (start - 2, B + 54), SOFT, width=0.95, head=4.5)
            px = start + (65 if i == 2 else 58)
            py = bed(px - start) + 7
            label(ax, px, B + 87, buried if i == 2 else crust, 8, TEAL, ha="center", weight="bold")
            line(ax, [(px, B + 78), (px, py)], "white", 2.45, z=16)
            line(ax, [(px, B + 78), (px, py)], TEAL, 0.77, z=17)
            dot(ax, px, py, 1.7, TEAL, "white", 0.5, z=18)
    line(ax, [(0, 125), (350, 125)], HAIR, 0.57)
    points = fossil(ax)
    label(ax, 247, 101, place, 10, INK, weight="bold")
    for s, (x, y) in zip((bands, remnants), points):
        line(ax, [(x, y), (242, y)], "white", 2.42, z=11)
        line(ax, [(x, y), (242, y)], INK, 0.64, z=12)
        dot(ax, x, y, 1.68, INK, "white", 0.52, z=13)
        label(ax, 247, y, s, 8, INK)
    ax.set(xlim=(0, fs.WIDTH), ylim=(0, H))
    return fig


if __name__ == "__main__":
    for lang in WORDS:
        fs.save(draw(lang), "ch4_stromatolite", lang)
