"""The maintenance mismatch at Mponeng, as equivalent volumes of fracture water.

One pt per mm, orthographic projection. Each inset magnifies linear dimensions
by the same factor. One symbolic rod per cell in the insets only. Positions
are illustrative and cannot resolve cells in projection at their true sizes.
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, Ellipse, Polygon

import figstyle as fs
from figstyle import label, mix

with (Path(__file__).with_name('data') / 'ch9_drops.csv').open() as f:
    COUNT = {r['estimate']: int(r['cells_per_L'])
             for r in csv.DictReader(row for row in f if not row.startswith('#'))}

LITRE = 1_000_000  # cubic millimetres, or microlitres
ZOOM = 22
BLUE, RIM, TEAL = '#214D70', '#49788C', '#125451'


def line(ax, p, color, width, z=5, **kw):
    ax.plot(*np.array(p).T, lw=width, color=color, solid_capstyle='round', zorder=z, **kw)


def cube(ax):
    """Project the edges of a 100 mm cube onto the page, looking down slightly."""
    yaw, pitch = np.deg2rad([29, 15])
    axes = np.array([[np.cos(yaw), -np.sin(yaw)*np.sin(pitch)],
                     [np.sin(yaw), np.cos(yaw)*np.sin(pitch)], [0, np.cos(pitch)]])
    edge = np.cbrt(LITRE)
    def project(p):
        return (np.array(p)-.5) @ axes * edge + (74, 120)
    def path(p, c, w, z=5, **kw):
        line(ax, project(p), c, w, z, **kw)
    def face(p, field):
        points = project(p)
        mask = ax.add_patch(Polygon(points, fc='none', ec='none'))
        x0, y0 = points.min(axis=0)
        x1, y1 = points.max(axis=0)
        img = ax.imshow(field, origin='lower', extent=(x0, x1, y0, y1), aspect='auto',
                        interpolation='bilinear', zorder=2)
        img.set_clip_path(mask)

    a, b, c, d = (0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)
    A, B, C, D = (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)
    for k in range(10):
        ax.add_patch(Ellipse((77, 56), 138-k*6, 14-k, fc='#507174', alpha=.024, ec='none'))
    x, y = np.meshgrid(np.linspace(0, 1, 540), np.linspace(0, 1, 540))
    def gradient(bottom, top, strength):
        field = np.array(to_rgb(bottom)) + y[..., None]*(np.array(to_rgb(top))-to_rgb(bottom))
        gleam = np.exp(-((x-.077)/.032)**2) + .42*np.exp(-((x-.156)/.012)**2)
        gleam += .32*np.exp(-((x-.94)/.03)**2)
        return field + (1-field)*gleam[..., None]*strength

    face([a, b, B, A], gradient('#73B0C0', '#EAF8F7', .48))
    face([b, c, C, B], gradient('#5798AA', '#BBDFE4', .32))
    face([A, B, C, D], gradient('#C4E4ED', '#F6FFFD', .38))
    path([a, d, c], '#76A4B5', .6, 3)
    path([d, D], '#A1C6CB', .55, 3)
    for i in range(3):
        q = .019 + i*.018
        path([(0, 0, q), (1, 0, q), (1, 1, q)], '#CEE8DF', .61-i*.11, 3)
    path([a, b, c, C, D, A, a], RIM, .85)
    path([A, B, C], '#FFFFFF', 2)
    path([b, B], '#E1F7F9', 2)
    path([A, B, C], RIM, .57, 6)
    path([b, B], RIM, .57, 6)
    # Caustics at the free surface. Leave the water clear at this scale.
    rng = np.random.default_rng(216)
    for _ in range(175):
        u, v = rng.uniform(.04, .94, 2)
        path([(u, v, 1), (u+rng.uniform(.012, .055), v+.012, 1)], 'white',
             rng.uniform(.19, .75), alpha=.8)
    for i in range(1, 10):
        path([(1, .95, i/10), (1, .82 if i == 5 else .88, i/10)], BLUE, .64)


def cells(ax, n, x, y, radius):
    """A loose packing of separate strokes. One stroke for each counted cell."""
    rng = np.random.default_rng(n)
    # Jittered triangular mesh with a few holes. Sample without replacement.
    pitch = 1.76
    k = int(radius/pitch*1.3)+1
    i, j = np.meshgrid(np.arange(-k, k+1), np.arange(-k, k+1))
    u, v = pitch*(i.ravel()+.5*(j.ravel() % 2)), pitch*np.sqrt(.75)*j.ravel()
    points = np.column_stack((u, v))
    points = points[np.hypot(u, v) < radius-2.1]
    points = points[rng.choice(len(points), n, replace=False)]
    points = fs._place(points, x, y, .21)
    points += rng.uniform(-.11, .11, (n, 2))
    angles = rng.uniform(0, np.pi, n)
    half = np.c_[np.cos(angles), np.sin(angles)]*rng.uniform(.32, .48, (n, 1))
    colors = [mix(TEAL, '#E0F5F5', t) for t in rng.uniform(0, .34, n)]
    ax.add_collection(LineCollection(np.stack((points-half, points+half), axis=1),
                                     colors=colors, lw=.58, capstyle='round', zorder=9))


def sphere(ax, x, y, r, n):
    rim = ax.add_patch(Circle((x, y), r, ec=BLUE, lw=.77, fc='none', zorder=8))
    u, v = np.meshgrid(np.linspace(-1, 1, 540), np.linspace(-1, 1, 540))
    depth = np.hypot(u, v)
    strength = .09+.58*depth**5+.14*(u-v)+.12*np.exp(-((depth-.94)/.039)**2)
    dark = np.clip(strength, 0, .96)[..., None]
    field = (1-dark)*np.array(to_rgb('#EFFBFA')) + dark*np.array(to_rgb('#69A2B3'))
    img = ax.imshow(field, extent=(x-r, x+r, y-r, y+r), origin='lower', aspect='auto', zorder=6)
    img.set_clip_path(rim)
    for a0, a1, w in [(1.77, 2.45, 1.18), (2.54, 2.73, .8), (-1.13, -.33, .71)]:
        a = np.linspace(a0, a1, 80)
        line(ax, np.c_[np.cos(a), np.sin(a)]*(r-1.42) + (x, y), '#FFFFFF', w, 7)
    cells(ax, n, x, y, r)


def example(ax, ru, n, sy, ey):
    volume = n*LITRE/COUNT['approx_observed']
    r = np.cbrt(3*volume/(4*np.pi))
    big = r*ZOOM
    sx, ex = 156, 240
    # Common outer tangents join two views of the same volume.
    direction = np.arctan2(ey-sy, ex-sx)
    angle = np.arccos((r-big)/np.hypot(ey-sy, ex-sx))
    u = direction+angle*np.array([-1, 1])
    radial = np.c_[np.cos(u), np.sin(u)]
    start, end = [sx, sy]+r*radial, [ex, ey]+big*radial
    ax.add_patch(Polygon([start[0], end[0], end[1], start[1]], ec='none', fc='#EFF5F6'))
    for a, b in zip(start, end):
        line(ax, [a, b], '#78939C', .57, 2)
    ax.add_patch(Circle((sx, sy), r, ec='none', fc=BLUE, zorder=5))
    sphere(ax, ex, ey, big, n)
    xtext = 192 if n == COUNT['lab_cost_low'] else 181
    label(ax, xtext, sy+(ey-sy)*.40, f'×{ZOOM}', 9, BLUE, ha='center', weight='bold')
    qty = f'{n:,}'.replace(',', ' ' if ru else ',')
    label(ax, ex+big+32, ey+6, qty+(' клеток' if ru else ' cells'), 9, TEAL, ha='center', weight='bold')
    label(ax, ex+big+32, ey-7, f'≈ {volume:g} µL', 10, BLUE, ha='center')


def draw(lang):
    fig, ax = fs.canvas(211)
    ru = lang == 'ru'
    cube(ax)
    example(ax, ru, COUNT['lab_cost_low'], 149, 181)
    example(ax, ru, COUNT['lab_cost_high'], 99, 83)
    label(ax, 74, 24, 'Насчитали в 1 L' if ru else 'Counted in 1 L', 9, BLUE, ha='center')
    number = f"{COUNT['approx_observed']:,}".replace(',', ' ' if ru else ',')
    label(ax, 74, 10, '≈ '+number+(' клеток' if ru else ' cells'), 11, TEAL, weight='bold', ha='center')
    label(ax, 248, 24, 'В 1 L при затратах как в лаборатории' if ru else
          'Supported in 1 L at laboratory cost', 9, BLUE, ha='center')
    lo, hi = COUNT['lab_cost_low'], COUNT['lab_cost_high']
    span = f'от {lo} до {hi:,} клеток' if ru else f'{lo} to {hi:,} cells'
    label(ax, 248, 10, span.replace(',', ' ' if ru else ','), 11, TEAL, weight='bold', ha='center')
    fs.save(fig, 'ch9_drops', lang)


if __name__ == '__main__':
    for language in ('en', 'ru'):
        draw(language)
