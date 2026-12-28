"""
Chapter 10: a measured hydrocarbon plume at Bemidji, Minnesota (data, USGS 2021).

Top: drawn cross-section of the glacial outwash sand aquifer along the North Oil
Pool centerline, showing the residual crude oil body (1979 spill) at the water
table, pale schematic redox zones, and monitoring well positions. Bottom: exact
primary pumped-well concentrations from the August 2021 USGS campaign (16-19 Aug
2021; data/ch10_bemidji_plume.csv, doi:10.5066/P13XWSBM), aligned on the same
distance axis in metres, with the upgradient reference well (-200 m) separated on
the left. Open symbols mark values below the reporting limit (LT).
"""

import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.patches import Circle, PathPatch, Polygon, Rectangle

import figstyle as fs
from figstyle import FILL, HAIR, INK, SMALL, SOFT, TEXT, WIDTH, chem, label, mix

HERE = Path(__file__).resolve().parent

LABELS = {
    "en": dict(
        spill="oil from 1979\nin the pores",
        table="water table",
        flow="flow",
        bg_well="background\n−200 m",
        o2_bg="O$_2$ 8.4 mg/L\nSO$_4^{2-}$ 5.0 mg/L",
        anoxic="little or no oxygen",
        benz_title="Benzene",
        benz_unit="µg/L",
        ch4_title="Methane",
        fe_title="Dissolved iron",
        mn_title="Manganese",
        mg_unit="mg/L",
        gone="below 0.1 µg/L\nat 125 m",
        fe_note="iron-rich water\nfrom 35 to 101 m",
        mn_note="Mn rises as\nFe drops",
        xaxis="Distance downstream from the middle of the oil, m",
        open_note="below reporting limit",
        bg_short="−200",
    ),
    "ru": dict(
        spill="нефть 1979 года\nв порах",
        table="уровень грунтовых вод",
        flow="поток",
        bg_well="фон\n−200 m",
        o2_bg="O$_2$ 8.4 mg/L\nSO$_4^{2-}$ 5.0 mg/L",
        anoxic="кислорода почти нет",
        benz_title="Бензол",
        benz_unit="µg/L",
        ch4_title="Метан",
        fe_title="Растворённое железо",
        mn_title="Марганец",
        mg_unit="mg/L",
        gone="ниже 0.1 µg/L\nна 125 m",
        fe_note="много железа\nот 35 до 101 m",
        mn_note="Mn растёт, когда\nFe падает",
        xaxis="Расстояние вниз по потоку от середины нефтяного пятна, m",
        open_note="ниже предела определения",
        bg_short="−200",
    ),
}

HEIGHT = 326.0
X_BG = 42.0                   # x-centre of upgradient background column (-200 m)
X0, X1 = 68.0, 338.0          # linear axis for 0 .. 160 m downgradient
DMIN, DMAX = 0.0, 160.0

# vertical bands (pt) - generous spacing so track titles sit cleanly above each plot
Y_SCENE0, Y_SCENE1 = 240.0, 324.0
TRACKS = [
    ("benzene_ug_L", 184.0, 219.0, 2400.0, [0, 1000, 2000], FILL["organic"], TEXT["organic"], "o"),
    ("ch4_mg_L",     132.0, 167.0, 15.5,   [0, 5, 10, 15],  FILL["ch4"],     TEXT["ch4"],     "s"),
    ("fe_mg_L",       80.0, 115.0, 33.0,   [0, 15, 30],     FILL["fe"],      TEXT["fe"],      "^"),
    ("mn_mg_L",       28.0,  63.0, 3.1,    [0, 1.5, 3],     FILL["mn"],      TEXT["mn"],      "D"),
]


