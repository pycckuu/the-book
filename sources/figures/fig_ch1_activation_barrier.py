"""
Chapter 1: an activation barrier drawn as a mountain landscape (schematic).

Height stands for Gibbs energy. Both trails join the same two places, so the
drop from reactants to products is one and the same; the enzyme only opens a
lower pass. Heights are drawn, not calculated, and the picture gives no rate.
"""

import numpy as np
from matplotlib.patches import Circle, PathPatch, Polygon
from matplotlib.path import Path as MPath

import figstyle as fs
from figstyle import INK, SMALL, SOFT, WIDTH, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        axis="Gibbs energy", start="reactants", end="products", high="without an enzyme", low="with the enzyme",
        barrier="activation\nbarrier", lower="lower\nbarrier", drop="the same net drop\non both trails"),
    "ru": dict(
        axis="энергия Гиббса", start="реагенты", end="продукты", high="без фермента", low="с ферментом",
        barrier="активационный\nбарьер", lower="барьер\nниже", drop="одинаковый перепад\nна обеих тропах"),
}

HEIGHT = 240
START, END = 76, 38                             # height of the two valleys
X0, X1 = 88, 290                                # where the trails part and meet again
PROTEIN = "#B4683C"
HIGH, LOW = "#4C5B68", "#8E4A22"                # trail colours: bare rock, enzyme
DROP = "#563965"                                # the energy change, same colour in the two pores figure
x = np.linspace(-2, WIDTH + 2, 900)


def ease(u):
    u = np.clip(u, 0, 1)
    return u * u * (3 - 2 * u)


def trail(top, height, sharp, shift):
    """A pass between the valleys: highest near x = top, at the given height."""
    base = START + (END - START) * ease((x - shift - X0) / (X1 - X0 - shift))
    u = np.where(x < top, (x - X0) / (2 * (top - X0)), 0.5 + (x - top) / (2 * (X1 - top)))
    bump = np.sin(np.pi * np.clip(u, 0, 1)) ** sharp
    lift = height - START
    for _ in range(30):                         # the maximum of base + bump sits a little beside top
        lift += height - (base + lift * bump).max()
    return base + lift * bump


BARE, ENZYME = trail(172, 214, 1.7, 0), trail(190, 122, 2.0, 0)
assert np.all(BARE >= ENZYME - 1e-6)            # the enzyme's trail never runs above the other one


def summit(y):
    return x[y.argmax()], y.max()


def below(ax, y):
    return PathPatch(MPath(np.vstack([np.c_[x, y], [(x[-1], 0), (x[0], 0)]])), transform=ax.transData)


def fill(ax, y, upper, lower, z):
    """Ground below the line y, graded from top to bottom."""
    t = np.linspace(0, 1, 200)[:, None, None]
    ramp = np.array(mix(lower, amount=0)) * (1 - t) + np.array(mix(upper, amount=0)) * t
    im = ax.imshow(ramp, extent=(0, WIDTH, 0, y.max()), origin="lower", aspect="auto", zorder=z)
    im.set_clip_path(below(ax, y))


def ridge(ax, rng, y, start, foot, width, color, alpha, z):
    """The shaded side of a spur: a crooked crest line and its shadow to the right."""
    crest = float(np.interp(start, x, y))
    n = 9
    t = np.linspace(0, 1, n)
    line = np.c_[start + (foot - start) * t, crest + 2 - (crest - 30) * t]
    line[1:, 0] += np.where(np.arange(1, n) % 2, 1, -1) * rng.uniform(1.2, 3.4, n - 1)
    far = line[::-1] + np.c_[width * t[::-1] ** 0.8 + 1, np.zeros(n)]
    shape = Polygon(np.vstack([line, far]), closed=True, transform=ax.transData)
    rows = np.linspace(0, HEIGHT, 480)
    tint = np.zeros((480, 1, 4))
    tint[..., :3] = mix(color, amount=0)
    tint[:, 0, 3] = alpha * ease((rows - 34) / 50)      # the shadow fades out towards the plain
    inside = (x >= line[0, 0] - 90) & (x <= line[-1, 0] + width + 90)
    rock = ax.imshow(np.where((rows[:, None] < y[inside])[..., None], tint, 0), zorder=z, origin="lower",
                     extent=(x[inside][0], x[inside][-1], 0, HEIGHT), aspect="auto", interpolation="nearest")
    rock.set_clip_path(shape)


