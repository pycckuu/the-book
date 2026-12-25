"""
Chapter 3: information and catalysis, and the proposed RNA world (schematic).

Solid lines stand for what is observed: DNA encodes proteins, proteins help
copy DNA, RNA carries information and some RNAs catalyze reactions. The dashed
loop is the hypothesis that RNA once copied itself. The RNA strand is generic:
no sequence, no known ribozyme.
"""

import numpy as np
from matplotlib.patches import Circle

import figstyle as fs
from figstyle import HAIR, INK, SMALL, SOFT, arrow, label, mix

# all words in the figure, one dictionary per language
LABELS = {
    "en": dict(
        now="In modern cells", dna="DNA", protein="proteins", encodes="DNA encodes proteins",
        copies="proteins help copy DNA", rna="RNA", info="carries information",
        catalysis="some RNAs\ncatalyze reactions", world="RNA world hypothesis:", ask="could it copy itself?",
        solid="observed", dashed="hypothesis"),
    "ru": dict(
        now="В современных клетках", dna="ДНК", protein="белки", encodes="ДНК кодирует белки",
        copies="белки помогают копировать ДНК", rna="РНК", info="несёт информацию",
        catalysis="некоторые РНК\nускоряют реакции", world="Гипотеза мира РНК:", ask="могла ли РНК копировать себя?",
        solid="наблюдается", dashed="гипотеза"),
}

HEIGHT = 306
STRAND, STRAND2, PROTEIN = "#1F6F78", "#7FB3AE", "#B4683C"
BASES = ("#E0A458", "#5FA08F", "#C97B84", "#8C93C4")            # four bases, not assigned to letters


def tube(ax, x, y, color, width, z, halo=0.0, cap="round", shine=0.03, trim=0):
    """A shaded cord: dark rim, body, highlight."""
    if halo:
        ax.plot(x, y, color="white", linewidth=width + 2 * halo, zorder=z, solid_capstyle="butt")
    rim = slice(trim, len(x) - trim)
    ax.plot(x[rim], y[rim], color=mix(color, "#000000", 0.28), linewidth=width, zorder=z + 0.01, solid_capstyle=cap)
    ax.plot(x, y, color=color, linewidth=width - 1.0, zorder=z + 0.02, solid_capstyle=cap)
    ax.plot(x, np.asarray(y) + width * 0.16, color=mix(color, amount=0.55), linewidth=width * 0.16, zorder=z + shine,
            solid_capstyle=cap)


def helix(ax, cx, cy, half=48.5, amp=13.5, turn=26.0):
    """Right-handed double helix; the strand in front falls from left to right."""
    for k, a in enumerate(np.arange(-half + 3, half - 2, 5.2)):
        h = amp * np.sin(np.pi * a / turn)
        if abs(h) > 3.5:
            one, two = BASES[k % 4], BASES[(k + 2) % 4]
            ax.plot([cx + a] * 2, [cy, cy + h], color=one, linewidth=1.9, zorder=3, solid_capstyle="butt")
            ax.plot([cx + a] * 2, [cy, cy - h], color=two, linewidth=1.9, zorder=3, solid_capstyle="butt")
    x = np.linspace(-half, half, 700)
    for sign, color in ((1, STRAND), (-1, STRAND2)):
        y = sign * amp * np.sin(np.pi * x / turn)
        tube(ax, cx + x, cy + y, color, 4.4, 4)
    for sign, color in ((1, STRAND), (-1, STRAND2)):
        y = sign * amp * np.sin(np.pi * x / turn)
        falling = np.gradient(y, x) < -0.75 * amp * np.pi / turn
        for part in np.split(np.arange(len(x)), np.nonzero(np.diff(falling.astype(int)))[0] + 1):
            if falling[part[0]] and len(part) > 4:
                tube(ax, cx + x[part], cy + y[part], color, 4.4, 5, halo=0.9, cap="butt")


