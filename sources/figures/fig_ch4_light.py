"""
Figure for Chapter 4: how deep each colour of light gets in the Great
Sippewissett mat, and where the bacteria that use it live. The depths, the
wavelength ranges and the depth ranges are in data/ch4_mat_light.csv and
data/ch4_mat_bacteria.csv. Straight lines join the eight measured wavelengths.
The number and shape of the cells, and the depth of the surface cells, are symbolic.

Run:  python sources/figures/fig_ch4_light.py
"""

import numpy as np
from matplotlib.colors import LinearSegmentedColormap

import figstyle as fs
from ch2_plate import line, shape, table
from figstyle import BODY, GREEN, HEAD, INK, PURPLE, SMALL, SOFT, label, mix

WORDS = {
    "en": dict(seen="visible light", hidden="infrared, invisible to us", wave="wavelength, nm", depth="depth, mm",
               one="1% of the light left", tenth="0.1% left", top="cyanobacteria and diatoms",
               green="green\nsulfur bacteria", purple="purple\nsulfur bacteria", other="purple,\nanother pigment",
               free="no one\nuses it"),
    "ru": dict(seen="видимый свет", hidden="инфракрасный, глазу не виден", wave="длина волны, nm", depth="глубина, mm",
               one="остался 1% света", tenth="осталось 0.1%", top="цианобактерии и диатомеи",
               green="зелёные\nсерные бактерии", purple="пурпурные\nсерные бактерии", other="пурпурные,\nдругой пигмент",
               free="никем\nне занято"),
}
H, LEFT, RIGHT, TOP, BOTTOM = 286, 24, 338, 256, 28
LAST = 1050                          # the longest wavelength in the table
SPECTRUM = [(400, "#6A4BA3"), (450, "#3E63B8"), (500, "#1F9A8A"), (550, "#58A83C"), (590, "#E0BE2E"),
            (630, "#DE7A2A"), (680, "#BF3A2B"), (730, "#7E2A2A"), (800, "#5C4048"), (LAST, "#4B4450")]


def px(nm):
    return LEFT + (np.asarray(nm, float) - 400) / (LAST - 400) * (RIGHT - LEFT)


def py(mm):
    return TOP - np.asarray(mm, float) / 7 * (TOP - BOTTOM)


def light(ax, nm, one, tenth):
    """Colour fades from full at the surface to one tenth of a percent, on a log scale like the measurements."""
    x = np.linspace(400, LAST, 700)
    d1, d2 = np.interp(x, nm, one), np.interp(x, nm, tenth)
    hue = LinearSegmentedColormap.from_list("s", [((w - 400) / (LAST - 400), c) for w, c in SPECTRUM])((x - 400) / (LAST - 400))[:, :3]
    y = np.linspace(0, 7, 500)[:, None]
    lost = np.where(y < d1, 2 * y / d1, 2 + (y - d1) / (d2 - d1))          # powers of ten lost
    share = np.clip(1 - lost / 3.6, 0.0, 1)[:, :, None]
    dark = np.array(mix("#2B2A33", amount=0.0))
    pale = 1 - (1 - hue) * 0.50
    ax.imshow(pale * share + dark * (1 - share), extent=(LEFT, RIGHT, BOTTOM, TOP), aspect="auto", zorder=1)


def crowd(ax, rng, color, box, size, spacing, free=lambda x, y: True):
    x0, x1, y0, y1 = px(box[0]), px(box[1]), py(box[3]), py(box[2])
    ax.fill([x0, x1, x1, x0], [y0, y0, y1, y1], color=mix(color, amount=0.55), alpha=0.42, lw=0, zorder=6)
    line(ax, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], mix(color, amount=0.45), 0.9, z=7)
    m = size[0] / 2 + 0.6
    for x, y in fs.scatter_points(rng, (x0 + m, x1 - m, y0 + m, y1 - m), spacing, free):
        fs.cell(ax, fs.rod(x, y, *size, rng.uniform(0, np.pi)), color, z=9)