def molecule(ax, px, py, r=4.0, apart=0.0, z=12):
    """The small molecule of Chapter 3: whole, stretched, or split in two."""
    for side, color in ((-1, "#D98C5F"), (1, "#F0C27B")):
        ax.add_patch(Circle((px + side * (0.9 * r + apart), py), r, facecolor=color,
                            edgecolor=mix(color, "#000000", 0.45), linewidth=0.7, zorder=z))


def enzyme(ax, px, py):
    """A symbolic protein that holds the molecule in a pocket."""
    outline = [(-17, 4), (-13, 14), (-9.5, 11), (-8.5, 4), (0, 1.5), (8.5, 4), (9.5, 11), (13, 14), (17, 4), (12, -6),
               (0, -8), (-12, -6)]
    ax.add_patch(PathPatch(fs.smooth(np.array(outline) + (px, py), closed=True), facecolor=mix(PROTEIN, amount=0.45),
                           edgecolor=mix(PROTEIN, "#000000", 0.2), linewidth=0.9, zorder=11))
    molecule(ax, px, py + 7.2, apart=0.4)


def spruce(ax, px, py, h, color, z):
    for k, (low, wide) in enumerate(((0.12, 0.30), (0.36, 0.23), (0.60, 0.15))):
        ax.add_patch(Polygon([(px - wide * h, py + low * h), (px + wide * h, py + low * h), (px, py + (low + 0.42) * h)],
                             closed=True, facecolor=mix(color, amount=0.07 * k), linewidth=0, zorder=z))
    ax.plot([px, px], [py - 0.6, py + 0.14 * h], color="#6B5138", linewidth=0.7, zorder=z)


def height_mark(ax, px, start, tip, color):
    """A climb or a drop, with the arrowhead at the end of the way."""
    way = 1 if start > tip else -1
    ax.plot([px, px], [start, tip + 4 * way], color="white", linewidth=3.4, zorder=8, solid_capstyle="butt")
    ax.plot([px, px], [start, tip + 4 * way], color=color, linewidth=1.6, zorder=9, solid_capstyle="butt")
    head = [(px, tip), (px - 3, tip + 7 * way), (px, tip + 5.6 * way), (px + 3, tip + 7 * way)]
    ax.add_patch(Polygon(head, closed=True, facecolor="white", edgecolor="white", linewidth=1.8, zorder=8))
    ax.add_patch(Polygon(head, closed=True, facecolor=color, linewidth=0, zorder=9.1))