def load_data():
    rows = []
    with (HERE / "data/ch10_bemidji_plume.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            rec = {"well": r["well"], "dist_m": float(r["dist_m"]), "depth_ft": float(r["well_depth_ft"])}
            for col in ("benzene_ug_L", "ch4_mg_L", "fe_mg_L", "mn_mg_L", "so4_mg_L", "o2_mg_L"):
                rec[col] = float(r[col])
                rec[col + "_qual"] = r[col + "_qual"].strip()
            rows.append(rec)
    bg = [r for r in rows if r["dist_m"] < 0][0]
    plume = sorted([r for r in rows if r["dist_m"] >= 0], key=lambda d: d["dist_m"])
    return bg, plume


BG, PLUME = load_data()


def dx(dist_m):
    return X0 + (X1 - X0) * (np.asarray(dist_m, float) - DMIN) / (DMAX - DMIN)


def trees(ax, rng, xs, ys, heights, color, z):
    polys, colors = [], []
    for x, y, h in zip(xs, ys, heights):
        c = mix(color, INK, rng.uniform(0.0, 0.22))
        w = h * rng.uniform(0.14, 0.22)
        polys.append([(x - 0.08 * w, y), (x + 0.08 * w, y), (x, y + 0.92 * h)])
        colors.append(mix(c, INK, 0.30))
        for j in range(4):
            by = y + h * (0.18 + 0.19 * j)
            r = w * (1.0 - 0.18 * j)
            dy = h * (0.30 - 0.02 * j)
            polys.append([(x, by + dy), (x - r, by), (x + r, by)])
            colors.append(mix(c, "#D6D1A8", rng.uniform(0.0, 0.12)))
    ax.add_collection(PolyCollection(polys, fc=colors, ec="none", zorder=z))


def draw_aquifer_scene(ax, t, rng):
    """Top cross-section: Bemidji glacial sand aquifer, oil lens, and well lines."""
    xs = np.linspace(12.0, WIDTH - 6.0, 400)

    def ground(x):
        return 302.0 + 2.2 * np.sin((x - 40.0) / 55.0) - 0.022 * (x - 40.0) + 0.6 * np.sin(x / 17.0)

    def wt(x):
        return 285.0 - 0.022 * (x - 40.0)

    # Sky wash clipped to scene box
    clip = Rectangle((12.0, Y_SCENE0), WIDTH - 18.0, Y_SCENE1 - Y_SCENE0, transform=ax.transData)
    sky = np.linspace(0, 1, 80)[:, None]
    sky_rgb = np.array(mix("#FBF7EC", "#D8EBF2", sky[..., None]))
    im = ax.imshow(sky_rgb, extent=(12.0, WIDTH - 6.0, 294.0, Y_SCENE1), origin="lower", aspect="auto", zorder=0)
    im.set_clip_path(clip)

    # Distant northern Minnesota treeline (clear sky left open for oil label)
    tx = np.arange(16.0, WIDTH - 10.0, 5.4)
    tx = tx[(tx < 126) | (tx > 236)]
    ty = ground(tx) - 0.6
    trees(ax, rng, tx, ty, rng.uniform(7.5, 14.0, len(tx)), "#5B7862", 1.2)

    # Dry and saturated sand
    ax.fill_between(xs, Y_SCENE0, ground(xs), color="#F1E5CC", lw=0, zorder=2)
    ax.fill_between(xs, Y_SCENE0, wt(xs), color="#EDE9DF", lw=0, zorder=2.2)

    # Soft redox zone washes below water table (matching Bemidji measured ranges)
    gx, gy = np.meshgrid(np.linspace(X0 - 12, X1, 320), np.linspace(Y_SCENE0, 289.0, 120))
    depth = wt(gx) - gy
    img = np.zeros(gx.shape + (4,))

    def ease(u):
        u = np.clip(u, 0.0, 1.0)
        return u * u * (3.0 - 2.0 * u)

    # Left clean oxygenated aquifer wash
    ox_box = Rectangle((12.0, Y_SCENE0), X0 - 22.0, 52.0, fc=mix(FILL["o2"], amount=0.76), ec="none", zorder=2.4)
    ox_box.set_clip_path(PathPatch(fs.MPath(np.vstack([np.c_[xs, wt(xs)], [[WIDTH - 6, Y_SCENE0], [12, Y_SCENE0]]])),
                                   transform=ax.transData))
    ax.add_patch(ox_box)

    # Nested plume zones: Mn fringe -> Fe core -> CH4 inner core
    zones = [
        ("mn",  dx(105), dx(160), 25.0, 17.0, 0.58),
        ("fe",  dx(-4),  dx(122), 20.0, 18.0, 0.56),
        ("ch4", dx(-4),  dx(72),  15.0, 12.0, 0.48),
    ]
    for key, a, b, mid_d, half_d, tint in zones:
        u = np.clip((gx - a) / max(b - a, 1.0), 0.0, 1.0)
        envelope = half_d * (u ** 0.25) * ((1.0 - u) ** 0.55) / (0.31 ** 0.25) / (0.69 ** 0.55)
        if key in ("fe", "ch4"):
            roof = np.maximum(0.0, mid_d - envelope) * ease((gx - dx(15.0)) / 36.0)
        else:
            roof = np.maximum(0.0, mid_d - envelope)
        floor = mid_d + envelope
        inside = np.minimum(np.minimum(depth - roof + 2.0, floor - depth),
                            np.minimum((gx - a) * 0.45, (b - gx) * 0.35))
        k = ease(inside / 6.0 + 0.35) * (depth > 0.0)
        col = np.array(mix(FILL[key], amount=tint))
        img[..., :3] = col if img[..., 3].max() == 0 else img[..., :3] * (1 - k[..., None]) + col * k[..., None]
        img[..., 3] = np.maximum(img[..., 3], k * 0.92)
    ax.imshow(img, extent=(X0 - 12, X1, Y_SCENE0, 289.0), origin="lower", aspect="auto", zorder=2.6, interpolation="bilinear")

    # Fine sand stipple (kept sparse and subtle)
    sx = rng.uniform(13.0, WIDTH - 7.0, 2400)
    sy = rng.uniform(Y_SCENE0 + 1.0, 302.0, 2400)
    ok = (sy < ground(sx) - 1.2) & (np.abs(sy - wt(sx)) > 1.2)
    ok &= ~((sx > 140) & (sx < 275) & (sy > 242) & (sy < 255))
    dry = sy > wt(sx)
    ax.scatter(sx[ok & dry], sy[ok & dry], s=rng.uniform(0.15, 0.75, np.sum(ok & dry)),
               c="#B29360", alpha=0.65, lw=0, zorder=3.0)
    ax.scatter(sx[ok & ~dry], sy[ok & ~dry], s=rng.uniform(0.15, 0.65, np.sum(ok & ~dry)),
               c="#867559", alpha=0.35, lw=0, zorder=3.0)

    # Land surface grass line & water table line
    ax.plot(xs, ground(xs), color="#687B49", lw=1.1, zorder=4.5)
    ax.plot(xs, wt(xs), color=TEXT["o2"], lw=1.0, zorder=4.8)

    # Crude oil body sitting at water table around x = 0 m (Dist_421 = 0)
    ox = np.linspace(dx(-6.0), dx(32.0), 100)
    u = (ox - dx(-32.0)) / (dx(32.0) - dx(-32.0))   # its middle is at 0 m; the break in the axis cuts it
    thick = np.sin(np.pi * u) ** 0.65
    top_o, bot_o = wt(ox) + 4.2 * thick, wt(ox) - 3.4 * thick
    oil_patch = PathPatch(fs.MPath(np.vstack([np.c_[ox, top_o], np.c_[ox, bot_o][::-1]])),
                          fc="#30241B", ec="none", zorder=5.2)
    ax.add_patch(oil_patch)
    grains = rng.uniform(ox[0] + 1, ox[-1] - 1, 45), rng.uniform(wt(ox[-1]) - 3, wt(ox[0]) + 4, 45)
    sc = ax.scatter(*grains, s=1.4, c="#C7AF82", lw=0, zorder=5.3)
    sc.set_clip_path(oil_patch)
    ax.plot([ox[0] + 1.5, ox[-1] - 1.5], [wt(ox[0] + 1.5), wt(ox[-1] - 1.5)], color="#A9D3EE", lw=0.8, zorder=5.4)

    # Axis break between -200 m background and 0 m oil center
    bx = 55.0
    ax.add_patch(Rectangle((bx - 3.0, Y_SCENE0), 6.0, Y_SCENE1 - Y_SCENE0, fc="white", ec="none", zorder=6.0))
    for s in (-2.2, 2.2):
        ax.plot([bx + s, bx + s], [Y_SCENE0, 304.0], color=SOFT, lw=0.65, linestyle=(0, (2.2, 1.8)), zorder=6.2)

    # Monitoring well casings drawn at actual sampled positions
    well_xs = [X_BG] + [dx(r["dist_m"]) for r in PLUME]
    well_depths = [BG["depth_ft"]] + [r["depth_ft"] for r in PLUME]
    for wx, wd in zip(well_xs, well_depths):
        tip_y = np.clip(285.0 - (wd - 24.0) * 1.10, Y_SCENE0 + 6.0, wt(wx) - 6.0)
        top_y = float(ground(wx)) + 1.5
        ax.plot([wx, wx], [tip_y, top_y], color="#4D545B", lw=0.75, zorder=5.8)
        ax.plot([wx, wx], [tip_y, tip_y + 4.2], color="#23292E", lw=1.6, zorder=5.9)

    # Groundwater flow arrows on the far left (well above background label)
    for ay in (272.0, 262.0):
        fs.arrow(ax, (14.5, ay), (31.5, ay - 0.4), TEXT["o2"], width=1.1, head=4.5, z=6.5)
    label(ax, 14.5, 280.0, t["flow"], SMALL, TEXT["o2"], style="italic")

    # Water table triangle & label
    tx_w = 335.0
    w_lbl = label(ax, tx_w, wt(tx_w) + 8.2, t["table"], SMALL, TEXT["o2"], ha="right", bbox=dict(fc="#F1E5CC", ec="none", pad=.1))
    ax.figure.canvas.draw()
    tri_x = tx_w - fs.width_of(w_lbl) - 7.0
    ax.add_patch(Polygon([(tri_x - 3.2, wt(tri_x) + 5.2), (tri_x + 3.2, wt(tri_x) + 5.2), (tri_x, wt(tri_x) + 0.6)],
                         closed=True, fc="white", ec=TEXT["o2"], lw=0.7, zorder=6.5))

    # Oil body callout in clear open sky, leader curving cleanly over empty space
    label(ax, 134.0, 314.0, t["spill"], SMALL, "#33261C", va="center", halo="#EEF5F7")
    ax.plot([130.0, 114.0, dx(10.0)], [312.0, 309.0, wt(dx(10.0)) + 3.5], color=INK, lw=0.6, zorder=6.5)
    ax.add_patch(Circle((dx(10.0), wt(dx(10.0)) + 3.5), 1.0, fc=INK, ec="white", lw=0.35, zorder=6.6))

    # Background well tag & anoxic core note
    label(ax, 32.0, 248.0, t["bg_well"], SMALL, TEXT["o2"], ha="center", weight="bold", halo="#E1EEF5")
    label(ax, dx(75.0), 248.0, t["anoxic"], SMALL, INK, ha="center", halo="#ECE6DB")

    # Scene bottom border
    ax.plot([12.0, 52.0], [Y_SCENE0, Y_SCENE0], color=HAIR, lw=0.6, zorder=7)
    ax.plot([58.0, WIDTH - 6.0], [Y_SCENE0, Y_SCENE0], color=HAIR, lw=0.6, zorder=7)


def draw_track(ax, col, y0, y1, ymax, yticks, fcol, tcol, marker, title, unit, t, is_bottom=False):
    # Pale background bands matching redox structure on linear track
    if col == "benzene_ug_L":
        ax.add_patch(Rectangle((X0, y0), dx(125.0) - X0, y1 - y0, fc=mix(FILL["organic"], amount=0.92), ec="none", zorder=0.5))
    elif col == "ch4_mg_L":
        ax.add_patch(Rectangle((X0, y0), dx(80.0) - X0, y1 - y0, fc=mix(FILL["ch4"], amount=0.92), ec="none", zorder=0.5))
    elif col == "fe_mg_L":
        ax.add_patch(Rectangle((dx(34.0), y0), dx(118.0) - dx(34.0), y1 - y0, fc=mix(FILL["fe"], amount=0.91), ec="none", zorder=0.5))
    elif col == "mn_mg_L":
        ax.add_patch(Rectangle((dx(115.0), y0), X1 - dx(115.0), y1 - y0, fc=mix(FILL["mn"], amount=0.90), ec="none", zorder=0.5))

    # Background well column box
    ax.add_patch(Rectangle((X_BG - 10.0, y0), 20.0, y1 - y0, fc=mix(FILL["o2"], amount=0.89), ec="none", zorder=0.5))

    def vy(v):
        return y0 + (y1 - y0) * np.clip(v, 0.0, ymax) / ymax

    # Horizontal gridlines & y ticks
    for tick in yticks:
        yy = vy(tick)
        ax.plot([X0, X1], [yy, yy], color=SOFT if tick == 0 else mix(HAIR, amount=0.35),
                lw=0.65 if tick == 0 else 0.45, zorder=1.0)
        ax.plot([X_BG - 10.0, X_BG + 10.0], [yy, yy], color=SOFT if tick == 0 else mix(HAIR, amount=0.35),
                lw=0.65 if tick == 0 else 0.45, zorder=1.0)
        lbl = f"{tick:g}"
        label(ax, X_BG - 13.0, yy, lbl, SMALL, SOFT, ha="right")

    # Vertical gridlines every 40 m
    for m in (0, 40, 80, 120, 160):
        ax.plot([dx(m), dx(m)], [y0, y1], color=mix(HAIR, amount=0.50), lw=0.45, zorder=0.8)
        if is_bottom:
            ax.plot([dx(m), dx(m)], [y0, y0 - 2.8], color=SOFT, lw=0.6, zorder=2.0)
            label(ax, dx(m), y0 - 8.5, str(m), fs.BODY, INK, ha="center")
    if is_bottom:
        ax.plot([X_BG, X_BG], [y0, y0 - 2.8], color=SOFT, lw=0.6, zorder=2.0)
        label(ax, X_BG, y0 - 8.5, t["bg_short"], fs.BODY, TEXT["o2"], ha="center")

    # Axis break ticks between background box and 0 m
    bx = 55.0
    ax.plot([bx - 1.5, bx + 1.5], [y0 - 2.0, y0 + 2.0], color=SOFT, lw=0.65, zorder=3)
    ax.plot([bx + 1.5, bx + 4.5], [y0 - 2.0, y0 + 2.0], color=SOFT, lw=0.65, zorder=3)

    # Track header cleanly ABOVE top gridline (zero overlap with data marks!)
    head = f"{title}, {unit}"
    label(ax, X0, y1 + 7.0, head, fs.BODY, tcol, weight="bold", va="center")

    # Plot background point + all plume well points
    all_pts = [(X_BG, BG[col], BG[col + "_qual"])] + [(dx(r["dist_m"]), r[col], r[col + "_qual"]) for r in PLUME]
    for px, val, qual in all_pts:
        py = vy(val)
        is_open = qual in ("LT", "n")   # below the reporting limit; "n" was detected all the same
        ax.plot([px, px], [y0, py], color=mix(fcol, amount=0.25 if not is_open else 0.55),
                lw=1.35 if not is_open else 0.7, solid_capstyle="butt", zorder=3.0)
        ax.scatter([px], [py], s=22 if marker != "D" else 19, marker=marker,
                   facecolor="white" if is_open else fcol, edgecolor=tcol, linewidth=0.9, zorder=4.5)

    # Crisp annotations in open whitespace
    if col == "benzene_ug_L":
        label(ax, dx(126.0), vy(1450), t["gone"], SMALL, tcol, ha="left")
        ax.plot([dx(125.4), dx(125.4)], [vy(120), vy(980)], color=tcol, lw=0.55, linestyle=(0, (1.8, 1.5)), zorder=4)
    elif col == "fe_mg_L":
        label(ax, dx(121.0), vy(21.0), t["fe_note"], SMALL, tcol, ha="left")
    elif col == "mn_mg_L":
        label(ax, dx(108.0), vy(2.25), t["mn_note"], SMALL, tcol, ha="right")


def draw(lang):
    t = LABELS[lang]
    rng = np.random.default_rng(19)
    fig, ax = fs.canvas(HEIGHT)

    draw_aquifer_scene(ax, t, rng)

    titles = [t["benz_title"], t["ch4_title"], t["fe_title"], t["mn_title"]]
    units = [t["benz_unit"], t["mg_unit"], t["mg_unit"], t["mg_unit"]]
    for i, ((col, y0, y1, ymax, yticks, fcol, tcol, mk), title, unit) in enumerate(zip(TRACKS, titles, units)):
        draw_track(ax, col, y0, y1, ymax, yticks, fcol, tcol, mk, title, unit, t, is_bottom=(i == len(TRACKS) - 1))

    # Bottom x-axis label and open-symbol legend
    label(ax, (X0 + X1) / 2.0, 7.5, t["xaxis"], fs.BODY, INK, ha="center")
    leg = label(ax, X1, 226.0, t["open_note"], SMALL, SOFT, ha="right")
    fig.canvas.draw()
    cx_leg = X1 - fs.width_of(leg) - 6.0
    ax.scatter([cx_leg], [226.0], s=18, marker="o", facecolor="white", edgecolor=SOFT, linewidth=0.9, zorder=10)

    fs.save(fig, "ch10_bemidji_plume", lang)


if __name__ == "__main__":
    for lang in ("en", "ru"):
        draw(lang)