def draw(lang):
    w = WORDS[lang]
    rows = [[float(v) for v in r.values()] for r in table("ch4_mat_light")]
    nm, one, tenth = np.array(rows).T
    fig, ax = fs.canvas(H)
    rng = np.random.default_rng(4)
    light(ax, nm, one, tenth)

    strip = LinearSegmentedColormap.from_list("s", [((v - 400) / (LAST - 400), c) for v, c in SPECTRUM])
    ax.imshow(np.linspace(0, 300 / (LAST - 400), 300)[None], cmap=strip, vmin=0, vmax=1, aspect="auto", zorder=3,
              extent=(LEFT, px(700), TOP + 6, TOP + 12))
    ax.fill([px(700), RIGHT, RIGHT, px(700)], [TOP + 6, TOP + 6, TOP + 12, TOP + 12], color="#DADADD", lw=0, zorder=3)
    label(ax, (LEFT + px(700)) / 2, TOP + 21, w["seen"], BODY, INK, ha="center", weight="bold")
    label(ax, (px(700) + RIGHT) / 2, TOP + 21, w["hidden"], BODY, INK, ha="center", weight="bold")
    label(ax, 2, TOP + 21, w["depth"], SMALL, SOFT)

    for mm in range(8):
        label(ax, LEFT - 6, py(mm), str(mm), BODY, SOFT, ha="right")
        line(ax, [(LEFT - 3, py(mm)), (LEFT, py(mm))], SOFT, 0.6)
    for v in range(400, 1001, 100):
        line(ax, [(px(v), BOTTOM), (px(v), BOTTOM - 3)], SOFT, 0.6)
        label(ax, px(v), BOTTOM - 9, str(v), BODY, SOFT, ha="center")
    label(ax, (LEFT + RIGHT) / 2, 7, w["wave"], SMALL, SOFT, ha="center")

    for depth, style, mark in ((one, "-", "white"), (tenth, (0, (3, 2)), "#2B2A33")):
        line(ax, list(zip(px(nm), py(depth))), "white", 1.1, style, z=12)
        ax.scatter(px(nm), py(depth), s=11, facecolor=mark, edgecolor="white", linewidth=0.9, zorder=13)

    # Surface cells: a symbol of the oxygen makers, their depth is not measured here.
    x0, x1 = px(404), px(696)
    for x, y in fs.scatter_points(rng, (x0 + 4, x1 - 4, py(0.85), py(0.12)), 9.5):
        a = rng.uniform(-0.5, 0.5)
        for k in (-1, 0, 1):
            fs.cell(ax, fs.rod(x + 3.1 * k * np.cos(a), y + 3.1 * k * np.sin(a), 3.6, 3.3, a), "#4C8F6B", z=9)

    for r in table("ch4_mat_bacteria"):
        box = [float(r[k]) for k in ("from_nm", "to_nm", "top_mm", "bottom_mm")]
        green = r["bacteria"] == "green"
        crowd(ax, rng, GREEN if green else PURPLE, box, (8.6, 3.9) if green else (9.6, 5.4), 9.6 if green else 11)
    return fig, ax, w


def words(ax, w):
    label(ax, px(708), py(0.45), w["top"], SMALL, INK)
    label(ax, px(596), py(1.45), w["one"], BODY, INK, weight="bold")
    label(ax, px(517), py(3.05), w["tenth"], BODY, "white", ha="right", weight="bold")
    label(ax, px(950), py(5.0), w["free"], SMALL, "white", ha="center")
    label(ax, px(690), py(5.65), w["green"], BODY, mix(GREEN, amount=0.72), ha="right", weight="bold")
    label(ax, px(850), py(1.98), w["purple"], BODY, "#34122A", ha="center", weight="bold")
    label(ax, px(1000), py(6.52), w["other"], BODY, mix(PURPLE, amount=0.75), ha="right", weight="bold")


if __name__ == "__main__":
    for lang in WORDS:
        fig, ax, w = draw(lang)
        words(ax, w)
        fs.save(fig, "ch4_light", lang)
