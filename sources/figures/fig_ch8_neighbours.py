"""Two oxygen probes, one depth. A qualitative composite, not a reconstruction.
Mügler et al. (2012), sections 2 and 4, see data/ch8_neighbours.csv.
The smooth profile is the single value a laterally uniform model can represent.
Sizes, counts and colours are symbolic. No numerical oxygen field is inferred.
"""
import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.patches import Circle, Rectangle, PathPatch, Polygon
from matplotlib.colors import to_rgb
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree

import figstyle as fs
from figstyle import FILL, INK, SOFT, TEXT, label, mix

WORDS = {
    'en': ('Organic particle', 'Water through a burrow', 'less oxygen', 'more oxygen',
           'same depth', 'oxygen', 'one value', 'depth', 'dissolved oxygen', 'microbes', 'mineral grains'),
    'ru': ('Частица органики', 'Вода течёт по норе', 'меньше кислорода', 'больше кислорода',
           'одна глубина', 'кислород', 'одно значение', 'глубина', 'кислород в воде', 'микробы', 'зёрна минералов'),
}
WIDTH, BED, TOP, FLOOR = 245, 193, 231, 25
LEVEL, TIPS = 143, (76, 158)
BLUE, SKY = TEXT['o2'], FILL['o2']
BUG, WALL = '#72AB97', '#295F58'
# A channel carrying water through the section and out of the picture.
WAY = np.array([(182, 207), (182, 186), (180, 161), (179, 144), (168, 109),
                (164, 77), (174, 56), (200, 51), (222, 68), (226, 96), (223, 125),
                (230, 161), (230, 191), (229, 211)])
S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(WAY, axis=0), axis=1))]
TUBE = CubicSpline(S, WAY, axis=0)
PATH = TUBE(np.arange(0, S[-1], .45))
TREE = cKDTree(PATH)


def line(ax, pts, ink, lw=.6, z=5, **kw):
    ax.plot(*np.asarray(pts).T, color=ink, lw=lw, zorder=z, **{'solid_capstyle': 'round', **kw})


def shape(ax, pts, face, edge, lw=.5, z=5):
    ax.add_patch(PathPatch(fs.smooth(pts, closed=True), fc=face, ec=edge, lw=lw, zorder=z))


def surface(x):
    return BED + 1.65*np.sin(x/12) + .75*np.sin(x/3.6) + .26*np.sin(x/1.2)


def wash(ax, rng):
    # A symbolic wash. Oxygen extends sideways from the flushed wall and recedes
    # beneath the organic deposit. Small highlights below mark oxygen explicitly.
    x, y = np.meshgrid(np.linspace(0, WIDTH, 735), np.linspace(FLOOR, TOP, 618))
    water = y > surface(x)
    dist = TREE.query(np.c_[x.ravel(), y.ravel()])[0].reshape(x.shape)
    shade = .5 + .5*np.tanh((y - 147 + 3*np.sin(x/14))/17)
    near = .5 + .5*np.tanh((30 - dist)/6)
    patch = .5 + .5*np.tanh((np.hypot((x - 44)*.84, y - 194) - 39)/8)
    shade = np.maximum(near, shade*patch)
    sand = np.array(to_rgb('#998572')) + .035*np.sin(x/17 + y/24)[:, :, None]
    blue = np.array(to_rgb(SKY))
    colors = sand + (blue - sand)*shade[:, :, None]
    colors[water] = np.array(mix(SKY, amount=.45)) + (y[water, None]-BED)/44 * (1 - np.array(mix(SKY, amount=.45)))
    ax.imshow(np.clip(colors, 0, 1), extent=(0, WIDTH, FLOOR, TOP), origin='lower',
              aspect='auto', interpolation='bilinear', zorder=1)
    layer = Rectangle((0, FLOOR), WIDTH, TOP - FLOOR, ec='none', fc='none')
    ax.add_patch(layer)
    p = rng.uniform([0, FLOOR], [WIDTH, BED], (4000, 2))
    dots = ax.scatter(*p.T, s=rng.gamma(1.05, .6, len(p)), c=rng.choice(['#523F34', '#FFFAE3'], len(p)),
                      alpha=.33, lw=0, zorder=2)
    dots.set_clip_path(layer)
    for left, right in [(0, 171), (193, 220)]:
        xx = np.linspace(left, right, 220)
        line(ax, np.c_[xx, surface(xx)], '#654D3C', .75)
    for _ in range(55):
        a, b = rng.uniform([2, 200], [WIDTH - 7, 227])
        line(ax, [(a, b), (a + rng.uniform(1, 5), b + .2)], 'white', .65, 3)


