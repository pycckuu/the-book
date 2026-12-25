"""
Shared drawing style for the book figures.

One canvas unit is one printed point, the canvas is 350 pt (4.86 in) wide, and
figures are saved at print size, so a font size written here is the size the
reader sees. Nothing may be scaled afterwards.

Rules shared by all plates: one substance, one colour; pale fills with dark
labels; hatching only for lost material; no title or header inside the image;
no text, index or charge below 7.2 pt. save() checks the text rules.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import _mathtext
from matplotlib.colors import to_rgb
from matplotlib.patches import PathPatch, Polygon
from matplotlib.path import Path as MPath

WIDTH = 350.0                       # text column of the book, pt
ROOT = Path(__file__).resolve().parents[2]
BOOK = {"en": ROOT / "sources/img", "ru": ROOT / "translations/ru/img"}
GUIDE = {lang: ROOT / "courses/modeling-guide/figures" / lang for lang in ("en", "ru")}
DPI = 450                           # at print size; keeps screens and e-readers sharp

# ── type, in printed points ────────────────────────────────────────────────
# Sizes such as 8.5 or 9.5 make the PDF writer misplace spaces in Russian words.
HEAD, BODY, SMALL, CHEM = 9.0, 8.0, 7.4, 10.0
# Sub- and superscripts are drawn at 0.78 of the formula, so a 9.5 pt formula
# keeps 7.4 pt indices (the library default of 0.7 would give 6.6 pt).
SMALLEST = 7.2
_mathtext.SHRINK_FACTOR = 0.78

plt.rcParams.update({
    "font.family": "PT Sans", "font.size": BODY,
    "mathtext.fontset": "custom", "mathtext.rm": "PT Sans",
    "mathtext.it": "PT Sans:italic", "mathtext.bf": "PT Sans:bold",
    "mathtext.cal": "PT Sans", "mathtext.fallback": "stixsans",
    "axes.linewidth": 0.6, "axes.edgecolor": "#8A8F94", "axes.labelcolor": "#23292E",
    "xtick.color": "#5B6268", "ytick.color": "#5B6268",
    "xtick.labelsize": SMALL + 0.3, "ytick.labelsize": SMALL + 0.3,
    "text.hinting": "none", "text.hinting_factor": 1,   # same letter spacing in PNG and PDF
    "pdf.fonttype": 42, "svg.fonttype": "none",
})

# ── colour: one substance, one colour, in every chapter ────────────────────
# fill = areas and marks, ink = lines and text (contrast on white >= 4.5).
INK, SOFT, HAIR = "#23292E", "#5B6268", "#C9CDD0"
FILL = dict(o2="#7DBDE8", no3="#3D9E8C", mn="#7E57A6", fe="#B84C22",
            so4="#E8B93B", ch4="#4A4B50", s0="#F4D94E", h2s="#7C7A3A", organic="#7A5A3E")
TEXT = dict(o2="#1D6699", no3="#12695C", mn="#6C4793", fe="#A03F17",
            so4="#806000", ch4="#3A3B40", h2s="#5F5D25", organic="#65482F")
GREEN, PURPLE = "#5E9A57", "#B0648F"            # phototrophs of the Chapter 4 mat
LOSS = "#A8324A"                    # material lost, cells killed



def mix(color, other="#FFFFFF", amount=0.5):
    a, b = np.array(to_rgb(color)), np.array(to_rgb(other))
    return tuple(a * (1 - amount) + b * amount)


def canvas(height, bottom=0):
    """A blank page of 350 x height points; coordinates are printed points."""
    fig = plt.figure(figsize=(WIDTH / 72, height / 72), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, WIDTH), ylim=(bottom, bottom + height))
    ax.axis("off")
    return fig, ax


def label(ax, x, y, text, size=BODY, color=INK, halo=None, **kw):
    kw = {"ha": "left", "va": "center", "linespacing": 1.12, "zorder": 20, **kw}
    if halo is not None:
        kw["path_effects"] = [pe.withStroke(linewidth=2.4, foreground=halo)]
    return ax.text(x, y, text, fontsize=size, color=color, **kw)


def arrow(ax, start, end, color=INK, bend=0.0, **kw):
    """A straight or evenly bent arrow."""
    (x0, y0), (x1, y1) = start, end
    middle = ((x0 + x1) / 2 + bend * (y1 - y0), (y0 + y1) / 2 - bend * (x1 - x0))
    t = np.linspace(0, 1, 240)[:, None]
    control = 2 * np.array(middle) - (np.array(start) + np.array(end)) / 2
    curve = (1 - t) ** 2 * np.array(start) + 2 * t * (1 - t) * control + t ** 2 * np.array(end)
    return _arrow(ax, curve, color, **kw)


def route(ax, points, color=INK, **kw):
    """An arrow that follows a smooth route through the points."""
    return _arrow(ax, _sample(points), color, **kw)


def smooth(points, closed=False):
    """A smooth path through the points (Catmull-Rom as cubic Bezier)."""
    p = np.asarray(points, float)
    q = np.vstack([p[-1], p, p[:2]]) if closed else np.vstack([p[0], p, p[-1]])
    verts, codes = [q[1]], [MPath.MOVETO]
    for i in range(1, len(q) - 2):
        verts += [q[i] + (q[i + 1] - q[i - 1]) / 6, q[i + 1] - (q[i + 2] - q[i]) / 6, q[i + 1]]
        codes += [MPath.CURVE4] * 3
    return MPath(verts, codes)


def _sample(points, n=120):
    path = smooth(points)
    v, out = path.vertices, []
    t = np.linspace(0, 1, n)[:, None]
    for i in range(0, len(v) - 1, 3):
        a, b, c, d = v[i:i + 4]
        out.append((1 - t) ** 3 * a + 3 * t * (1 - t) ** 2 * b + 3 * t ** 2 * (1 - t) * c + t ** 3 * d)
    return np.vstack(out)


def _arrow(ax, curve, color, width=1.1, dashed=False, head=6.0, halo=None, z=15):
    """Line plus a solid head; only the line is dashed, only the line has a halo."""
    curve = np.asarray(curve, float)
    tip = curve[-1]
    away = np.hypot(*(curve - tip).T)
    stop = np.nonzero(away >= head * 0.8)[0][-1]
    line, base = curve[:stop + 1], curve[stop]
    u = (tip - base) / np.hypot(*(tip - base))
    side = np.array([-u[1], u[0]]) * head * 0.40
    back = tip - u * head
    if halo is not None:
        ax.plot(*line.T, color=halo, linewidth=width + 2, solid_capstyle="butt", zorder=z - 0.2)
    ax.plot(*line.T, color=color, linewidth=width, zorder=z, dash_capstyle="butt", solid_capstyle="butt",
            linestyle=(0, (3.2, 2)) if dashed else "-")
    shape = [tip, back + side, tip - u * head * 0.78, back - side]
    if halo is not None:
        ax.add_patch(Polygon(shape, closed=True, facecolor=halo, edgecolor=halo, linewidth=2, joinstyle="round",
                             zorder=z - 0.1))
    ax.add_patch(Polygon(shape, closed=True, facecolor=color, linewidth=0, zorder=z + 0.1))


def _place(shape, x, y, angle):
    c, s = np.cos(angle), np.sin(angle)
    return shape @ np.array([[c, s], [-s, c]]) + (x, y)


def rod(x, y, length, width, angle=0.0, curve=0.0, n=13):
    """Outline of a rod-shaped cell; curve > 0 bends it into a vibrio."""
    r = width / 2
    half = max(length / 2 - r, 1e-3)
    t = np.linspace(-half, half, n)
    mid = np.c_[t, curve * width * (1 - (t / half) ** 2)]
    d = np.gradient(mid, axis=0)
    d /= np.hypot(*d.T)[:, None]
    normal = np.c_[-d[:, 1], d[:, 0]] * r
    a1 = np.arctan2(d[-1, 1], d[-1, 0]) + np.linspace(np.pi / 2, -np.pi / 2, 9)[1:-1]
    a0 = np.arctan2(d[0, 1], d[0, 0]) + np.linspace(-np.pi / 2, -3 * np.pi / 2, 9)[1:-1]
    shape = np.vstack([mid + normal, mid[-1] + r * np.c_[np.cos(a1), np.sin(a1)],
                       (mid - normal)[::-1], mid[0] + r * np.c_[np.cos(a0), np.sin(a0)]])
    return _place(shape - (0, curve * width * 0.5), x, y, angle)


def cell(ax, outline, color, z=8, alpha=1.0, edge=None):
    """Draw one symbolic cell: soft body, darker membrane."""
    ax.add_patch(PathPatch(smooth(outline, closed=True), facecolor=mix(color, amount=0.28),
                           edgecolor=edge or mix(color, "#000000", 0.32), linewidth=0.45,
                           alpha=alpha, zorder=z))


def scatter_points(rng, box, spacing, keep=lambda x, y: True, tries=9000):
    """Random points in box = (x0, x1, y0, y1), none closer than spacing."""
    pts = np.empty((0, 2))
    for x, y in np.c_[rng.uniform(box[0], box[1], tries), rng.uniform(box[2], box[3], tries)]:
        if keep(x, y) and (not len(pts) or np.min(np.hypot(*(pts - (x, y)).T)) > spacing):
            pts = np.vstack([pts, (x, y)])
    return pts


def chem(formula):
    """Bold formula; charges are grouped so that no operator space creeps in."""
    return r"$\mathbf{" + formula.replace("+}", "{+}}").replace("-}", "{-}}") + "}$"


def width_of(text):
    fig = text.figure
    return text.get_window_extent(fig.canvas.get_renderer()).width * 72 / fig.dpi


def check(fig, name):
    """Every text is large enough, on the page and clear of every other text."""
    fig.canvas.draw()
    texts = [t for ax in fig.axes for t in ax.texts if t.get_text()]
    boxes = [t.get_window_extent() for t in texts]
    for i, (t, box) in enumerate(zip(texts, boxes)):
        words = t.get_text()
        size = t.get_fontsize() * (_mathtext.SHRINK_FACTOR if "_" in words or "^" in words else 1)
        assert size >= SMALLEST, (name, words, size)
        assert fig.bbox.contains(*box.p0) and fig.bbox.contains(*box.p1), (name, words, "outside the page")
        for other, near in zip(texts[i + 1:], boxes[i + 1:]):
            deep = min(box.x1, near.x1) - max(box.x0, near.x0), min(box.y1, near.y1) - max(box.y0, near.y0)
            if min(deep) * 72 / fig.dpi > 0.8:
                print("CHECK", name, repr(words), repr(other.get_text()), "overlap")


def save(fig, name, lang, folders=BOOK):
    """Check the text rules, then write <name>.png for one language."""
    check(fig, f"{name} ({lang})")
    fig.savefig(folders[lang] / f"{name}.png", dpi=DPI, facecolor="white")
    print("Saved", (folders[lang] / f"{name}.png").relative_to(ROOT))
    plt.close(fig)
