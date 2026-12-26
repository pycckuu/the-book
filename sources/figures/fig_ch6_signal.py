"""Signal accumulation in one layer under two different surface conditions.

After Dalwadi & Pearce (2021), Eqs. 1, 5, 6. Sources in data/ch6_signal.csv.
Local, one-dimensional, constant-source comparison. No induction or binding.
z runs from substrate to water, in units of H. In physical seconds,
 C_t = (D/H²) C_zz + rho q - k C,  C(z,0) = 0,
 C_z(0,t) = 0, C_z(1,t) = -b C(1,t).
The flowing surface uses the paper's steady shear mass-transfer approximation
at the middle of the patch, with equal diffusivities. This prescribes an
instantaneous local loss law, not a transient solution in the outer water.
Cell drawings are symbolic. Both tints sample the calculated profile at 1 s.
"""
import csv
from math import gamma, pi
from pathlib import Path

import numpy as np
from matplotlib.colors import to_rgb
from scipy.optimize import brentq

import figstyle as fs
from figstyle import INK, SOFT, mix, label

SIGNAL, WATER, ROD = '#63416F', '#275675', '#206666'
LAYER = '#FBF7F1'


def inputs():
    path = Path(__file__).parent / 'data/ch6_signal.csv'
    with path.open(encoding='utf-8') as f:
        row = next(csv.DictReader(line for line in f if not line.startswith('#')))
    return {k: float(v) for k, v in row.items()}


def solution(t, z, flowing):
    """Mean over depth vs time and final local profile, both in pM."""
    p = inputs()
    h, k = p['height_um'], p['decay_s_inv']
    source = 1000 * p['q_nM_s'] * p['cell_fraction']
    if not flowing:
        uniform = source * (-np.expm1(-k*t)) / k
        return uniform, np.full_like(z, uniform[-1])
    x = p['length_in_heights']/2
    b = gamma(2/3) * (p['Pe']/x)**(1/3) / 3**(2/3)
    # Expand the uniform source in cos(m z). One root per half period.
    roots = [brentq(lambda m: m*np.sin(m)-b*np.cos(m), n*pi, (n+.5)*pi)
             for n in range(128)]
    m = np.asarray(roots)
    mean = np.sin(m)/m
    norm = .5 + np.sin(2*m)/(4*m)
    rate = k + p['D_um2_s']*(m/h)**2
    modes = (source*mean/norm/rate)[:, None] * -np.expm1(-np.outer(rate, t))
    return mean @ modes, modes[:, -1] @ np.cos(np.outer(m, z))


def mineral(ax, x, y, depth, rng):
    """Banded stone, with the flat face against the colony."""
    u = np.linspace(0, 164, 200)
    ax.fill_between(x+u, y, y+depth, color='#D8C4A2', lw=0, zorder=3)
    for i in range(1, 6):
        v = y + depth*(i/6 + .035*np.sin(u/17+rng.uniform(0, 6)) + .02*np.sin(u/6+rng.uniform(0, 6)))
        ax.fill_between(x+u, v, y+depth, color='#B59669', alpha=.17, lw=0, zorder=3.1)
        ax.plot(x+u, v, color='#A88A5E', lw=.35, alpha=.7, zorder=3.2)
    dots = rng.uniform((x+1, .08), (x+163, .94), (150, 2))
    ax.scatter(dots[:, 0], y+depth*dots[:, 1], s=rng.uniform(.2, 2.2, 150), lw=0,
               c=[mix('#8F7043', '#FBF4E6', v) for v in rng.choice((.0, .3, .9), 150)], zorder=3.3)
    ax.plot([x, x+164], [y, y], color='#8F7958', lw=.65, zorder=6)


