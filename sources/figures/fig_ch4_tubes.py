"""Figure 4.4: a row of tubes with the same enzyme and twice the free substrate in each next one.

Calculated from the equation of Michaelis and Menten, V/Vmax = s/(1 + s) with s = [S]/Km.
18 enzyme molecules per tube, round(18 s/(1 + s)) of them busy; 8 s marks for free substrate.
Run:  python sources/figures/fig_ch4_tubes.py
"""
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle, Wedge
import figstyle as fs
from figstyle import INK, SOFT, HAIR, FILL, TEXT, label, mix

S = 2.0 ** np.arange(-3, 5)                     # 1/8 ... 16 times Km
V = S / (1 + S)
NAMES = ("1/8", "1/4", "1/2", "1", "2", "4", "8", "16")
X = 52 + 40 * np.arange(8)
ENZYME, FOOD = "#8E6BB0", FILL["organic"]
BASE, TOP, GROUND, CEIL = 152, 246, 34, 114     # tubes; bars from GROUND, Vmax at CEIL


def enzyme(ax, x, y, busy, turn):
    """A round body with a notch, the active site; busy ones hold a molecule."""
    a = np.degrees(turn)
    ax.add_patch(Wedge((x, y), 3.5, a + 32, a + 328, fc=mix(ENZYME, amount=.1 if busy else .62),
                       ec=mix(ENZYME, "#000000", .35), lw=.45, zorder=8))
    if busy:
        ax.add_patch(Circle((x + 2.3 * np.cos(turn), y + 2.3 * np.sin(turn)), 1.45, fc=FOOD, ec="white", lw=.3, zorder=9))


def tube(ax, i, rng):
    x, w = X[i], 14.5
    t = np.linspace(np.pi, 2 * np.pi, 40)
    glass = np.vstack([[x - w, TOP + 9], np.c_[x + w * np.cos(t), BASE + w + w * np.sin(t)], [x + w, TOP + 9]])
    water = np.vstack([[x - w, TOP], np.c_[x + w * np.cos(t), BASE + w + w * np.sin(t)], [x + w, TOP]])
    ax.add_patch(Polygon(water, closed=True, fc="#E6F1F6", ec="none", zorder=2))
    ax.plot([x - w, x + w], [TOP, TOP], color="#8DB4C6", lw=.7, zorder=3)
    ax.plot(*glass.T, color="#7E8C94", lw=1.1, zorder=12)
    ax.plot([x - w - 1.6, x + w + 1.6], [TOP + 9] * 2, color="#7E8C94", lw=1.6, solid_capstyle="round", zorder=12)
    ax.plot([x - w + 3, x - w + 3], [BASE + 16, TOP - 6], color="white", lw=1.4, alpha=.8, zorder=11)
    inside = lambda a, b: abs(a - x) < w - 4.4 and (b > BASE + w or np.hypot(a - x, b - BASE - w) < w - 4.4) and b < TOP - 4.5
    spots = fs.scatter_points(rng, (x - w, x + w, BASE, TOP), 8.1, inside)
    while len(spots) < 18:
        spots = fs.scatter_points(rng, (x - w, x + w, BASE, TOP), 7.6, inside)
    spots = spots[np.argsort(-spots[:, 1])][np.linspace(0, len(spots) - 1, 18).round().astype(int)]
    busy = np.zeros(18, bool); busy[rng.permutation(18)[:int(round(18 * V[i]))]] = True
    for (a, b), on in zip(spots, busy):
        enzyme(ax, a, b, on, rng.uniform(0, 2 * np.pi))
    n = int(round(8 * S[i]))
    free = lambda a, b: abs(a - x) < w - 1.6 and (b > BASE + w or np.hypot(a - x, b - BASE - w) < w - 1.6) and b < TOP - 1.5 \
        and np.min(np.hypot(*(spots - (a, b)).T)) > 4.3
    pts = fs.scatter_points(rng, (x - w, x + w, BASE, TOP), 1.9, free, 30000)
    ax.scatter(*pts[:n].T, s=2.4, color=FOOD, lw=0, zorder=7)
    return len(pts[:n])


def draw(lang):
    ru = lang == "ru"
    fig, ax = fs.canvas(292)
    rng = np.random.default_rng(1913)
    label(ax, 4, 282, "Фермента поровну, свободного субстрата каждый раз вдвое больше" if ru else
          "The same amount of enzyme, twice the free substrate in each next tube", 9, INK, weight="bold")
    for i in range(8):
        drawn = tube(ax, i, rng)
        assert drawn == round(8 * S[i])
    enzyme(ax, 8, 266, False, 0); label(ax, 15, 266, "свободен" if ru else "free", 8, SOFT)
    enzyme(ax, 68, 266, True, 0); label(ax, 75, 266, "занят" if ru else "busy", 8, SOFT)
    ax.scatter([124], [266], s=3.2, color=FOOD, lw=0); label(ax, 129, 266, "субстрат" if ru else "substrate", 8, TEXT["organic"])
    label(ax, 4, 138, "Продукт за секунду, доля предела" if ru else "Product per second, share of the top speed", 8, INK, weight="bold")
    for v, name in ((0, "0"), (.5, "1/2"), (1, "1")):
        y = GROUND + v * (CEIL - GROUND)
        ax.plot([32, 346], [y, y], color=INK if v == 1 else HAIR, lw=.8 if v == 1 else .5,
                linestyle=(0, (3.2, 2)) if v == 1 else "-", zorder=1)
        label(ax, 28, y, name, 8, SOFT, ha="right")
    label(ax, 34, CEIL + 7, r"$V_{\mathrm{max}}$", 10, INK)
    for i in range(8):
        h = V[i] * (CEIL - GROUND)
        ax.add_patch(Rectangle((X[i] - 10, GROUND), 20, h, fc=mix(ENZYME, amount=.45 if i != 3 else .1), ec=ENZYME, lw=.7, zorder=4))
        label(ax, X[i], 24, NAMES[i], 8, INK, ha="center", weight="bold" if i == 3 else "normal")
    label(ax, 189, 10, "свободный субстрат, в единицах $K_m$" if ru else "free substrate, in units of $K_m$", 9.3, INK, ha="center")
    fs.arrow(ax, (X[0] + 3, GROUND + 25), (X[1] - 3, GROUND + 25), SOFT, width=.8, head=4.5)
    label(ax, (X[0] + X[1]) / 2, GROUND + 34, "почти ×2" if ru else "nearly ×2", 8, SOFT, ha="center")
    fs.arrow(ax, (X[6] + 3, CEIL + 6), (X[7] - 3, CEIL + 6), SOFT, width=.8, head=4.5)
    label(ax, (X[6] + X[7]) / 2, CEIL + 15, "почти то же" if ru else "hardly more", 8, SOFT, ha="center")
    fs.save(fig, "ch4_tubes", lang)


if __name__ == "__main__":
    for lang in ("en", "ru"):
        draw(lang)