def grains(ax, rng):
    # Pack rounded, faceted grains of different sizes, leaving the channel and tips clear.
    packed = np.zeros((2500, 3))
    n = 0
    bounds = Rectangle((0, FLOOR), WIDTH, TOP - FLOOR, ec='none', fc='none')
    ax.add_patch(bounds)
    polys, fill, edges, strokes = [], [], [], []
    def add(pts, fc, ec='none', w=0):
        polys.append(pts)
        fill.append(fc)
        edges.append(ec)
        strokes.append(w)
    colors = ['#BC9165', '#CDA277', '#EAC994', '#E1B57D', '#B4A496', '#9E8871', '#DAC4A9']
    sites = rng.uniform([-3, FLOOR - 2], [WIDTH + 3, BED], (9900, 2))
    distance = TREE.query(sites)[0]
    for j, ((x, y), gap) in enumerate(zip(sites, distance)):
        r = (9.5 * np.exp(-j/1000) + 1.3) * rng.uniform(.72, 1.14)
        if gap < r + 11.6 or y + .85*r > surface(x):
            continue
        if np.hypot((x - 44)*.72, y - 195) < 19 + r:
            continue
        if y >= LEVEL - 4 - r and min(abs(x-t) for t in TIPS) < 3 + r:
            continue
        if np.any((x - packed[:n, 0])**2 + (y - packed[:n, 1])**2 < (packed[:n, 2] + r + .32)**2):
            continue
        packed[n] = (x, y, r)
        n += 1
        theta = np.linspace(0, 2*np.pi, 16, endpoint=False)
        rad = (.92 + .065*np.cos(3*theta + rng.uniform(0, 6)) + .05*np.sin(5*theta))*r
        v = rad * np.sin(theta)
        pts = np.c_[rad*np.cos(theta), v*rng.uniform(.66, .99)]
        a = rng.uniform(-.48, .48)
        pts = pts @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        c = rng.choice(colors)
        edge = mix(c, '#443322', .59)
        add(pts + (x, y), c, edge, .34)
        add(pts*.83 + (x - .058*r, y + .065*r), mix(c, amount=.23))
        if r > 3:
            add(pts[3:9]*.79 + (x - .09*r, y + .12*r), mix(c, amount=.62))
            add(pts[9:15]*.94 + (x, y), mix(c, edge, .35))
            for _ in range(int(r/2)):
                add(pts*.043 + rng.uniform(-.38, .38, 2)*r + (x, y), edge)
        # Discrete patches of attached cells, enlarged for visibility.
        if r > 5 and rng.random() < .32 and x < 145 and FLOOR + 14 < y < 175:
            for k in (3, 5, 7):
                a, b = pts[k] * (1 + 1.05/r) + (x, y)
                fs.cell(ax, fs.rod(a, b, 3.2, 1.5, theta[k] - np.pi/2, .08), BUG, z=7, edge=WALL)
    art = PolyCollection(polys, facecolors=fill, edgecolors=edges, linewidths=strokes, zorder=4)
    ax.add_collection(art)
    art.set_clip_path(bounds)
    return packed[:n]


