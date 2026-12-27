"""One borehole, two scales. See data/ch9_mponeng.csv.

The section locates the sample, it is not a map of the workings. The lens
brings proposed sources together to show the chemistry, not their positions.
Pairs and diamonds follow the hydrogen and sulfate key of Chapter 3.
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, Ellipse, PathPatch, Polygon, Rectangle
from PIL import Image
from scipy.ndimage import map_coordinates
from scipy.spatial import Voronoi

import figstyle as fs
from figstyle import INK, SOFT, FILL, TEXT, mix, label, chem

fs.DPI = 360                  # full-color plate: 360 dpi keeps the file light

with Path(__file__).with_name('data').joinpath('ch9_mponeng.csv').open() as f:
    SAMPLES = list(csv.DictReader(row for row in f if not row.startswith('#')))

BLUE, GOLD, JADE = '#214D70', TEXT['so4'], '#125451'
STEEL, LIGHT = '#353E43', '#FFEFAC'
CX, CY, R = 232, 123, 112
GROUND = 255


def line(ax, points, c, w=.55, z=5, **kw):
    ax.plot(*np.array(points).T, lw=w, c=c, solid_capstyle='round',
            solid_joinstyle='round', zorder=z, **kw)


def poly(ax, points, c, edge='none', w=.45, z=5, **kw):
    return ax.add_patch(Polygon(points, fc=c, ec=edge, lw=w, joinstyle='round', zorder=z, **kw))


def rect(ax, x, y, w, h, c, z=5):
    ax.add_patch(Rectangle((x, y), w, h, fc=c, ec='none', zorder=z))


def disk(ax, x, y, r, c, edge='none', w=.5, z=6, **kw):
    return ax.add_patch(Circle((x, y), r, fc=c, ec=edge, lw=w, zorder=z, **kw))


def wash(ax, rgb, bounds, z):
    return ax.imshow(np.clip(rgb, 0, 1), origin='lower', extent=bounds, interpolation='bilinear',
                     aspect='auto', zorder=z)


def blend(a, b, t):
    t = np.clip(t, 0, 1)[..., None]
    return np.array(a) * (1-t) + np.array(b) * t


def noise(rng, x, y, sx, sy):
    points = np.broadcast_arrays(y/sy, x/sx)
    return map_coordinates(rng.normal(size=(90, 150)), points, mode='wrap', order=1)


def surface(ax, rng):
    """Late light, several ridges and sparse, wind-shaped crowns."""
    x = np.linspace(0, 350, 1400)
    y = np.linspace(GROUND, 320, 260)[:, None]
    sky = blend(to_rgb('#FFEAC5'), to_rgb('#98C0D4'), (y-274)/48)
    light = np.exp(-((x-287)**2+(y-290)**2)/2500)
    sky = blend(sky, to_rgb('#FFDB96'), light*.95)
    cloud = noise(rng, x, y, 22, 2.4) + .35 * noise(rng, x, y, 6, 1.5)
    wash(ax, blend(sky, [1, .99, .94], .26*(cloud-.6)), (0, 350, GROUND, 320), 0)
    for r, a in [(17, .11), (12, .23), (8, 1)]:
        disk(ax, 287, 290, r, '#FFFAE3', z=.1, alpha=a)
    for i, (c, anchors) in enumerate([
            ('#BAB6A2', [276, 277, 282, 278, 277, 270, 279, 276, 285, 277, 273, 272]),
            ('#938E77', [273, 267, 270, 273, 267, 270, 275, 273, 271, 275, 277]),
            ('#BE995D', [262, 264, 268, 263, 265, 269, 265, 263, 260, 266]),
            ('#DAB671', [261, 261, 257, 259, 260, 261, 263, 258, 261])]):
        ridge = np.interp(x, np.linspace(0, 350, len(anchors)), anchors)
        for n, s in [(42, 1.8), (147, .8), (700, .35)]:
            ridge += np.interp(x, np.linspace(0, 350, n), rng.normal(0, s, n))
        ax.fill_between(x, GROUND, ridge, color=c, lw=0, zorder=.2+i*.2)
        if i == 2:
            for a in rng.uniform(0, 350, 95):
                tree(ax, rng, a, np.interp(a, x, ridge)-1, rng.uniform(1, 5), '#716B48', .7)
    for a, h in [(12, 14), (26, 6), (161, 11), (195, 6), (203, 16), (247, 8),
                 (258, 5), (309, 11), (335, 24), (353, 12)]:
        tree(ax, rng, a, 257, h, '#544E34', 1)
    for c, base in [('#A58040', 258), ('#F1CF87', 256), ('#8F6736', 255)]:
        starts = np.column_stack((rng.uniform(0, 350, 1400), rng.uniform(base-1, base, 1400)))
        ends = starts + rng.uniform([-.8, .3], [1.5, 3.2], starts.shape)
        ax.add_collection(LineCollection(np.stack((starts, ends), axis=1), colors=c, lw=.26, zorder=1.5))


def tree(ax, rng, x, y, h, c, z):
    def at(u, v):
        return x + u*h, y + v*h
    for i in range(7):
        a = rng.uniform(-.88, .88)
        b = .96 - .27*a*a + rng.uniform(-.15, .12)
        line(ax, [at(0, 0), at(-.04, .39), at(.4*a, b-.26), at(a, b)], c, .029*h, z)
        for _ in range(8):
            u, v = at(a + rng.normal(0, .13), b + rng.normal(0, .05))
            ax.add_patch(Ellipse((u, v), h*rng.uniform(.15, .49), h*rng.uniform(.08, .19),
                                 fc=mix(c, '#C1AD58', rng.uniform(0, .29)), ec='none', zorder=z+.02))


def headframe(ax):
    """Sheaves over the shaft, braced legs, hoist house and winding ropes."""
    for x, w, h in [(25, 16, 8), (61, 23, 10), (99, 34, 15), (133, 16, 7)]:
        rect(ax, x, 255, w, h, '#B49978')
        rect(ax, x, 255, w*.28, h, '#6F6358')
        poly(ax, [(x-1, 255+h), (x+w*.21, 258+h), (x+w-5, 258+h), (x+w+1, 255+h)], STEEL)
        for dx in np.arange(2, w-1, 3.3):
            rect(ax, x+dx, 251+h, 2.1, 2.7, '#4D5653')
        rect(ax, x+w*.44, 255, 5, h*.61, '#514E42')
    for u in (43, 59):
        line(ax, [(u, 255), (u, 298)], STEEL, 1.75)
        line(ax, [(u+.65, 256), (u+.65, 298)], '#BC8C5F', .35)
    for y in range(257, 298, 10):
        line(ax, [(43, y), (59, y), (43, y+10), (59, y+10), (43, y)], STEEL, .74)
        line(ax, [(42, y), (60, y)], STEEL, 1.14)
    for x in (45, 54):
        line(ax, [(x, 295), (x+32, 255)], STEEL, 1.7)
    for j in range(5):
        x, y = 45 + j*6.4, 295 - j*8
        line(ax, [(x, y), (x+9, y), (x+6.4, y-8)], STEEL, .8)
    for x, y in [(46, 299), (57, 306)]:
        line(ax, [(x-4, y), (x-4, 295), (x+4, 295), (x+4, y)], STEEL, .9)
        disk(ax, x, y, 4.3, 'none', STEEL, 1.0, 5)
        for a in np.arange(5)*np.pi/5:
            v = np.cos(a)*4, np.sin(a)*4
            line(ax, [(x-v[0], y-v[1]), (x+v[0], y+v[1])], STEEL, .5)
        line(ax, [(x+2.35, y+3.6), (105, 271)], STEEL, .52)
    line(ax, [(38, 294), (64, 294)], STEEL, 1.55)
    line(ax, [(38, 294), (38, 297), (64, 297), (64, 294)], STEEL, .47)
    rect(ax, 40, 311, 23, 1.6, STEEL)
    for x in (41, 52, 62):
        line(ax, [(x, 297), (x, 311)], STEEL, .8)
    for x in (46, 56):
        line(ax, [(x, 257), (x, 295)], STEEL, .52)


def bedrock(ax, rng):
    """A weathered cap and jointed rock, with mineral veins along broken faces."""
    x = np.linspace(0, 350, 1400)
    y = np.linspace(0, GROUND, 1020)[:, None]
    h = y + .14*x + 5*np.sin(x/39) + 2.3*noise(rng, x, y, 20, 12)
    h += np.where(x < 82+.36*y, 8, 0)
    strata = noise(rng, x, h, 75, 12) + .4*noise(rng, x, h, 16, 4)
    t = .16 + .28*np.cos(h/29) + .19*strata
    rock = blend(to_rgb('#47565C'), to_rgb('#998575'), t)
    weather = y + noise(rng, x, y, 12, 15)*1.6 + 4*np.cos(x/27)
    rock = blend(rock, to_rgb('#AF754B'), (weather-207)/41)
    rock = blend(rock, to_rgb('#E2AF6C'), (weather-239)/11)
    grain = rng.normal(0, .027, h.shape) + .055*noise(rng, x, h, 4, 2) + .04*strata
    rock += grain[..., None]
    wash(ax, rock, (0, 350, 0, GROUND), 2)
    for i in range(82):
        k = rng.uniform(0, GROUND)
        u = np.linspace(rng.uniform(-50, 350), rng.uniform(0, 350), 108)
        v = k - u*.14 - 5*np.sin(u/39) + np.cumsum(rng.normal(0, .5, len(u)))
        ok = (v < 250)
        if ok.any():
            line(ax, np.c_[u[ok], v[ok]], rng.choice(['#D9BE93', '#1A2931']), rng.uniform(.25, 1.3),
                 2.1, alpha=.19)
    facets(ax, rng, 0, 350, 0, 253, 330, 2.2)
    for a, b in [(20, 216), (69, 84), (99, 201), (276, 244), (169, 31), (318, 100)]:
        p = [(a, b)]
        for _ in range(17):
            dx = rng.uniform(-9, 14)
            p.append((p[-1][0]+dx, p[-1][1]-rng.uniform(3, 10)))
        line(ax, p, '#152936', 1.4, 2.3, alpha=.7)
        line(ax, np.array(p)+(.45, .2), '#E6C796', .47, 2.4, alpha=.77)
    line(ax, [(0, 254), (350, 254)], '#694630', 2, 2.4)


def facets(ax, rng, left, right, bottom, top, n, z, clip=None):
    """Joint faces with a darker foot and a lit lip. Clip to a wall if specified."""
    points = rng.uniform((left, bottom), (right, top), (n, 2))
    frame = [[left-5, bottom-5], [right+5, top+5], [right+5, bottom-5], [left-5, top+5]]
    vor = Voronoi(np.vstack([points, frame]))
    shapes, tints = [], []
    for i, (x, y) in enumerate(points):
        ids = vor.regions[vor.point_region[i]]
        if -1 in ids:
            continue
        p = vor.vertices[ids]
        p = np.clip(p, [left, bottom], [right, top])
        shapes.append(p)
        tints.append((*to_rgb(rng.choice(['#FFDFB1', '#152934', '#0F2536'])), rng.uniform(.01, .21)))
        for u, v in zip(p, np.roll(p, 1, axis=0)):
            shapes.append([u, v, (u+v)*.38+.24*np.array([x, y])])
            tints.append((1, .88, .71, .10) if u[1]+v[1] > 2*y else (.07, .11, .13, .15))
    pieces = PolyCollection(shapes, fc=tints, ec='none', zorder=z)
    if clip is not None:
        pieces.set_clip_path(clip)
    ax.add_collection(pieces)


def shaft(ax):
    rect(ax, 40, 39, 22, 216, '#192630')
    for x in (41, 60):
        rect(ax, x, 39, 1, 216, '#AFA48C', 5.2)
    for x in (46, 51, 56):
        rect(ax, x, 42, .52, 214, '#B7BCC0', 5.3)
    for y in np.arange(51, 250, 12):
        line(ax, [(41, y), (61, y)], '#69737A', .66, 5.4)
    for x, y, end in [(41, 203, 16), (61, 179, 97), (41, 116, 10), (61, 89, 84)]:
        line(ax, [(x, y), (end, y)], '#212C34', 5.8, 5.1)
        line(ax, [(x, y-2.8), (end, y-2.8)], '#A59275', .78, 5.2)
    rect(ax, 44, 137, 14, 23, '#23262E', 6)
    for y in (138, 158):
        rect(ax, 43, y, 16, 1.8, '#D7A766', 6.1)
    for x in (45, 55):
        rect(ax, x, 138, .9, 21, '#CCC1A8', 6.2)
    for y in (141, 146, 151):
        line(ax, [(45, y), (56, y+4), (45, y+4), (56, y)], '#A0937C', .48, 6.3)
    for x, y in [(51, 155), (82, 180), (25, 117), (81, 57)]:
        for r, a in [(6, .09), (3, .17), (1.3, 1)]:
            disk(ax, x, y, r, LIGHT, z=6.6, alpha=a)
    poly(ax, [(52, 40), (93, 40), (93, 55), (89, 60), (61, 60), (52, 54)], '#1D2931', z=5.8)
    for x in (62, 75, 89):
        line(ax, [(x, 41), (x, 54), (x-4, 59)], '#9C8C77', 1, 6.2)
    line(ax, [(42, 40), (93, 40)], '#C1B098', 1.25, 6.4)
    line(ax, [(95, 4), (110, 30), (104, 35), (114, 55), (105, 69), (108, 89), (96, 105), (101, 121)],
         '#A4DEEB', 2.6, 6.7)
    line(ax, [(83, 48), (114, 55)], '#252F32', 4.3, 6.8)
    line(ax, [(83, 48), (114, 55)], '#DBF5FF', 1.6, 6.9)
    line(ax, [(83, 48), (81, 47), (80, 44), (79, 41)], '#81D7F7', 1.3, 7)
    # A true pair of tangents joins the fracture to the magnification.
    start = np.array([114, 55])
    d = start - [CX, CY]
    theta = np.arctan2(d[1], d[0])
    angles = theta + np.array([-1, 1])*np.arccos(R/np.linalg.norm(d))
    tips = [CX, CY] + R*np.c_[np.cos(angles), np.sin(angles)]
    poly(ax, [start, *tips], '#DEF5FD', z=7, alpha=.45)
    for t in tips:
        line(ax, [start, t], 'white', .8, 7.3)
    disk(ax, *start, 5.6, '#77CAE2', 'white', 1.2, 7.5)


def pyrite(ax, x, y, a, angle):
    """Striated, brass-coloured cubes."""
    def face(p):
        return fs._place(a*np.array(p), x, y, angle)
    front = [(0, -1), (-.95, -.45), (-.95, .53), (0, .04)]
    for p, col in [(front, '#B5862C'), (np.array(front)*[-.78, 1], '#785629'),
                   ([(0, .04), (-.95, .53), (-.17, 1), (.741, .53)], '#F4D788')]:
        poly(ax, face(p), col, '#644528', .4, 12)
    for t in np.arange(.1, .95, .12):
        line(ax, face([(-.9, t-.46), (-.04, t-.94)]), '#F2D482', .35, 12.2)
        line(ax, face([(.74*t, -.94+.51*t), (.74*t, .01+.49*t)]), '#C09344', .37, 12.2)
    line(ax, face([(-.95, .53), (0, .04), (.741, .53)]), '#FFF9CD', .85, 12.3)


def barite(ax, x, y, h, angle):
    """Bladed rosette."""
    def at(p):
        return fs._place(np.array(p)*h, x, y, angle)
    poly(ax, at([(-.16, 0), (-.24, .81), (-.15, 1), (.17, .98), (.235, .85), (.11, 0)]),
         '#DFD7CB', '#75665A', .47, 12)
    poly(ax, at([(.17, .98), (.235, .85), (.11, 0), (.02, 0)]), '#A69384', z=12.1)
    poly(ax, at([(-.24, .81), (-.15, 1), (.17, .98), (.03, .81)]), '#FFF8EA', z=12.2)
    for t in [-.11, -.045, .028]:
        line(ax, at([(t*.7, 0), (t-.03, .82)]), '#FFFAE9', .45, 12.3)


def rod(ax, rng):
    """Symbolic envelope and cytoplasm. No inferred motility or spore state."""
    a = .35
    def at(p):
        return fs._place(np.array(p), 227, 119, a)
    for i, col in enumerate([JADE, '#A6D3BE', '#236862', '#E3EAC5', '#65ADA0', '#CAE3CA']):
        p = fs.rod(227, 119, 89-i*1.28, 22-i*1.28, angle=a)
        ax.add_patch(PathPatch(fs.smooth(p, closed=True), fc=col, ec="none", zorder=14+.1*i))
    # Radial detail in the wall and a continuous reflected edge.
    for sign in (-1, 1):
        for u in np.arange(-33, 33, 1.12):
            line(ax, at([(u, sign*9), (u, sign*10.1)]), JADE, .4, 15, alpha=.72)
        line(ax, at([(-33, sign*8.15), (33, sign*8.15)]), '#FDFFE6', .58, 15)
    pts = rng.uniform((-39, -7.65), (39, 7.65), (330, 2))
    pts = pts[np.hypot(np.maximum(abs(pts[:, 0])-33, 0), pts[:, 1]) < 7.25]
    ax.scatter(*at(pts).T, s=rng.uniform(.09, 1.75, len(pts)), c=JADE, alpha=.48, lw=0, zorder=15)
    t = np.linspace(0, 2*np.pi, 580)
    p = at(np.c_[26*np.cos(t)+2*np.sin(t*23), 2*np.sin(t)+2.35*np.cos(17*t)+1.2*np.sin(35*t)])
    line(ax, p, '#E0F2CD', 1.48, 15.1)
    line(ax, p, JADE, .47, 15.2)
    for u, v, r in [(-34, 1, 2.3), (-29, -4, 1.4), (32, -2, 1.62), (29, 2, 1)]:
        x, y = at([[u, v]])[0]
        disk(ax, x, y, r, '#92B79C', JADE, .37, 15.3)
        disk(ax, x-.3*r, y+.24*r, .45*r, '#E8F8CF', z=15.4)


def fracture(ax, rng, ru):
    rim = disk(ax, CX, CY, R, 'white', 'white', 4, 8)
    x = np.linspace(120, 344, 1100)
    y = np.linspace(11, 235, 1100)[:, None]
    top = np.interp(x, [120, 150, 177, 195, 234, 255, 277, 300, 322, 344],
                    [150, 185, 192, 201, 188, 193, 183, 180, 161, 133])
    base = np.interp(x, [120, 147, 168, 186, 218, 237, 261, 286, 309, 344],
                     [100, 79, 58, 62, 42, 58, 46, 57, 78, 115])
    for edge in (base, top):
        for n, s in [(36, 4), (91, 1.5), (390, .6)]:
            edge += np.interp(x, np.linspace(120, 344, n), rng.normal(0, s, n))
    dist = np.minimum(top - y, y - base)
    rock = blend(to_rgb('#47565C'), to_rgb('#988575'), .5+.26*noise(rng, x, y-.3*x, 17, 7))
    rock += (.045*noise(rng, x, y, 2, 1)+rng.normal(0, .029, dist.shape))[..., None]
    rock = blend(rock, to_rgb('#E2C79F'), (8+dist)/7)
    # Vary the wash gradually inside the pore, with sharper shading near an edge.
    depth = np.hypot((x-CX)/120, (y-CY)/78)
    water = blend(to_rgb('#EDF9F8'), to_rgb('#7FB4C2'),
                  .64*np.exp(-dist/9) + .36*depth**2)
    img = wash(ax, np.where(dist[..., None] < 0, rock, water), (120, 344, 11, 235), 9)
    img.set_clip_path(rim)
    for edge, limit in ((base, 11), (top, 235)):
        # Restrict the joint faces to the wall *and* to the lens.
        arc = np.sqrt(np.maximum(0, R**2-(x-CX)**2))
        edge = np.clip(edge, CY-arc, CY+arc)
        wall = poly(ax, np.vstack([np.c_[x, edge], np.c_[x, CY+np.sign(limit-CY)*arc][::-1]]),
                    'none', z=9)
        facets(ax, rng, 119, 345, min(limit, min(edge)), max(limit, max(edge)), 140, 9.5, wall)
        for offset, c, w in [(0, '#394F56', .66), (1.3, '#FFFCDF', .45), (3, '#6F674E', .29)]:
            line(ax, np.c_[x, edge + offset*np.sign(limit-CY)], c, w, 10, clip_path=rim)
    # Natural radiation, sulfate released on two different mineral routes.
    for x0, y0, a in [(176, 196, -.6), (182, 199, 0), (188, 197, .63)]:
        t = np.linspace(0, 19, 70)
        p = fs._place(np.c_[1.3*np.sin(t*1.42), -t], x0, y0, a)
        line(ax, p, '#FFF3D7', 2.3, 11)
        line(ax, p, '#A84B25', .96, 11.1)
    for args in [(270, 183, 9, -.23), (295, 182, 6, -.35), (283, 179, 11, .13),
                 (266, 173, 5, .15), (293, 172, 5, -.11)]:
        pyrite(ax, *args)
    for a, h in [(-1, 18), (-.27, 21), (.83, 22), (.31, 25), (-.55, 22),
                 (-.12, 17), (.62, 17)]:
        barite(ax, 281, 52, h, a)
    for u, v, a in [(155, 146, -.8), (179, 139, .62), (152, 120, .25),
                    (170, 114, -.91), (161, 97, -.5)]:
        for x0, y0 in fs._place(np.array([[-2.25, 0], [2.25, 0]]), u, v, a):
            disk(ax, x0, y0, 2.55, '#FBFEFF', BLUE, .78, 13)
            disk(ax, x0+.6, y0-.56, 1.14, '#C7D9E5', z=13.1)
    for x0, y0 in [(268, 154), (306, 138), (283, 139), (273, 105), (306, 107), (282, 98)]:
        poly(ax, np.array([(0, 3.8), (3.8, 0), (0, -3.8), (-3.8, 0)])+(x0, y0),
             FILL['so4'], GOLD, .74, 13)
        line(ax, [(x0-1.6, y0+.25), (x0, y0+1.98)], '#FFF6D6', .85, 13.2)
    rod(ax, rng)
    label(ax, 193, 163, 'Излучение\nрасщепляет воду' if ru else 'Radiation\nsplits water', 9,
          color=BLUE, ha='center', weight='bold')
    label(ax, 160, 133, chem('H_2'), 12, BLUE, ha='center')
    label(ax, 295, 123, chem('SO_4^{2-}'), 12, GOLD, ha='center')
    label(ax, 291, 155, 'пирит' if ru else 'pyrite', 9, ha='center', weight='bold')
    label(ax, 285, 86, 'барит' if ru else 'barite', 9, ha='center', weight='bold')
    label(ax, 227, 84, 'D. audaxviator', 10, JADE, ha='center', style='italic', weight='bold')
    label(ax, 223, 69, 'древняя вода' if ru else 'old groundwater', 9, BLUE, ha='center')
    disk(ax, CX, CY, R, 'none', '#42565A', .8, 17)


def annotate(ax, ru):
    # A quiet margin for the depth bracket and sample record.
    x = np.linspace(0, 124, 620)
    y = np.linspace(0, GROUND, 1275)[:, None]
    a = np.maximum(np.clip((39-x)/7, 0, 1),
                   np.minimum(np.clip((40-y)/6, 0, 1), np.clip((106-x)/14, 0, 1)))
    wash(ax, np.dstack([np.ones((*a.shape, 3)), a]), (0, 124, 0, GROUND), 18)
    line(ax, [(24, 254), (12, 254), (12, 166)], INK, .74, 19)
    line(ax, [(12, 137), (12, 55), (24, 55)], INK, .74, 19)
    label(ax, 17, 152, SAMPLES[0]['depth_km']+' km', 10, ha='center', weight='bold')
    for i, row in enumerate(SAMPLES[:2]):
        h = 25 - i*14
        label(ax, 5, h, (row['day']+'-й день') if ru else ('Day '+row['day']), 9)
        label(ax, 80, h, row['temperature_C']+' °C', 10, BLUE, weight='bold', ha='right')
    label(ax, 142, 293, 'Мпоненг, ЮАР' if ru else 'Mponeng, South Africa', 9, ha='center', weight='bold')


def draw(lang):
    fig, ax = fs.canvas(320)
    rng = np.random.default_rng(921)
    surface(ax, rng)
    headframe(ax)
    bedrock(ax, rng)
    shaft(ax)
    fracture(ax, rng, lang == 'ru')
    annotate(ax, lang == 'ru')
    fs.save(fig, 'ch9_mponeng', lang)
    out = fs.BOOK[lang]/'ch9_mponeng.png'
    Image.open(out).convert('RGB').save(out, optimize=True, dpi=(fs.DPI, fs.DPI))


if __name__ == '__main__':
    for language in ('en', 'ru'):
        draw(language)