def patch(ax, x, flowing, concentration, ceiling):
    rng = np.random.default_rng(16)
    y = 167
    mineral(ax, x, y, -13, rng)
    # Use the same linear colour scale for both layers.
    a = .63 * concentration[:, None] / ceiling
    rgb = (1-a)*np.array(to_rgb(LAYER)) + a*np.array(to_rgb('#B37BAC'))
    ax.imshow(rgb[:, None, :], extent=(x, x+164, y, y+82), aspect='auto',
              interpolation='bilinear', origin='lower', zorder=1)
    u = np.linspace(0,164,151)
    for i in range(28):
        v = (i+1)*82/29 + 1.8*np.sin(u/9+i*2.7) + .8*np.sin(u/4+i)
        ax.plot(x+u, y+v, color='white', alpha=.50, lw=.5, zorder=2)
    for cx, cy, angle in [(17,12, .23),(49,16,-.45),(83,11,.16),(125,12,.2),
                          (148,31,1.3),(110,36,-.63),(74,36,.57),(29,37,-.35),
                          (13,63,1.24),(42,67,.16),(94,66,-.24),(132,64,.55)]:
        cx += x
        cy += y
        fs.cell(ax, fs.rod(cx, cy, 24, 8, angle, .15), ROD, edge='#113F41')
        fs.cell(ax, fs.rod(cx, cy, 21, 5.2, angle, .22), '#B2D3C4', edge=ROD, z=9)
        t = np.linspace(-7, 7, 70)
        strand = fs._place(np.c_[t, .5 + 1.2*np.sin(t*.88)-.014*t*t], cx,cy,angle)
        ax.plot(*strand.T, color=ROD, lw=.6, zorder=10)
        dots = fs._place(np.c_[rng.uniform(-7,7,9), rng.uniform(-1.5,1.8,9)], cx,cy,angle)
        ax.scatter(*dots.T, s=.6, color=INK, alpha=.5, lw=0, zorder=11)
    if flowing:
        ax.fill_between([x,x+164], y+82, y+105, color='#D3E9F0', lw=0, zorder=1)
        for i in range(6):
            ax.plot(x+u, y+84+i*3.7+.75*np.sin(u/13+2*i), color='white', lw=.7)
        for i in (0,1,2):
            fs.arrow(ax,(x+7+i*50,y+94),(x+50+i*50,y+94), WATER, head=5)
        for i in (26,80,134):
            fs.route(ax, [(x+i,y+73), (x+i+1,y+82), (x+i+5,y+86), (x+i+14,y+87)],
                     SIGNAL, width=.9, head=4)
        ax.plot([x,x+164], [y+82]*2, ls=(0,(2,2)), lw=.6, color=WATER)
    else:
        mineral(ax, x, y+82, 23, rng)


def draw(lang):
    ru = lang == 'ru'
    fig, ax = fs.canvas(297)
    names = ('Под крышкой','Под потоком воды') if ru else ('Sealed','Under flowing water')
    t, z = np.linspace(0,1,501), np.linspace(0,1,301)
    x0, x1, y0 = 27, 269, 31
    label(ax, x0, 138, 'Средняя концентрация сигнала, pM' if ru else
          'Mean signal concentration in the layer, pM', fs.HEAD, weight='bold')
    for v in range(0,101,25):
        y = y0 + .91*v
        ax.plot([x0,x1],[y,y], color=fs.HAIR if v else SOFT, lw=.55)
        label(ax,x0-6,y,str(v),ha='right',color=SOFT)
    for v in np.arange(6)/5:
        x = x0+v*(x1-x0)
        ax.plot([x,x],[y0,y0-3],color=SOFT,lw=.6)
        label(ax,x,y0-10,f'{v:g}',ha='center',color=SOFT)
    label(ax,(x0+x1)/2,7,'Время, s' if ru else 'Time, s',ha='center')
    ax.plot([x0,x0],[y0,y0+91],color=SOFT,lw=.6)
    ax.plot([175,175],[167,189], color=SOFT,lw=.65)
    ax.plot([175,175],[227,249], color=SOFT,lw=.65)
    for y in (167,249):
        ax.plot([172,178],[y,y], color=SOFT,lw=.65)
    label(ax,175,208,f"{inputs()['height_um']:g} µm",8,ha='center',rotation=90)
    for i, (mean, profile) in enumerate(solution(t,z,f) for f in (False,True)):
        x = 1+i*184
        if not i:
            ceiling = mean[-1]
        patch(ax, x, i, profile, ceiling)
        c = WATER if i else SIGNAL
        label(ax,x+82,285,names[i],fs.HEAD,c,weight='bold',ha='center')
        y = y0 + .91*mean
        ax.plot(x0+t*(x1-x0),y,lw=1.6,ls=(0,(4,2)) if i else '-',color=c,zorder=6-i)
        ax.plot(x1,y[-1],marker='s' if i else 'o',ms=4.5,mec=c,mfc='white' if i else c,zorder=8)
        label(ax, x1+9,y[-1]+4,f'{mean[-1]:.3g} pM',10,c,weight='bold')
        label(ax, x1+9,y[-1]-8,names[i],fs.SMALL,c)
    fs.save(fig, 'ch6_signal', lang)


if __name__ == '__main__':
    for language in ('en', 'ru'):
        draw(language)