def burrow(ax, rng):
    pts = PATH[PATH[:, 1] <= BED]
    for width, color in [(24, '#76563A'), (22.5, '#CBAC7F'), (19, '#9A7857'),
                         (17.5, SKY), (13.5, mix(SKY, amount=.35)), (8, mix(SKY, amount=.52))]:
        line(ax, pts, color, width, 6, solid_joinstyle='round', solid_capstyle='butt')
    # Fine, rough burrow lining.
    for t in np.arange(18, S[-1] - 18, 2.4):
        base, d = TUBE(t), TUBE(t, 1)
        normal = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        for side in (-1, 1):
            a, b = base + normal*rng.uniform(9.4, 10.9)*side
            ax.add_patch(Circle((a, b), rng.uniform(.34, 1.1), fc=rng.choice(['#7A5841', '#EDCC97']),
                                ec='none', zorder=7))
    # Flow through the burrow and diffusion from its wall into the pore beside the tip.
    for lo, hi in [(3, 42), (73, 110), (132, 175), (202, 249), (S[-1]-58, S[-1]-3)]:
        fs.route(ax, TUBE(np.linspace(lo, hi, 8)), BLUE, width=1.3, head=5.7, z=9)
    fs.arrow(ax, (178, 153), (162, 147), BLUE, width=1.1, head=4.5, halo='white', z=11)
    for t in np.arange(18, S[-1]-18, 8):
        d = TUBE(t, 1)
        normal = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        a, b = TUBE(t) + normal * rng.choice([-5, 5])
        oxygen(ax, a, b, .97)


def oxygen(ax, x, y, r):
    ax.add_patch(Circle((x, y), r, fc=BLUE, ec='white', lw=.43, zorder=8))


def particle(ax, rng):
    # Ragged detritus with fragments and a film of respiring microbes on the rim.
    theta = np.linspace(0, np.pi*2, 80, endpoint=False)
    for scale, face in [(1.02, '#D6B77D'), (.89, FILL['organic']), (.75, '#9D7446')]:
        r = scale*(1 + .07*np.sin(5*theta) + rng.normal(0, .055, len(theta)))
        shape(ax, np.c_[44 + 25*r*np.cos(theta), 194 + 16*r*np.sin(theta)], face, '#674833', .47, 8)
    for _ in range(115):
        t, r = rng.uniform(0, 2*np.pi), rng.uniform(.1, .95)
        a, b = 44 + 19*r*np.cos(t), 194 + 12*r*np.sin(t)
        fragment = rng.uniform(-2.2, 2.2, size=(3, 2)) + (a, b)
        ax.add_patch(Polygon(fragment, fc=rng.choice(['#5F3927', '#D6A75F', '#F6D6A2']), ec='none', zorder=9))
    for t in np.arange(.1, 2*np.pi, .218):
        a, b = 44 + 26*np.cos(t), 194 + 17.4*np.sin(t)
        angle = np.arctan2(17*np.cos(t), -26*np.sin(t))
        fs.cell(ax, fs.rod(a, b, 4.1, 2.2, angle, .1), BUG, edge=WALL, z=10)
    for a, b, angle in [(39, 196, .36), (49, 200, -.55), (54, 186, .2), (60, 195, .85)]:
        fs.cell(ax, fs.rod(a - 5, b, 8.6, 3.3, angle), '#F5CD78', edge='#4B3521', z=10)
        d = np.array([np.cos(angle), np.sin(angle)])
        for k in (-2, -1, 0, 1, 2):
            v = np.array([-d[1], d[0]]) * 1.3
            line(ax, [(a - 5, b) + d*k - v, (a - 5, b) + d*k + v], '#745533', .42, 11)


