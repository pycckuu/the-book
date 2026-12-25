"""
Chapter 10: an idealized hydrocarbon plume in a sandy aquifer (schematic).

A light petroleum product, less dense than water, sits in the pores around the
water table and feeds a dissolved plume below it. Each electron acceptor ends
in the zone that uses it; methane and iron(II) end in the aerobic fringe, where
they can be reoxidized. Zone edges are blurred on purpose: real zones overlap.
The source is an assumption of the drawing. Nothing here is calculated.
"""

import numpy as np
from matplotlib.patches import Circle, PathPatch, Polygon

import figstyle as fs
from figstyle import FILL, INK, SMALL, TEXT, WIDTH, chem, label, mix, route

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        source="light petroleum\nin the pores", table="water table", flow="groundwater\nflow",
        plume="dissolved\nplume", sand="sandy aquifer",
        core="sulfate reduction\nand methanogenesis", fe="iron\nreduction", no3="nitrate\nreduction",
        o2="aerobic\nfringe", back="can be reoxidized here"),
    "ru": dict(
        source="лёгкие нефтепродукты\nв порах", table="уровень грунтовых вод", flow="поток\nподземных\nвод",
        plume="растворённый\nшлейф", sand="песчаный водоносный горизонт",
        core="сульфатредукция\nи метаногенез", fe="восстановление\nжелеза", no3="восстановление\nнитрата",
        o2="аэробная\nкайма", back="здесь могут повторно окисляться"),
}

HEIGHT, CUT = 262, 24
LENS0, LENS1 = 56, 132                          # the oil along the water table
SAND, WET = "#F3E7CE", "#F2EFE6"
# zone: key, upstream end, downstream tip, depth of its middle, half-thickness
ZONES = [("o2", 45, 345, 60, 57), ("no3", 49, 286, 60, 42), ("fe", 53, 224, 59, 28), ("ch4", 57, 160, 57, 14)]
TINT = dict(o2=0.55, no3=0.58, fe=0.57, ch4=0.47)                 # keeps the zones apart in greyscale
TIP = 66                                        # depth of the plume axis at the tips


def table(x):
    """The water table falls gently in the direction of flow."""
    return 206 - 0.026 * np.asarray(x, float)


def ground(x):
    return 238 + 1.6 * np.sin(x / 31) + 1.0 * np.sin(x / 13 + 1)


def ease(u):
    u = np.clip(u, 0, 1)
    return u * u * (3 - 2 * u)


def zone_edges(x, zone):
    """Depth of the roof and floor of a zone below the water table."""
    _, a, b, middle, w = zone
    u = np.clip((x - a) / (b - a), 0, 1)
    half = w * u ** 0.26 * (1 - u) ** 0.52 / (1 / 3) ** 0.26 / (2 / 3) ** 0.52
    axis = middle + (TIP - middle) * u
    return (axis - half) * ease((x - 96) / 62), axis + half           # under the oil every zone starts at the oil


def plume(ax):
    s = 4                                                             # pixels per point
    xs, ys = np.meshgrid(np.arange(0, WIDTH, 1 / s), np.arange(0, HEIGHT, 1 / s))
    depth = table(xs) - ys
    image = np.zeros(xs.shape + (4,))
    for i, zone in enumerate(ZONES):
        roof, floor = zone_edges(xs, zone)
        above = np.where(roof < 1, 20, depth - roof + 7 * (1 - ease(roof / 6)))       # no blur against the oil
        inside = np.minimum(np.minimum(above, floor - depth), np.minimum(xs - zone[1], (zone[2] - xs) * 0.6))
        k = ease(inside / 7 + 0.42) * (depth > 0)
        color = np.array(mix(FILL[zone[0]], amount=TINT[zone[0]]))
        image[..., :3] = color if i == 0 else image[..., :3] * (1 - k[..., None]) + color * k[..., None]
        image[..., 3] = np.maximum(image[..., 3], k)
    ax.imshow(image, extent=(0, WIDTH, 0, HEIGHT), origin="lower", zorder=3, interpolation="bilinear")
    ax.set(xlim=(0, WIDTH), ylim=(CUT, HEIGHT))


def oil(ax, rng):
    """Dark liquid between pale sand grains, thin at both ends."""
    x = np.linspace(LENS0, LENS1, 160)
    u = (x - LENS0) / (LENS1 - LENS0)
    thick = np.sin(np.pi * u) ** 0.6
    top, low = table(x) + 6.4 * thick, table(x) - 4.6 * thick
    shape = PathPatch(fs.MPath(np.vstack([np.c_[x, top], np.c_[x, low][::-1]])), facecolor="#33261C", linewidth=0, zorder=5)
    ax.add_patch(shape)
    spots = fs.scatter_points(rng, (LENS0, LENS1, table(LENS1) - 7, table(LENS0) + 8), 2.45, tries=14000)
    grains = ax.scatter(*spots.T, s=rng.uniform(1.5, 3.1, len(spots)), color="#CDB588", linewidths=0, zorder=5.1)
    grains.set_clip_path(shape)