def draw(lang):
    t, rng = LABELS[lang], np.random.default_rng(8)
    fig, ax = fs.canvas(HEIGHT)

    # sky and far, featureless ranges
    s = np.linspace(0, 1, 200)[:, None, None]
    sky = np.array(mix("#FCF6EA", amount=0)) * (1 - s) + np.array(mix("#D3E4EE", amount=0)) * s
    ax.imshow(sky, extent=(0, WIDTH, 40, HEIGHT), origin="lower", aspect="auto", zorder=0)
    for base, amp, tint, k in ((98, 13, "#E1E9ED", 1.0), (82, 10, "#D3DFE4", 2.3)):
        far = base + amp * (0.6 * np.sin(x / 31 + k) + 0.35 * np.sin(x / 13 + 2 * k) + 0.16 * np.sin(x / 5.3 + k))
        ax.fill_between(x, 0, far, color=tint, linewidth=0, zorder=0.5)

    # the massif, then the lower ridge in front of it; both start and end in the same valleys
    fill(ax, BARE, "#C3CDD3", "#DCE1E0", 2)
    top, peak = summit(BARE)
    for start, foot, wide in ((top, top + 2, 120), (top - 22, 116, 24), (top - 9, 143, 17), (top + 20, 224, 30)):
        ridge(ax, rng, BARE, start, foot, wide, "#8799A5", 0.36, 2.2)
    snow = x[(x > top - 26) & (x < top + 30)]
    low = peak - 25 + 4.5 * np.abs(((snow - top) / 4.2) % 2 - 1) * 2 - 0.10 * np.abs(snow - top)
    crest = np.interp(snow, x, BARE)
    ax.fill_between(snow, np.minimum(low, crest), crest, color="white", linewidth=0, zorder=2.4)
    fill(ax, ENZYME, "#CCDBB8", "#A9C294", 3)
    ex, pass_ = summit(ENZYME)
    for start, foot, wide in ((ex + 4, ex + 16, 60), (ex - 26, 140, 18), (ex + 44, 262, 26)):
        ridge(ax, rng, ENZYME, start, foot, wide, "#86A672", 0.30, 3.2)

    # a few trees, clear of trails, marks and words
    def open_ground(px, py):
        return py < np.interp(px, x, ENZYME) - 14 and not any(
            a < px < b and c < py < d for a, b, c, d in ((160, 250, 60, 140), (0, 90, 48, 90), (262, 350, 8, 50)))

    trees = fs.scatter_points(rng, (4, WIDTH - 4, 4, 100), 12.5, open_ground)
    for px, py in trees[trees[:, 1].argsort()[::-1]]:
        if rng.random() < 0.32:
            spruce(ax, px, py, rng.uniform(9, 13.5), "#6B9162", 4 - py / 1000)

    # the two trails
    on = (x >= 22) & (x <= X1 + 34)
    for y, color, z in ((BARE, HIGH, 5), (ENZYME, LOW, 5.5)):
        ax.plot(x[on], y[on], color="white", linewidth=3.8, zorder=z, solid_capstyle="round")
        ax.plot(x[on], y[on], color=color, linewidth=1.9, zorder=z + 0.1, solid_capstyle="round")

    # heights, all measured from the reactants' level
    guide = dict(color=INK, linewidth=0.7, linestyle=(0, (3, 2.4)), zorder=6)
    ax.plot([X0 - 6, 340], [START, START], **guide)
    ax.plot([28, top - 8], [peak, peak], **{**guide, "color": HIGH})
    height_mark(ax, 34, START + 1.5, peak, HIGH)
    height_mark(ax, ex, START, pass_ - 2, LOW)
    height_mark(ax, 330, START, END + 1.5, DROP)

    molecule(ax, 60, START + 5.2)
    molecule(ax, top, peak + 5.2, apart=0.4)
    enzyme(ax, ex, pass_ + 8.5)
    molecule(ax, 303, END + 5.2, apart=2.6)

    label(ax, 60, START - 9, t["start"], fs.BODY, INK, ha="center", weight="bold")
    label(ax, 303, END - 10, t["end"], fs.BODY, INK, ha="center", weight="bold")
    label(ax, 41, 158, t["barrier"], SMALL, HIGH)
    label(ax, top + 14, peak + 6, t["high"], fs.BODY, HIGH, weight="bold")
    label(ax, ex, pass_ + 36, t["low"], fs.BODY, LOW, ha="center", weight="bold")
    label(ax, ex - 6, 96, t["lower"], SMALL, LOW, ha="right")
    label(ax, 341, START + 14, t["drop"], SMALL, DROP, ha="right")
    label(ax, 336, (START + END) / 2, "$ΔG$", fs.BODY, DROP)
    ax.plot([11, 11], [START, 114], color=SOFT, linewidth=1.0, zorder=6)
    ax.plot([11, 11], [186, 208], color=SOFT, linewidth=1.0, zorder=6)
    ax.add_patch(Polygon([(11, 214), (8.6, 207), (11, 208.4), (13.4, 207)], closed=True, facecolor=SOFT, linewidth=0, zorder=6))
    label(ax, 11, 150, t["axis"], SMALL, SOFT, ha="center", rotation=90)
    fs.save(fig, "ch1_activation_barrier", lang)


for lang in LABELS:
    draw(lang)