def protein(ax, cx, cy, k=1.25):
    """One continuous folded chain."""
    path = np.array([(-29, 4), (-38, -13), (-13, -19), (-14, -4), (-15, 10), (-23, 16), (-27, 8), (-32, -3), (5, -24),
                     (8, -11), (12, 5), (-8, 26), (-13, 15), (-20, 1), (24, -13), (24, -18), (24, -28), (-9, -16),
                     (-5, 0), (-2, 15), (21, 26), (25, 13), (31, -5), (7, -11), (6, 3), (5, 20), (35, 15), (34, -3)], float)
    path = path * (k, -k) + (cx, cy)
    t = np.linspace(0, 1, 60)[:, None]
    chain = []
    for j in range(0, len(path) - 1, 3):
        a, b, c, d = path[j:j + 4]
        chain.append(((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d)[:-1])
    chain = np.vstack(chain)
    # short overlapping pieces, so that the chain passes over its older parts and slowly changes shade
    pieces = np.arange(0, len(chain) - 8, 8)
    for k, start in enumerate(pieces):
        piece = chain[max(start - 3, 0):start + 9 if k < len(pieces) - 1 else None]
        color = mix(PROTEIN, "#F6D3B3", 0.62 * k / len(pieces))
        z = 4 + 0.05 * k
        if k in (0, len(pieces) - 1):                                 # rounded ends of the chain
            ax.plot(*piece[-1 if k else 0], "o", markersize=5.1, color=color, zorder=z - 0.01, markeredgewidth=0.5,
                    markeredgecolor=mix(color, "#000000", 0.28))
        tube(ax, *piece.T, color, 5.6, z, cap="butt", shine=0.09, trim=1)


def strand(cx, cy):
    """Nucleotide positions of a strand with two hairpins, and its base pairs."""
    pts, pairs = [], []

    def hairpin(x, y, angle, n, loop, rise=9.4, half=9.6):
        c, s = np.cos(angle), np.sin(angle)

        def put(a, b):
            pts.append((x + a * c - b * s, y + a * s + b * c))
        first = len(pts)
        for i in range(n):
            put(-half, i * rise)
        r = loop * rise / 5.4
        centre = (n - 1) * rise + np.sqrt(max(r * r - half * half, 0))
        a0 = np.arctan2(-(centre - (n - 1) * rise), -half)
        a1 = np.arctan2(-(centre - (n - 1) * rise), half)
        for a in np.linspace(a0, a1 - 2 * np.pi, loop + 2)[1:-1]:
            put(r * np.cos(a), centre + r * np.sin(a))
        for i in reversed(range(n)):
            put(half, i * rise)
        last = len(pts) - 1
        pairs.extend((first + i, last - i) for i in range(n))

    pts += [(-64, -42), (-55, -46), (-45, -45), (-36, -38)]
    hairpin(-21, -26, 0.17, 6, 7)
    pts += [(-2, -33), (7, -37), (17, -34)]
    hairpin(30, -21, -0.95, 4, 6)
    pts += [(27, -45), (30, -54), (38, -61), (48, -63)]
    return np.array(pts) + (cx, cy), pairs


def rna(ax, cx, cy):
    pts, pairs = strand(cx, cy)
    line = fs._sample(pts, 24)
    paired = {i for pair in pairs for i in pair}
    for i, j in pairs:
        a, b = pts[i], pts[j]
        ax.plot(*np.array([a, (a + b) / 2]).T, color=BASES[i % 4], linewidth=3.2, zorder=3, solid_capstyle="butt")
        ax.plot(*np.array([(a + b) / 2, b]).T, color=BASES[(i + 2) % 4], linewidth=3.2, zorder=3, solid_capstyle="butt")
    for i, p in enumerate(pts):
        if i not in paired:
            q = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]
            side = np.array([q[1], -q[0]]) / np.hypot(*q)
            ax.plot(*np.array([p, p + 7.0 * side]).T, color=BASES[i % 4], linewidth=3.2, zorder=3, solid_capstyle="round")
    tube(ax, *line.T, STRAND, 4.8, 5)
    return pts


def substrate(ax, x, y):
    """A small molecule held in the fold, and its two parts after the reaction."""
    for dx, dy, color in ((-3.4, 0, "#D98C5F"), (3.4, 0, "#F0C27B"), (-6.0, 27, "#D98C5F"), (6.0, 27, "#F0C27B")):
        ax.add_patch(Circle((x + dx, y + dy), 3.7, facecolor=color, edgecolor=mix(color, "#000000", 0.45), linewidth=0.7,
                            zorder=7))
    arrow(ax, (x, y + 7), (x, y + 20), INK, width=1.0, head=5)


def leader(ax, start, end):
    ax.plot(*np.array([start, end]).T, color="white", linewidth=3.0, zorder=8)
    ax.plot(*np.array([start, end]).T, color=INK, linewidth=0.7, zorder=8.1)
    ax.add_patch(Circle(end, 1.3, facecolor=INK, edgecolor="white", linewidth=0.5, zorder=8.2))


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(HEIGHT)
    strong = dict(size=fs.HEAD, weight="bold")

    # observed today: each molecule needs the other
    label(ax, 6, HEIGHT - 11, t["now"], fs.BODY, SOFT, style="italic")
    helix(ax, 60, 250)
    protein(ax, 291, 253)
    label(ax, 60, 212, t["dna"], color="#1B5E66", ha="center", **strong)
    label(ax, 291, 212, t["protein"], color="#8E4A22", ha="center", **strong)
    arrow(ax, (122, 257), (232, 257), INK, bend=-0.10, width=1.3)
    arrow(ax, (232, 243), (122, 243), INK, bend=-0.10, width=1.3)
    label(ax, 177, 275, t["encodes"], fs.BODY, INK, ha="center")
    label(ax, 177, 225, t["copies"], fs.BODY, INK, ha="center")
    ax.plot([6, 344], [196, 196], color=HAIR, linewidth=0.6)

    # RNA: two observed abilities and one open question
    cx, cy = 98, 94
    pts = rna(ax, cx - 2, cy + 6)
    substrate(ax, cx + 12, cy + 8)
    a = np.radians(np.linspace(163, -170, 400))
    loop = np.c_[cx + 90 * np.cos(a), cy + 88 * np.sin(a)]
    fs._arrow(ax, loop, SOFT, width=1.5, dashed=True, head=8)
    label(ax, cx - 32, 26, t["rna"], color="#1B5E66", ha="center", **strong)

    left = 210
    label(ax, left, 160, t["catalysis"], fs.BODY, INK)
    leader(ax, (left - 4, 160), (cx + 22, cy + 35))
    label(ax, left, 118, t["info"], fs.BODY, INK)
    leader(ax, (left - 4, 118), tuple(0.62 * pts[33] + 0.38 * pts[30:36].mean(axis=0)))
    label(ax, left, 74, t["world"], fs.BODY, INK, weight="bold")
    label(ax, left, 62, t["ask"], fs.BODY, INK)
    ax.plot([cx + 90 + 3, left - 4], [74, 74], color=SOFT, linewidth=0.7, zorder=8)

    # what the two kinds of line mean
    x = left
    for word, style in (("solid", "-"), ("dashed", (0, (3.2, 2)))):
        ax.plot([x, x + 19], [18, 18], color=INK if word == "solid" else SOFT, linewidth=1.4, linestyle=style,
                dash_capstyle="butt", solid_capstyle="butt")
        x += 23 + fs.width_of(label(ax, x + 23, 18, t[word], SMALL, SOFT)) + 11
    fs.save(fig, "ch3_rna_world", lang)


for lang in LABELS:
    draw(lang)