def sand(ax, rng, quiet):
    """Fine sand: denser and warmer above the water table."""
    gx, gy = rng.uniform(0, WIDTH, 9000), rng.uniform(0, 240, 9000)
    dry = gy > table(gx)
    keep = (gy < ground(gx) - 1.5) & (dry | (rng.random(len(gx)) < 0.55)) & (np.abs(gy - table(gx)) > 0.9)
    for a, b, c, d in quiet:
        keep &= ~((gx > a) & (gx < b) & (gy > c) & (gy < d))
    size = rng.uniform(0.15, 1.1, len(gx))
    for wet, color, alpha in ((False, "#B99A63", 0.75), (True, "#8D7C5C", 0.42)):
        ok = keep & (dry != wet)
        ax.scatter(gx[ok], gy[ok], s=size[ok], color=color, alpha=alpha, linewidths=0, zorder=3.5)


def draw(lang):
    t, rng = LABELS[lang], np.random.default_rng(4)
    fig, ax = fs.canvas(HEIGHT - CUT, CUT)
    x = np.linspace(-2, WIDTH + 2, 300)
    ax.fill_between(x, 0, ground(x), color=SAND, linewidth=0, zorder=1)
    ax.fill_between(x, 0, table(x), color=WET, linewidth=0, zorder=1.1)
    plume(ax)

    # land surface
    ax.plot(x, ground(x), color="#6E7F4E", linewidth=1.4, zorder=6)
    for gx in np.arange(3, WIDTH, 3.1):
        gy = float(ground(gx))
        for lean in (-1.2, 0.2, 1.3):
            ax.plot([gx, gx + lean + rng.uniform(-0.5, 0.5)], [gy, gy + rng.uniform(2.4, 5)], color="#7F9359",
                    linewidth=0.5, zorder=5.9)

    # words first, so that the sand can stay clear of them
    words = []

    def say(*args, **kw):
        words.append(label(ax, *args, **kw))

    blue = TEXT["o2"]
    name = dict(ha="center", weight="bold", size=SMALL + 0.2, color=INK)
    say(98, 167, t["core"], **name)
    say(193.5, 132.5, t["fe"], **name)
    say(255, 138, t["no3"], **name)
    say(315, 134, t["o2"], **name)
    say(141, 221, t["source"], size=SMALL, color="#3A2A1D")
    say(344, 207, t["table"], size=SMALL, color=blue, ha="right")
    say(3, 193, t["flow"], size=SMALL, color=blue, style="italic", va="top")
    say(344, 33, t["sand"], size=SMALL, color="#75603A", style="italic", ha="right")
    say(213, 189.5, t["back"], size=SMALL, color=INK)
    say(137, 149, chem("CH_4"), color="#1B1C1F", size=10, ha="center")
    say(170, 151, chem("Fe^{2+}"), color="#7E2E0E", size=10, ha="center")
    say(344, 82, t["plume"], size=SMALL + 0.4, color=INK, ha="right", weight="bold")
    chems = dict(size=10.5, ha="center")
    say(86, 48, chem("SO_4^{2-}"), color=TEXT["so4"], **chems)
    say(186, 48, chem("NO_3^{-}"), color=TEXT["no3"], **chems)
    say(262, 48, chem("O_2"), color=blue, **chems)
    fig.canvas.draw()
    inverse = ax.transData.inverted()
    quiet = []
    for w in words:
        if w.get_text():
            (a, c), (b, d) = inverse.transform(w.get_window_extent())
            quiet.append((a - 1.5, b + 1.5, c - 1, d + 1))
    sand(ax, rng, quiet)

    # the oil, and the water table drawn through it
    oil(ax, rng)
    ax.plot(x, table(x), color=blue, linewidth=1.1, zorder=5.5)
    ax.plot([LENS0 + 1.5, LENS1 - 1.5], [table(LENS0 + 1.5), table(LENS1 - 1.5)], color="#A9D3EE",
            linewidth=1.1, zorder=5.6)
    tx = 344 - fs.width_of(words[5]) - 9
    ax.add_patch(Polygon([(tx - 4, table(tx) + 6.6), (tx + 4, table(tx) + 6.6), (tx, table(tx) + 0.7)], closed=True,
                         facecolor="white", edgecolor=blue, linewidth=0.8, zorder=6))
    ax.plot([138, 122], [218, 207], color=INK, linewidth=0.6, zorder=6)
    ax.add_patch(Circle((122, 207), 1.1, facecolor=INK, edgecolor="white", linewidth=0.4, zorder=6.1))

    ax.plot([312, 303], [90, 106], color=INK, linewidth=0.6, zorder=6)
    ax.add_patch(Circle((303, 106), 1.1, facecolor=INK, edgecolor="white", linewidth=0.4, zorder=6.1))

    # groundwater enters from the left
    for y in (156, 126, 96):
        fs.arrow(ax, (4, y), (29, y - 0.7), blue, width=1.3)

    # acceptors arrive with the water and end in the zone that uses them
    kw = dict(width=1.4, halo="white")
    route(ax, [(89, 58), (94, 84), (95, 116), (92, 148)], TEXT["so4"], **kw)
    route(ax, [(191, 58), (200, 74), (206, 90), (208, 113)], TEXT["no3"], **kw)
    route(ax, [(264, 57), (270, 70), (277, 84), (280, 103)], blue, **kw)

    # reduced products end inside the aerobic fringe
    route(ax, [(137, 157), (154, 175), (184, 191)], TEXT["ch4"], **kw)
    route(ax, [(180, 157), (189, 170), (207, 182)], TEXT["fe"], **kw)

    fs.save(fig, "ch10_aquifer_rtm", lang)


for lang in LABELS:
    draw(lang)
