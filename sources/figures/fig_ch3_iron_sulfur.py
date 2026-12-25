"""
Chapter 3: the same cube of iron and sulfur in a protein and in a mineral, at one scale.

Protein: ferredoxin of Clostridium acidurici, PDB 2FDN (Dauter et al. 1997), CC0 (data/ch3_ferredoxin_2fdn.csv).
Mineral: greigite, Fe3S4, cubic, space group Fd-3m, a = 9.876 angstroms, sulfur at u = 0.2505
(Skinner, Erd and Grimaldi 1964, American Mineralogist 49:543; COD 9000123). Atoms are generated
from the symmetry of the crystal.
"""

from itertools import permutations, product

import numpy as np
from matplotlib.patches import Circle
from scipy.interpolate import CubicSpline

import figstyle as fs
from ch3_plate import BODY, HEAD, INK, IRON, SOFT, SULFUR, center, dot, label, line, mix, render, table

CELL, U = 9.876, 0.2505
CLUSTER = 61                                     # number of the iron-sulfur group in the file
LENS = 73                                        # radius of the round window, pt
SCALE = 11.5                                     # points per angstrom, the same for both


def rotation(tilt, turn):
    a, b = np.radians([tilt, turn])
    about_x = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    about_y = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    return about_x @ about_y


def greigite(view):
    """A slice of the crystal, seen along the view, around one Fe4S4 cube: element, position, member of the cube."""
    f = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
    octahedral = [(.5, .5, .5), (.25, .75, 0), (.75, 0, .25), (0, .25, .75)]
    tetrahedral = [(.125, .125, .125), (.875, .375, .375)]
    u = U
    sulfur = [(u, u, u), (.75 - u, .25 - u, u + .5), (.25 - u, u + .5, .75 - u), (u + .5, .75 - u, .25 - u),
              (.75 + u, .25 + u, .5 - u), (-u, -u, -u), (u + .25, .5 - u, .75 + u), (.5 - u, .75 + u, u + .25)]
    middle = np.full(3, 3 / 8)
    atoms = []
    for element, sites in (("Fe", octahedral), ("Fe", tetrahedral), ("S", sulfur)):
        for site, shift, cell in product(sites, f, product((-1, 0, 1), repeat=3)):
            p = (np.mod(np.add(site, shift), 1) + cell - middle) * CELL
            if np.linalg.norm(p) < 8 and abs((view @ p)[2]) < 3.4:
                atoms.append((element, p, np.linalg.norm(p) < 2.6))
    return atoms


def ferredoxin():
    """One cluster, centred, the four cysteines that hold it, and the chain around it."""
    rows = [(r["part"], int(r["residue"]), r["atom"], np.array([float(r[k]) for k in "xyz"]))
            for r in table("ch3_ferredoxin_2fdn")]
    core = [(a, p) for part, n, a, p in rows if part == "cluster" and n == CLUSTER]
    middle = np.mean([p for _, p in core], axis=0)
    atoms = [("Fe" if a.startswith("FE") else "S", p - middle, True) for a, p in core]
    irons = [p for e, p, _ in atoms if e == "Fe"]
    holding = [(n, p - middle) for part, n, _, p in rows if part == "cysteine"
               and min(np.linalg.norm(p - middle - q) for q in irons) < 2.6]
    chain = {n: p - middle for part, n, _, p in rows if part == "chain"}
    return atoms + [("S", p, False) for _, p in holding], chain, [n for n, _ in holding]


def align(moving, fixed):
    """Turn the protein cube so that its atoms point the same way as those of the mineral cube."""
    pick = lambda atoms, e: np.array([p for el, p, core in atoms if core and el == e])
    best = None
    for one, two in product(permutations(range(4)), repeat=2):
        a = np.vstack([pick(moving, "Fe")[list(one)], pick(moving, "S")[list(two)]])
        b = np.vstack([pick(fixed, "Fe"), pick(fixed, "S")])
        w, _, vt = np.linalg.svd(a.T @ b)
        turn = vt.T @ np.diag([1, 1, np.sign(np.linalg.det(vt.T @ w.T))]) @ w.T
        off = np.linalg.norm(a @ turn.T - b)
        if best is None or off < best[0]:
            best = off, turn
    return best[1]