def profile(ax, words):
    # Qualitative profile, on the very same vertical axis as the scene.
    x0, x1 = 267, 333
    fs.arrow(ax, (x0, BED), (x1+11, BED), SOFT, head=4.8, width=.7)
    fs.arrow(ax, (x0, BED), (x0, FLOOR - 1), SOFT, head=4.8, width=.7)
    label(ax, 303, 207, words[5], 10, BLUE, ha='center', weight='bold')
    label(ax, x0 - 10, 78, words[7], 9, SOFT, rotation=90, ha='center')
    ys = np.linspace(BED, FLOOR + 10, 500)
    xs = x0 + (x1-x0)*np.exp((ys-BED)/43)
    line(ax, np.c_[xs, ys], BLUE, 2.1, 7)
    dot = np.interp(LEVEL, ys[::-1], xs[::-1])
    label(ax, dot + 10, LEVEL - 4, words[6].replace(' ', '\n'), 9, BLUE, weight='bold')
    for start, end in [(TIPS[0], TIPS[1]), (TIPS[1], dot)]:
        for color, w, z in [('white', 1.9, 12), (INK, .87, 13)]:
            line(ax, [(start, LEVEL), (end, LEVEL)], color, w, z, ls=(0, (2.3/w, 2.6/w)))
    ax.plot(dot, LEVEL, 'o', ms=6.9, mfc=BLUE, mec='white', mew=1, zorder=14)
    for a in TIPS:
        pts = [(3.3, TOP), (3.3, 213), (1.55, 202), (.56, LEVEL + 4), (0, LEVEL)]
        side = np.array(pts)
        ax.add_patch(Polygon(np.vstack([side, side[::-1]*[-1, 1]]) + (a, 0), fc='#F2F9FB', ec='#445762',
                             lw=.67, zorder=14))
        line(ax, [(a, TOP), (a, LEVEL)], INK, .74, 15)
        ax.plot(a, LEVEL, 'o', ms=7.6, mfc='white', mec=INK, mew=.85, zorder=16)
        if a == TIPS[1]:
            ax.plot(a, LEVEL, 'o', ms=5.5, mfc=BLUE, mec='none', zorder=17)


def draw(lang):
    w = WORDS[lang]
    fig, ax = fs.canvas(278)
    rng = np.random.default_rng(815)
    wash(ax, rng)
    rocks = grains(ax, rng)
    burrow(ax, rng)
    particle(ax, rng)
    for a, b in rng.uniform([2, 70], [WIDTH - 2, TOP - 3], (900, 2)):
        if b < 159 and TREE.query([a, b])[0] > 28:
            continue
        if TREE.query([a, b])[0] < 13 or np.hypot((a-44)*.78, b-194) < 34:
            continue
        if np.any(np.hypot(rocks[:, 0]-a, rocks[:, 1]-b) < rocks[:, 2] + 1.26):
            continue
        if b > BED and (abs(a - (b - 11)) < 3 or abs(a - 211) < 3 or a < 24):
            continue
        if min(abs(a-t) for t in TIPS) > 5 and rng.random() < .44:
            oxygen(ax, a, b, rng.uniform(.8, 1.45))
    profile(ax, w)
    label(ax, 3, 266, w[0], 9, TEXT['organic'], weight='bold')
    line(ax, [(18, 257), (18, 227), (29, 212)], TEXT['organic'], .72, 11)
    label(ax, 237, 266, w[1], 9, BLUE, weight='bold', ha='center')
    line(ax, [(211, 258), (211, 222), (187, 198)], BLUE, .72, 11)
    for i, t in enumerate(TIPS):
        label(ax, t, 242, w[2+i], 9, BLUE if i else INK, ha='center', weight='bold')
    label(ax, 256, LEVEL + 31, w[4], 8, SOFT, ha='center', rotation=90)
    for a, word in zip((21, 143, 238), w[8:]):
        label(ax, a, 11.5, word, 9)
    oxygen(ax, 12, 11.5, 2.1)
    fs.cell(ax, fs.rod(133, 11.5, 8, 3.5, .42, .07), BUG, edge=WALL)
    shape(ax, [(224, 10), (225, 15), (231, 14), (233, 11), (229, 8)], '#D8B68D', '#80654E')
    fs.save(fig, 'ch8_neighbours', lang)


for lang in WORDS:
    draw(lang)
