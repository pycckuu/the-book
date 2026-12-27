"""What can drive the coupled reaction? A single acetate scale, starting
with the uncaptured part so the two equal lengths are directly comparable.
The guild symbols follow the shapes and colours in the redox ladder.
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.patches import Circle, PathPatch, Polygon, Rectangle

import figstyle as fs
from figstyle import FILL, INK, SOFT, TEXT, label, mix

with (Path(__file__).with_name('data') / 'ch9_acetate.csv').open() as f:
    DATA = list(csv.DictReader(row for row in f if not row.startswith('#')))

DRIVE, ATP, EDGE = '#157068', '#E4DDEE', '#614A79'
LEFT, STEP = 116, 3.10
NAMES = {
    'goethite': ('Goethite\nreduction', 'Восстановление\nгётита'),
    'sulfate': ('Sulfate\nreduction', 'Восстановление\nсульфата'),
    'methane': ('Methane\nformation', 'Образование\nметана'),
}


def line(ax, points, c, lw=.5, z=5, **kw):
    ax.plot(*np.array(points).T, lw=lw, color=c, zorder=z, solid_capstyle='round', **kw)


def dot(ax, xy, radius, fill, edge, lw=.4, z=4):
    ax.add_patch(Circle(xy, radius, facecolor=fill, edgecolor=edge, lw=lw, zorder=z))


def bacterium(ax, x, y, angle, bend, key):
    """Symbolic rods, curved for the sulfate reducers."""
    for i, t in enumerate([.21, .66]):
        p = fs.rod(x, y, 22-2*i, 7-2*i, angle, bend*7/(7-2*i))
        ax.add_patch(PathPatch(fs.smooth(p, closed=True), fc=mix(FILL[key], amount=t),
                               ec=TEXT[key], lw=.63-.32*i, zorder=5+i*.1))
    u = np.linspace(-4.5, 4.5, 70)
    def place(x0, y0):
        v = bend*7*(.5-(x0/7.5)**2)
        return fs._place(np.c_[x0, v+y0], x, y, angle)
    line(ax, place(u, 1.18*np.sin(u*1.7)), TEXT[key], .45, 6)
    for pt in place(np.array([-7.3, -6.4, -5.9, 6, 7.4]), np.array([-.65, 1, -.62, 1, -.4])):
        dot(ax, pt, .49, TEXT[key], 'none', z=6)


def illustration(ax, key, y):
    if key == 'goethite':
        rng = np.random.default_rng(515)
        # A fan of iron oxyhydroxide needles.
        for i in range(19):
            a = rng.uniform(-1.22, .77)
            h = rng.uniform(6, 17)
            p = fs._place(np.array([[-1.2, 0], [-1.4, h-2.5], [0, h], [1.32, h-2.5], [1.2, 0]]),
                          rng.uniform(14, 23), y-11, a)
            ax.add_patch(Polygon(p, fc=mix(FILL['fe'], '#F6BD61', rng.uniform(.0, .66)),
                                 ec='#7E432B', lw=.36, zorder=3))
            line(ax, [p[2], (p[0]+p[-1])/2], '#FFDA93', .4, 3)
        bacterium(ax, 13, y+5, .61, .05, 'fe')
        bacterium(ax, 35, y+6, -.33, .06, 'fe')
    elif key == 'sulfate':
        for x, v in [(6, 0), (12, 10), (28, -11), (41, 5)]:
            p = np.array([[-2.65, 0], [0, 2.65], [2.65, 0], [0, -2.65]])+(x, y+v)
            ax.add_patch(Polygon(p, fc=FILL['so4'], ec=TEXT['so4'], lw=.5))
            line(ax, [p[0]+(1, .2), p[1]+(0, -1)], 'white', .6)
        bacterium(ax, 16, y-4, 1.03, .44, 'so4')
        bacterium(ax, 31, y+2, 2.12, .48, 'so4')
    else:
        rng = np.random.default_rng(913)
        for x, v in [(17, 7), (28, 8), (34, 0), (12, -3), (30, -8), (20, -8), (23, 1)]:
            r = rng.uniform(5.1, 6.32)
            dot(ax, (x, y+v), r, mix(FILL['ch4'], amount=.45), TEXT['ch4'], .68)
            dot(ax, (x, y+v), r-1.3, mix(FILL['ch4'], amount=.84), FILL['ch4'])
            t = np.linspace(0, np.pi*2, 120)
            d = r*.31 + .85*np.sin(6*t + x)
            line(ax, np.c_[d*np.cos(t)+x, d*np.sin(t)+y+v], TEXT['ch4'], .42, 4)
            for a in rng.uniform(.1, np.pi*2, 7):
                dot(ax, (x+(r-2)*np.cos(a), y+v+(r-2)*np.sin(a)), .32, FILL['ch4'], 'none')


def segment(ax, x, y, amount, drive):
    face, edge = (DRIVE, DRIVE) if drive else (ATP, EDGE)
    width = STEP*amount
    ax.add_patch(Rectangle((x, y-6), width, 12, fc=face, ec=edge, lw=.65, zorder=4))
    label(ax, x+width/2, y+14, str(amount), 10, edge, ha='center', weight='bold')


def draw(lang):
    ru = lang == 'ru'
    fig, ax = fs.canvas(200)
    for x, face, edge, word in [
            (5, DRIVE, DRIVE, 'Движущая сила реакции' if ru else 'Driving force of reaction'),
            (147, ATP, EDGE, 'Запасено в АТФ' if ru else 'Stored in ATP')]:
        ax.add_patch(Rectangle((x, 186), 14, 7, fc=face, ec=edge, lw=.62))
        label(ax, x+19, 189.5, word, 9, edge, weight='bold')
    for x, face, edge in [(261, DRIVE, DRIVE), (268, ATP, EDGE)]:
        ax.add_patch(Rectangle((x, 186), 7, 7, fc=face, ec=edge, lw=.62))
    label(ax, 280, 189.5, 'Выделилось' if ru else 'Total released', 9, weight='bold')
    line(ax, [(4, 177), (346, 177)], fs.HAIR)
    for i, d in enumerate(DATA):
        y = 148-49*i
        key = d['process']
        illustration(ax, key, y+3)
        label(ax, 51, y+3, NAMES[key][int(ru)], 8, weight='bold')
        total, drive = int(d['available_kJ_mol']), int(d['drive_kJ_mol'])
        segment(ax, LEFT, y, drive, True)
        segment(ax, LEFT+STEP*drive, y, total-drive, False)
        label(ax, LEFT+STEP*total+6, y, str(total), 10, weight='bold')
    for v in range(0, 61, 20):
        x = LEFT+v*STEP
        line(ax, [(x, 19), (x, 29)], SOFT, .54, 2)
        label(ax, x, 11, str(v), 8, SOFT, ha='center')
    line(ax, [(LEFT, 23), (LEFT+70*STEP, 23)], SOFT, .62)
    label(ax, 51, 15, 'kJ/mol ацетата' if ru else 'kJ/mol acetate', 8, SOFT)
    fs.save(fig, 'ch9_acetate', lang)


if __name__ == '__main__':
    for language in ('en', 'ru'):
        draw(language)
