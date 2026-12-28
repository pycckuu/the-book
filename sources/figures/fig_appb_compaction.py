"""Figure B.1: the same water and the same grain, seen from the sediment surface and from the grain.

Schematic. Compaction with 0 < u < w, depth positive downward: during the same time the grain sinks
by w dt and the water by u dt. Seen from the grain, everything is shifted up by w dt, so the water
moves by (u - w) dt, that is, up. The two distances are drawing choices, not measured rates.
Run:  python sources/figures/fig_appb_compaction.py
"""
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle
import figstyle as fs
from figstyle import BODY, HEAD, INK, SOFT, FILL, TEXT, label, mix

HEIGHT = 210
TOP, BOTTOM = 188, 4                   # frame of both views
FACE = 136                              # sediment surface at the start, both views
START = 92                             # grain and water at the start, both views
GRAIN, WATER = 44, 20                   # how far each sinks: w dt and u dt
SAND, RIM = "#D9C39A", "#9A7F50"
OCHER, OCHER_RIM = "#C98A2B", "#7A5012"
BLUE = TEXT["o2"]


def stone(rng, x, y, r):
    t = np.linspace(0, 2 * np.pi, 9, endpoint=False)
    k = r * rng.uniform(.82, 1.12, 9)
    return np.c_[x + k * np.cos(t), y + .86 * k * np.sin(t)]


def view(ax, x0, x1, shift, title, lang):
    """One cut through the same mud; `shift` moves everything drawn at the end of the time."""
    face = FACE + shift
    clip = Rectangle((x0, BOTTOM), x1 - x0, TOP - BOTTOM, transform=ax.transData)
    ax.add_patch(Rectangle((x0, BOTTOM), x1 - x0, TOP - BOTTOM, fc="#DCECF5", ec="none", zorder=0))
    xs = np.linspace(x0, x1, 80)
    wave = face + .9 * np.sin((xs - x0) / 9) + .5 * np.sin((xs - x0) / 4.1)
    ax.add_patch(Polygon(np.vstack([np.c_[xs, wave], [[x1, BOTTOM], [x0, BOTTOM]]]), closed=True,
                         fc="#EAF3F8", ec="none", zorder=1))
    rng = np.random.default_rng(65)
    keep = lambda x, y: y < FACE - 6
    for x, y in fs.scatter_points(rng, (x0 - 6, x1 + 6, BOTTOM - 70, FACE), 12.2, keep):
        r = rng.uniform(4.4, 6.3)
        gx, wx = x0 + 52, x0 + 104
        if any(abs(x - a) < 13 and START - GRAIN - 10 < y < START + 12 for a in (gx, wx)):
            continue
        p = ax.add_patch(Polygon(stone(rng, x, y + shift, r), closed=True, fc=mix(SAND, amount=.25), ec=mix(RIM, amount=.35), lw=.5, zorder=2))
        p.set_clip_path(clip)
    line, = ax.plot(xs, wave, color=RIM, lw=1, zorder=3)
    line.set_clip_path(clip)
    ax.add_patch(Rectangle((x0, BOTTOM), x1 - x0, TOP - BOTTOM, fc="none", ec=SOFT, lw=.7, zorder=20))

    ru = lang == "ru"
    gx, wx = x0 + 52, x0 + 104
    ax.plot([x0 + 22, x1 - 22], [START] * 2, color=SOFT, lw=.7, linestyle=(0, (1, 2)), zorder=4)
    for x, sunk, color, name in ((gx, GRAIN, OCHER_RIM, "w"), (wx, WATER, BLUE, "u")):
        end = START - sunk + shift
        is_grain = name == "w"
        body = lambda y, z, faint: (
            ax.add_patch(Polygon(stone(np.random.default_rng(3), x, y, 7.2), closed=True, zorder=z,
                                 fc=mix(OCHER, amount=.72 if faint else .1), ec=mix(color, amount=.45 if faint else 0), lw=.8))
            if is_grain else
            ax.add_patch(Circle((x, y), 6, zorder=z, fc=mix(FILL["o2"], amount=.75 if faint else .15),
                                ec=mix(color, amount=.45 if faint else 0), lw=1.1)))
        moves = abs(end - START) > 1
        if moves:
            body(START, 5, True)
        body(end, 9, False)
        if is_grain:                    # the cross that marks the grain, also in gray print
            for a, b in ((3, 3), (3, -3)):
                ax.plot([x + a, x - a], [end + b, end - b], color=INK, lw=1, zorder=10)
        if moves:
            sign = np.sign(end - START)
            fs.arrow(ax, (x, START + sign * 1), (x, end - sign * 8.5), color, width=1.2, head=5.5, halo="white", z=12)
    if shift == 0:
        label(ax, gx - 11, START - GRAIN / 2 - 2, r"$w\,\Delta t$", 9.3, OCHER_RIM, ha="right", halo="white", zorder=15)
        label(ax, wx + 10, START - WATER / 2, r"$u\,\Delta t$", 9.3, BLUE, halo="white", zorder=15)
    else:
        label(ax, wx + 10, START + (GRAIN - WATER) / 2, r"$(u-w)\,\Delta t$", 9.3, BLUE, halo="white", zorder=15)
    label(ax, gx, START - GRAIN + shift - 15, "песчинка" if ru else "grain", BODY, OCHER_RIM, ha="center", halo="white", weight="bold", zorder=15)
    label(ax, wx, START - WATER + shift - (15 if shift == 0 else -14), "вода" if ru else "water", BODY, BLUE, ha="center", halo="white", weight="bold", zorder=15)
    label(ax, (x0 + x1) / 2, HEIGHT - 13, title, HEAD, INK, ha="center", va="baseline", weight="bold")


def draw(lang):
    ru = lang == "ru"
    fig, ax = fs.canvas(HEIGHT)
    view(ax, 4, 168, 0, "От поверхности осадка" if ru else "Seen from the surface", lang)
    view(ax, 182, 346, GRAIN, "С песчинки" if ru else "Seen from the grain", lang)
    fs.save(fig, "appb_compaction", lang)


if __name__ == "__main__":
    for lang in ("en", "ru"):
        draw(lang)
