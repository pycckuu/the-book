"""Steady oxygen profiles at L = 2 ell, with and without a sealed floor."""
import numpy as np
from matplotlib.patches import Rectangle

import figstyle as fs

WORDS = {
    'en': ('fraction of surface concentration', 'depth, mm', 'half',
           'deep mud', 'sealed layer', 'vertical tangent at the floor', 'no flux'),
    'ru': ('доля от концентрации у поверхности', 'глубина, mm', 'половина',
           'глубокий ил', 'слой с непроницаемым дном', 'у дна касательная вертикальна', 'поток равен нулю'),
}
L, ELL = 20, 10  # mm
LEFT, RIGHT, TOP, FLOOR = 41, 338, 172, 16
BLUE = fs.TEXT['o2']


def x(fraction):
    return LEFT + fraction * (RIGHT - LEFT)


def y(depth):
    return TOP - depth * (TOP - FLOOR) / L


def draw(lang):
    horizontal, vertical, half, deep, closed, tangent, flux = WORDS[lang]
    fig, ax = fs.canvas(211)
    ax.add_patch(Rectangle((LEFT, FLOOR), RIGHT-LEFT, TOP-FLOOR, color='#FAF8F4'))
    fs.label(ax, x(.5), 201, horizontal, ha='center')
    fs.label(ax, 9, y(10), vertical, rotation=90, ha='center')
    for f in (0, .25, .5, .75, 1):
        ax.plot([x(f)] * 2, [TOP, FLOOR], color=fs.HAIR, lw=.5)
        fs.label(ax, x(f), TOP+10, f'{f:g}', color=fs.SOFT, ha='center')
    for z in range(0, L+1, 5):
        edge = z in (0, L)
        ax.plot([LEFT, RIGHT], [y(z)] * 2, color=fs.INK if edge else fs.HAIR, lw=1 if edge else .45)
        fs.label(ax, LEFT-6, y(z), str(z), color=fs.SOFT, ha='right')
    z = np.linspace(0, L, 401)
    free = np.exp(-z/ELL)
    sealed = np.cosh((L-z)/ELL) / np.cosh(L/ELL)
    ax.plot(x(free), y(z), color=fs.SOFT, lw=1.35, ls=(0, (4, 2)))
    ax.plot(x(sealed), y(z), color=BLUE, lw=2.1, solid_capstyle='butt')
    # Mark the depth at which the finite layer reaches half its surface value.
    cross = L - ELL*np.arccosh(.5*np.cosh(L/ELL))
    ax.plot([LEFT, x(.5), x(.5)], [y(cross), y(cross), TOP], color=BLUE, lw=.85, ls=(0, (2, 2)))
    ax.scatter(x(.5), y(cross), color=BLUE, edgecolor='white', linewidth=.7, s=22, zorder=5)
    fs.label(ax, x(.5)-5, y(3.1), half, ha='right', color=BLUE)
    fs.label(ax, LEFT+5, y(cross)+7, f'{cross:.2f} mm', color=BLUE)
    # Leaders stop short of the curves. The dashed curve continues into deeper mud.
    ax.plot([x(.16), x(np.exp(-1.3))-3], [y(13)]*2, lw=.7, color=fs.SOFT)
    fs.label(ax, x(.15), y(13), deep, ha='right', color=fs.SOFT)
    ax.plot([x(np.cosh(.8)/np.cosh(2))+4, x(.54)], [y(12)]*2, lw=.7, color=BLUE)
    fs.label(ax, x(.55), y(12), closed, color=BLUE, weight='bold')
    xf = x(sealed[-1])
    ax.plot([xf, xf], [y(14), FLOOR-6], color=BLUE, lw=.9, ls=(0, (2, 2)))
    ax.scatter(x(np.array([free[-1], sealed[-1]])),
               [FLOOR]*2, color=[fs.SOFT, BLUE], edgecolor='white', linewidth=.6, s=24, zorder=5)
    ax.plot([xf+4, x(.45)], [FLOOR+4, y(17.2)], lw=.7, color=BLUE)
    fs.label(ax, x(.46), y(17.2), tangent+'\n'+flux, color=BLUE)
    fs.save(fig, 'appd_floor', lang)


for language in WORDS:
    draw(language)
