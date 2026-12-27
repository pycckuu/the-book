"""Aarhus Bay. Two periods from Rasmussen & Jørgensen (1992), Table 3.
Only band thickness represents measured depth. The drawings are symbols.
The pool and modelled uptake have zero-based bars in the units of each row.
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.patches import Polygon, Rectangle

import figstyle as fs
from figstyle import INK, SOFT, mix, label

with (Path(__file__).parent / 'data/ch8_aarhus.csv').open(encoding='utf-8') as f:
    DATA = list(csv.DictReader(row for row in f if not row.startswith('#')))

WORDS = {
    'en': {'1988-08/09': 'August and September 1988', '1989-03': 'March 1989',
           'stock': 'Oxygen in the mud', 'rate': 'Modeled uptake', 'unit': 'μmol/m² per hour',
           'time': 'Turnover time'},
    'ru': {'1988-08/09': 'Август и сентябрь 1988', '1989-03': 'Март 1989',
           'stock': 'Запас кислорода в иле', 'rate': 'Расход по модели', 'unit': 'μmol/m² в час',
           'time': 'Время оборота'},
}
BLUE, OXYGEN = fs.TEXT['o2'], fs.FILL['o2']
SURFACE, BASE, SCALE = 205, 111, 16
WIDTH = 110


def sediment(ax, x, depth, rng):
    """The same flat surface and ruler in both views. The electrode ends at the reading."""
    end = SURFACE - SCALE * depth
    right = x + WIDTH
    band = Rectangle((x, BASE), WIDTH, SURFACE - BASE, fc='none', ec='none')
    ax.add_patch(band)
    for lower, upper, top, bottom in [(SURFACE, 242, 'white', '#BDD9E8'),
                                      (end, SURFACE, OXYGEN, '#DCEFF8'),
                                      (BASE, end, '#A18B77', '#64574F')]:
        t = np.linspace(0, 1, 120)[:, None]
        rgb = t * mix(top, amount=0) + (1 - t) * mix(bottom, amount=0)
        ax.imshow(rgb[:, None, :], extent=(x, right, lower, upper), origin='lower',
                  aspect='auto', interpolation='bilinear', zorder=1)
    # Wisps in the matrix and mineral grains. Colour follows the depth band.
    xx = np.linspace(x, right, 120)
    laminae = []
    for h in np.arange(BASE, SURFACE, 3.3):
        y = h + .85 * np.sin(.12 * xx + h * .21) + .5 * np.sin(.3 * xx - h * .1)
        laminae.append(np.c_[xx, y + rng.normal(0, .12, len(xx))])
    lines = LineCollection(laminae, colors='#443B38', lw=.42, alpha=.19, zorder=2)
    ax.add_collection(lines)
    lines.set_clip_path(band)
    xy = rng.uniform([x, BASE], [right, SURFACE], (1750, 2))
    dots = ax.scatter(*xy.T, s=rng.gamma(1.25, .48, len(xy)),
                      c=rng.choice(['#554337', '#FAF1D9', '#D6AF80'], len(xy)), lw=0, alpha=.5, zorder=3)
    dots.set_clip_path(band)
    shapes, tints = [], []
    for _ in range(160):
        a, b = rng.uniform([x, BASE], [right, SURFACE])
        theta = np.linspace(0, 2 * np.pi, 8, endpoint=False)
        r = rng.uniform(.72, 1.17, len(theta)) * rng.uniform(.45, 2.8)
        px = r * np.cos(theta)
        offsets = np.c_[px, r * np.sin(theta) * rng.uniform(.23, .62) + px * rng.uniform(-.4, .4)]
        shapes.extend([offsets + (a, b), offsets * [.82, .5] + (a, b + .2)])
        tint = rng.choice(['#C19D75', '#F3DDB5', '#898076', '#8F7156'])
        tints.extend([tint, mix(tint, amount=.45)])
    grains = PolyCollection(shapes, fc=tints, ec='none', alpha=.72, zorder=4)
    ax.add_collection(grains)
    grains.set_clip_path(band)
    # Fine, ribbed diatom frustules, unquantified.
    for a, b, angle, scale in [(20, 178, .36, 1), (76, 134, -.26, 1.25), (39, 121, -.65, .71),
                                (88, 194, .58, .92), (13, 147, -.45, .68), (67, 159, .25, .63)]:
        c, s = np.cos(angle), np.sin(angle)
        def local(u, v):
            return np.c_[u, v] @ np.array([[c, s], [-s, c]]) * scale + (x + a, b)
        u = np.linspace(-4.5, 4.5, 30)
        v = 1.75 * np.maximum(0, 1 - (u / 4.5)**2)**.68
        shell = np.vstack([local(u, v), local(u, -v)[::-1]])
        ax.add_patch(Polygon(shell, fc='#F4E4C9', ec='#81674E', lw=.43, zorder=5))
        ribs = [local([k, k], [-h, h]) for k, h in zip(u[2:-2:3], v[2:-2:3])]
        ax.add_collection(LineCollection(ribs, colors='#A68864', lw=.37, zorder=6))
        ax.plot(*local([-4, 4], [0, 0]).T, color='#81674E', lw=.5, zorder=7)
    for a in range(24):
        xx0, y0 = rng.uniform([x + 2, SURFACE + 3], [right - 6, 233])
        ax.plot([xx0, xx0 + rng.uniform(1, 6)], [y0, y0 + rng.normal(0, .25)],
                color='white', alpha=.77, lw=.5, zorder=4)
    ax.plot([x, right], [SURFACE]*2, color='#5E5047', lw=.85, zorder=6)
    ax.plot([x, right], [end]*2, color=BLUE, lw=1.1, zorder=6)
    # Cutaway glass microelectrode with guard, internal wire and a narrow sensing tip.
    cx = x + WIDTH * .48
    outer = [(4.8, 242), (4.8, 224), (3.3, 220), (2.3, 217), (1.55, end + 9), (.34, end)]
    for factor, color in [(1, '#F5FBFF'), (.64, '#A9C6D2')]:
        side = np.array(outer) * [factor, 1]
        ax.add_patch(Polygon(np.vstack([side, side[::-1] * [-1, 1]]) + (cx, 0),
                             fc=color, ec='#485865' if factor == 1 else 'none', lw=.64, zorder=8))
    ax.plot([cx]*2, [240, end + .6], color='#34393F', lw=.65, zorder=9)
    ax.plot([cx - 2.1]*2, [242, 225], color='#FFFFFF', lw=.88, zorder=10)
    ax.plot(cx, end, 'o', ms=3.5, mec='white', mew=.8, mfc=BLUE, zorder=10)
    # Dimension line, in the margin so it cannot hide any part of the drawing.
    a = right + 6
    ax.plot([a + 3, a - 2, a - 2, a + 3], [SURFACE]*2 + [end]*2, color=BLUE, lw=.85)
    label(ax, a + 6, (SURFACE + end)/2, f'{depth:g} mm', 10, BLUE, weight='bold')


def draw(lang):
    w = WORDS[lang]
    fig, ax = fs.canvas(267)
    for y, name, unit in [(87, w['stock'], 'μmol/m²'), (52, w['rate'], w['unit'])]:
        label(ax, 175, y + 6, name, 9, INK, ha='center', weight='bold')
        # Set the exponent explicitly so it prints at full small-text size.
        prefix, suffix = unit.split('²')
        first = label(ax, 0, y - 8, prefix, 9, SOFT)
        power = label(ax, 0, y - 4.8, '2', 7.4, SOFT)
        last = label(ax, 0, y - 8, suffix, 9, SOFT)
        dx = fs.width_of(first) + .3
        dz = dx + fs.width_of(power)
        start = 175 - (dz + fs.width_of(last))/2
        for word, offset in ((first, 0), (power, dx), (last, dz)):
            word.set_x(start + offset)
    label(ax, 175, 16, w['time'], 9, INK, ha='center', weight='bold')
    ax.plot([8, 342], [32, 32], color=fs.HAIR, lw=.6)
    for i, record in enumerate(DATA):
        x = 7 + 177 * i
        label(ax, x + 76, 255, w[record['period']], 10, INK, ha='center', weight='bold')
        sediment(ax, x, float(record['measured_depth_mm']), np.random.default_rng(815 + i))
        sign = 2*i - 1
        for y, field, color, ceiling in [(87, 'pool_umol_m2', OXYGEN, 600),
                                          (52, 'modeled_uptake_umol_m2_h', BLUE, 600)]:
            start = 175 + sign * 55
            length = 81 * float(record[field]) / ceiling
            ax.add_patch(Rectangle((start, y - 4.5), sign * length, 9, fc=color, ec=BLUE, lw=.65))
            label(ax, start + sign * (length + 5), y, record[field], 10, BLUE,
                  ha='left' if i else 'right', weight='bold')
        label(ax, 175 + sign * 95, 16, record['turnover_h'] + ' h', 13, BLUE,
              ha='center', weight='bold')
    fs.save(fig, 'ch8_aarhus', lang)


for lang in WORDS:
    draw(lang)
