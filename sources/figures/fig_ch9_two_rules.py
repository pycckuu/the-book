"""Figure 9.5: one new food and two rules for who takes it. The numbers are the imagined ones of the text.

Run:  python sources/figures/fig_ch9_two_rules.py
"""
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch
import figstyle as fs
from figstyle import INK, SOFT, HAIR, FILL, TEXT, LOSS, label, mix

A, B, FOOD = "#2F7F86", "#C98A2B", FILL["organic"]
U = 15.0                                         # points per 1 µg a day; one row of four cells


def pile(ax, x, y0, n, who, rng, new=False):
    c = A if who == "A" else B
    for r in range(n):
        for k in range(4):
            cx, cy = x + (k - 1.5) * 9.4 + rng.uniform(-.5, .5), y0 + (r + .5) * U
            q = fs.rod(cx, cy, 8.8, 5.2, rng.uniform(-.16, .16)) if who == "A" else fs.rod(cx, cy, 8.0, 7.2, rng.uniform(-.4, .4))
            fs.cell(ax, q, c)
            ax.scatter(*(q.mean(0) + rng.uniform(-1.4, 1.4, (4, 2))).T, s=.5, color=mix(c, "#000000", .4), lw=0, zorder=9)
    if new:
        for k in range(3):
            ax.add_patch(Circle((x - 9 + 9 * k, y0 - 7), 2.7, fc=FOOD, ec="white", lw=.4, zorder=9))


def panel(ax, x0, x1, title, a, b, switch, total, note, ru, rng, y0):
    ax.add_patch(FancyBboxPatch((x0, y0 - 28), x1 - x0, 158, boxstyle="round,pad=0,rounding_size=5", fc="#F6F4EF", ec="#D8D2C4", lw=.6, zorder=0))
    label(ax, (x0 + x1) / 2, y0 + 116, title, 9, INK, weight="bold", ha="center")
    xa, xb = x0 + (x1 - x0) * .29, x0 + (x1 - x0) * .73
    for x, n, who in ((xa, a, "A"), (xb, b, "B")):
        pile(ax, x, y0, n, who, rng, switch == who)
        label(ax, x, y0 - 19, who, 10, A if who == "A" else TEXT["so4"], weight="bold", ha="center")
        label(ax, x, y0 + n * U + 7, str(n), 9, INK, weight="bold", ha="center")
    ax.plot([x0 + 5, x1 - 5], [y0, y0], color=SOFT, lw=.7, zorder=2)
    ax.plot([x0 + 5, x1 - 5], [y0 + 2 * U] * 2, color=LOSS, lw=1.1, linestyle=(0, (3.2, 2)), zorder=14)
    if total:
        label(ax, (x0 + x1) / 2, y0 - 39, total, 9, INK, weight="bold", ha="center")
    label(ax, (x0 + x1) / 2, y0 - 52, note, 8, SOFT, ha="center")


def draw(lang):
    ru = lang == "ru"
    fig, ax = fs.canvas(228)
    rng = np.random.default_rng(1956)
    label(ax, 4, 220, "Новая биомасса, µg в сутки" if ru else "New biomass, µg a day", 9, INK, weight="bold")
    ax.plot([192, 208], [220, 220], color=LOSS, lw=1.1, linestyle=(0, (3.2, 2)))
    label(ax, 212, 220, "потери, 2 µg в сутки" if ru else "losses, 2 µg a day", 8, LOSS)
    y0 = 72
    t = (("Сейчас", "Пищу меняет тот,\nкому не хватает", "Пищу меняет тот,\nкто даст больше") if ru else
         ("Now", "The one that falls short\nswitches", "The one that gains most\nswitches"))
    panel(ax, 3, 97, t[0], 1, 2, None, "вместе 3" if ru else "together 3", "A убывает" if ru else "A is shrinking", ru, rng, y0)
    panel(ax, 105, 222, t[1], 3, 2, "A", "вместе 5" if ru else "together 5", "A растёт, B держится" if ru else "A grows, B holds", ru, rng, y0)
    panel(ax, 230, 347, t[2], 1, 6, "B", "вместе 7" if ru else "together 7", "A убывает дальше" if ru else "A goes on shrinking", ru, rng, y0)
    for k in range(3):
        ax.add_patch(Circle((9 + 7.5 * k, 6), 2.7, fc=FOOD, ec="white", lw=.4))
    label(ax, 32, 6, "новая пища, хватает на одну группу" if ru else "the new food, enough for one group", 8, TEXT["organic"])
    fs.save(fig, "ch9_two_rules", lang)


if __name__ == "__main__":
    for lang in ("en", "ru"):
        draw(lang)
