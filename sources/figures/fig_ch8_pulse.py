"""One pulse at three times. Concentration as a percentage of the feed.
Two samples with nearly identical outlet concentrations in the conservative run
separate when the parent reacts. Parameters and sampling times in data/ch8_pulse.csv.
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.patches import Rectangle, Polygon
from scipy.linalg import solve_banded

import figstyle as fs
from figstyle import INK, SOFT, mix, label

P = dict(length_m=1., porosity=.30, velocity_m_s=1e-5, dispersion_m2_s=1e-6,
         feed_mol_m3_water=1., feed_duration_s=20000, k_off_s_inv=0., k_on_s_inv=1e-5,
         cells=400, step_s=100)
TIMES = (P['feed_duration_s'], 60000, 129600)
WORDS = {
    'en': ('water flow', 'at the outlet', 'no reaction', 'with reaction',
           'distance from inlet, m', 'concentration as % of feed', 'feed ends'),
    'ru': ('течение воды', 'на выходе', 'без реакции', 'с реакцией',
           'от входа, m', 'концентрация в % от входной', 'конец подачи'),
}
TRACER = '#3F6C8F'   # same dissolved substance as in Chapter 10
PALE = mix(TRACER, amount=.58)
LEFT, RIGHT = 31, 227
DASH = (0, (3.3, 2.2))


def pulse(k):
    """Implicit, upwind advection and centered dispersion as in Appendix B."""
    n, dt = int(P['cells']), int(P['step_s'])
    h, u, phi = P['length_m']/n, P['velocity_m_s'], P['porosity']
    adv, spread = u * dt/h, P['dispersion_m2_s'] * dt/h**2
    matrix = np.zeros((3, n))
    matrix[0, 1:] = -spread
    matrix[2, :-1] = -adv - spread
    matrix[1, :] = 1 + adv + 2 * spread + k * dt
    # Inlet total flux imposed, no dispersive flux through the outlet.
    matrix[1, [0, -1]] -= spread
    supply = phi * u * P['feed_mol_m3_water']
    c, frames = np.zeros(n), []
    for t in range(dt, TIMES[-1] + 1, dt):
        c[0] += supply * np.clip(P['feed_duration_s'] - t + dt, 0, dt) / (phi * h)
        c = solve_banded((1, 1), matrix, c)
        if t in TIMES:
            frames.append(100 * c / P['feed_mol_m3_water'])
    return np.array(frames)


OFF, ON = pulse(P['k_off_s_inv']), pulse(P['k_on_s_inv'])


def export():
    """Preserve the actual cell averages used in both panels of the comparison."""
    with (Path(__file__).parent / 'data/ch8_pulse.csv').open('w', encoding='utf-8', newline='') as f:
        f.write("# Source: Chapter 8, section Let the water move. Numerical scheme in Appendix B. "
                "https://github.com/pycckuu/the-book/blob/main/appendices/b-model-toolkit.md\n")
        f.write("# Original calculation in fig_ch8_pulse.py. No external data or artwork, no third-party licence. "
                "Zero initial concentration, total flux inlet, zero dispersive exit.\n")
        f.write("# " + ", ".join(f"{key}={value}" for key, value in P.items()) + "\n")
        f.write("# Cell means as percent of feed concentration. Last cell estimates the outlet. Times from feed start. "
                "The last two samples bracket the conservative peak and match to one decimal place.\n")
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['time_s', 'left_m', 'right_m', 'reaction_off_pct_feed', 'reaction_on_pct_feed'])
        h = P['length_m']/P['cells']
        for t, off, on in zip(TIMES, OFF, ON):
            for j, (a, b) in enumerate(zip(off, on)):
                writer.writerow([t, f'{j*h:.8g}', f'{(j+1)*h:.8g}', f'{a:.12g}', f'{b:.12g}'])


def column(ax, y):
    """The packed length runs exactly from the first to the last cell face."""
    rng = np.random.default_rng(128)
    metal, water = '#6C7E88', '#CEE3ED'
    ax.add_patch(Rectangle((LEFT, y - 8), RIGHT - LEFT, 16, fc='#F0E3CA', ec='none'))
    grains, tints = [], []
    angle = np.arange(7) * (2*np.pi/7)
    for a, b in rng.uniform([LEFT + 1.4, y - 6.7], [RIGHT - 1.4, y + 6.7], size=(610, 2)):
        r = rng.uniform(.72, 1.13, 7) * rng.uniform(.36, 1.3)
        grains.append(np.c_[a + r*np.cos(angle), b + r*np.sin(angle)])
        tints.append(rng.choice(['#D1AF84', '#FBF7EC', '#EBD2A7', '#C6B191']))
    ax.add_collection(PolyCollection(grains, fc=tints, ec='#B59268', lw=.18, zorder=2))
    for sign in (-1, 1):
        a = LEFT if sign < 0 else RIGHT
        pts = [(0, 8), (4, 8), (9, 3), (18, 3), (18, -3), (9, -3), (4, -8), (0, -8)]
        ax.add_patch(Polygon([(a + sign*x, y + dy) for x, dy in pts], ec=metal, fc=water, lw=.7))
        ax.add_patch(Rectangle((a - sign, y - 10), 4*sign, 20, ec=metal, fc='#B9C9CF', lw=.7, zorder=5))
        ax.plot([a + .2*sign]*2, [y - 9, y + 9], color='white', lw=.8, zorder=6)
        ax.plot([LEFT, RIGHT], [y + 8*sign]*2, color=metal, lw=1.1, zorder=4)
    ax.plot([LEFT, RIGHT], [y + 6]*2, color='white', lw=1.3, alpha=.7, zorder=3)
    fs.arrow(ax, (RIGHT + 10, y), (RIGHT + 35, y), TRACER, head=5.5, width=1.35)


def frame(ax, i, base, stop):
    # All rows use one vertical scale, including the small tail after the peak.
    unit = 1.05
    edges = np.linspace(LEFT, RIGHT, OFF.shape[1] + 1)
    for v in range(0, stop + 1, 20):
        y = base + v * unit
        end = LEFT + (RIGHT - LEFT)/4 if i == 0 and v >= 60 else RIGHT
        ax.plot([LEFT, end], [y]*2, color=fs.HAIR if v else SOFT, lw=.55, zorder=1)
        label(ax, LEFT - 6, y, str(v), 8, SOFT, ha='right')
    for x in np.linspace(LEFT, RIGHT, 5):
        top = 40 if i == 0 and x > LEFT + (RIGHT - LEFT)/4 else stop
        ax.plot([x]*2, [base, base + top * unit], color=fs.HAIR, lw=.47, zorder=1)
    # Show each cell over its own interval. No interpolated point at the outlet.
    ax.stairs(base + ON[i] * unit, edges, baseline=base, fill=True, color=PALE, lw=0, zorder=3)
    for data, color, ls in [(ON, TRACER, '-'), (OFF, INK, DASH)]:
        ax.stairs(base + data[i] * unit, edges, baseline=None, color=color, lw=1.4, ls=ls, zorder=4)
    ax.plot([LEFT, RIGHT], [base]*2, color=SOFT, lw=.6, zorder=5)
    # Enlarged values at the exit. Every bar starts at zero.
    for j, data in enumerate((OFF, ON)):
        v = data[i, -1]
        y = base + 31 - j * 18
        length = 4.85 * v
        if v >= .01:
            ax.add_patch(Rectangle((249, y - 4.5), length, 9, fc=PALE if j else 'white',
                                   ec=TRACER if j else INK, lw=1, ls='-' if j else DASH))
        else:
            ax.plot([249, 265], [y, y], color=TRACER if j else INK, ls='-' if j else DASH, lw=1.45)
            length = 18
        label(ax, 253 + length, y, f'{v:.1f}%' if v >= .01 else '<0.01%',
              10, TRACER if j else INK, weight='bold')


def draw(lang):
    flow, outside, off, on, distance, units, ends = WORDS[lang]
    fig, ax = fs.canvas(326)
    column(ax, 312)
    label(ax, 270, 312, flow, 9, TRACER, weight='bold')
    label(ax, LEFT, 286, units, 9, INK, weight='bold')
    label(ax, 269, 286, outside, 9, INK, weight='bold')
    ax.plot([238, 238], [28, 293], color=fs.HAIR, lw=.8)
    for i, (base, stop) in enumerate([(179, 80), (103, 40), (29, 40)]):
        frame(ax, i, base, stop)
        t = f'{TIMES[i]:,} s'.replace(',', ' ' if lang == 'ru' else ',')
        if i == 0:
            label(ax, 105, 261, t, 10, weight='bold')
            label(ax, 105, 249, ends, 9, SOFT)
        else:
            label(ax, LEFT, base + 54, t, 10, weight='bold')
    for x, d in zip(np.linspace(LEFT, RIGHT, 5), ('0', '0.25', '0.5', '0.75', '1')):
        label(ax, x, 20, d, 8, SOFT, ha='center')
    label(ax, (LEFT + RIGHT)/2, 8, distance, 9, INK, ha='center')
    # A single key for profiles and outlet samples.
    for j, caption in enumerate((off, on)):
        y = 263 - 18*j
        ax.plot([249, 265], [y, y], color=TRACER if j else INK, ls='-' if j else DASH, lw=1.45)
        label(ax, 271, y, caption, 9, TRACER if j else INK)
    fs.save(fig, 'ch8_pulse', lang)


export()
for lang in WORDS:
    draw(lang)