def ball(ax, p, element, core, z):
    color = IRON if element == "Fe" else SULFUR
    if core:
        r = 6.4 if element == "Fe" else 5.6
        dot(ax, p[0], p[1], r, color, mix(color, "#000000", 0.5), 0.6, z)
        dot(ax, p[0] - 0.28 * r, p[1] + 0.32 * r, 0.32 * r, mix(color, amount=0.7), z=z + 0.02)
    else:
        dot(ax, p[0], p[1], 3.4, mix(color, amount=0.55), mix(color, amount=0.2), 0.5, z)


def window(ax, at):
    """A round window: everything drawn through it is cut at the rim."""
    dot(ax, *at, LENS, "#F7F9FA", z=1)
    dot(ax, *at, LENS, "none", SOFT, 0.9, z=60)
    return Circle(at, LENS, transform=ax.transData)


def cluster(ax, atoms, at, view, clip, bond):
    before = len(ax.patches), len(ax.lines)
    points = [(e, view @ p * SCALE + (*at, 0), core, p) for e, p, core in atoms]
    depth = lambda z: 5 + z / 100
    for i, (e, p, core, raw) in enumerate(points):
        for e2, p2, core2, raw2 in points[:i]:
            if {e, e2} == {"Fe", "S"} and np.linalg.norm(raw - raw2) < 2.6:
                both = core and core2
                line(ax, [p[:2], p2[:2]], INK if both else bond, 1.7 if both else 0.9,
                     z=depth((p[2] + p2[2]) / 2) + (2 if both else 0))
    for e, p, core, _ in points:
        ball(ax, p, e, core, depth(p[2]) + (3 if core else 0.5))
    for artist in list(ax.patches)[before[0]:] + list(ax.lines)[before[1]:]:
        artist.set_clip_path(clip)


def ribbon(ax, chain, holding, sulfur, at, view, clip):
    """The smoothed course of the protein chain, and its links to the cluster."""
    numbers = sorted(chain)
    path = np.array([view @ chain[n] for n in numbers]) * SCALE + (*at, 0)
    fine = CubicSpline(np.arange(len(path)), path)(np.linspace(0, len(path) - 1, len(path) * 10))
    # Whole loops lie in one depth band, so that the outline shows only where one passes over another.
    band = np.round(np.interp(fine[:, 2], (-150, 150), (0, 5)))
    cuts = np.flatnonzero(np.diff(band)) + 1
    for start, stop in zip(np.r_[0, cuts], np.r_[cuts, len(fine)]):
        z = 3 + 0.2 * band[start]
        for color, width, dz in (("#B4855F", 6.0, 0), ("#DDB99B", 4.8, 0.05), ("#F0DCCB", 1.5, 0.1)):
            line(ax, fine[start:stop + 1, :2], color, width, z=z + dz, clip_path=clip)
    for n, p in zip(holding, sulfur):
        line(ax, [path[numbers.index(n)][:2], (view @ p * SCALE)[:2] + at], "#A9724F", 1.6, z=4.4, clip_path=clip)


def draw(ru):
    fig, ax = fs.canvas(193)
    say = (lambda en, r: r) if ru else (lambda en, r: en)
    view = rotation(17, 27)
    mineral = greigite(view)
    assert sum(core for _, _, core in mineral) == 8
    protein, chain, holding = ferredoxin()
    turned = view @ align(protein, mineral)
    left, right = np.array([84, 100]), np.array([264, 100])
    clip = window(ax, left)
    ribbon(ax, chain, holding, [p for _, p, core in protein if not core], left, turned, clip)
    cluster(ax, protein, left, turned, clip, "#A9724F")
    cluster(ax, mineral, right, view, window(ax, right), "#B9C0C6")
    center(ax, 84, 183, say("in a protein", "в белке"), HEAD, INK, True)
    center(ax, 264, 183, say("in a mineral", "в минерале"), HEAD, INK, True)
    ball(ax, (12, 9), "Fe", True, 9)
    label(ax, 22, 9, say("iron", "железо"), BODY)
    ball(ax, (66, 9), "S", True, 9)
    label(ax, 75, 9, say("sulfur", "сера"), BODY)
    line(ax, [(118, 9), (125, 9), (132, 9)], "#DDB99B", 4.8)
    label(ax, 138, 9, say("chain of the protein", "цепь белка"), BODY)
    line(ax, [(312, 6), (312 + 2 * SCALE, 6)], INK, 1.2)
    center(ax, 312 + SCALE, 14, "0.2 nm", BODY, INK)
    return fig


if __name__ == "__main__":
    render("ch3_iron_sulfur", draw)
