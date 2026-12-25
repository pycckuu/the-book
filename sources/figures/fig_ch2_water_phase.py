"""
Chapter 2: the states of pure water with the three planets on the map (calculated).

Boundaries: IAPWS R14-08(2011) for ice (equations 1 and 6) and the IAPWS
saturation equation for the liquid. Surface conditions: NASA planetary fact
sheets. Air pressure is treated as the outside pressure on pure water.
"""

import numpy as np

import figstyle as fs
from ch2_plate import BLUE, RUST, dot, line, shape
from figstyle import HEAD, INK, SMALL, SOFT, label

T3, P3, TC, PC = 273.16, 611.657, 647.096, 22.064e6             # triple and critical points, K and Pa
PLANETS = dict(venus=(464, 92e5), earth=(15, 1.014e5), mars=(-59, 636))   # mean T in degC, p in Pa
MARS_SEASONS = (400, 870)                                       # Pa at the mean radius
LABELS = {
    "en": dict(ice="ICE", liquid="LIQUID WATER", vapor="VAPOR", freeze="melting", boil="boiling", triple="triple point\n612 Pa",
               venus="Venus", earth="Earth", mars="Mars", x="temperature, °C", y="pressure",
               venus2="464 °C, 92 bar", earth2="15 °C, 1 bar", mars2="−59 °C\n636 Pa"),
    "ru": dict(ice="ЛЁД", liquid="ЖИДКАЯ ВОДА", vapor="ПАР", freeze="плавление", boil="кипение", triple="тройная точка\n612 Pa",
               venus="Венера", earth="Земля", mars="Марс", x="температура, °C", y="давление",
               venus2="464 °C, 92 bar", earth2="15 °C, 1 bar", mars2="−59 °C\n636 Pa"),
}
LEFT, RIGHT, BOTTOM, TOP = 44, 342, 30, 236
COLD, HOT, LOW, HIGH = -120, 520, 1.5, 8.0      # axis limits: degC and log10 of Pa


def boiling(T):
    u = 1 - T / TC
    terms = zip((-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502), (1, 1.5, 3, 3.5, 4, 7.5))
    return PC * np.exp(TC / T * sum(a * u ** b for a, b in terms))


def sublimation(T):
    v = T / T3
    terms = zip((-21.2144006, 27.3203819, -6.10598130), (0.00333333333, 1.20666667, 1.70333333))
    return P3 * np.exp(sum(a * v ** b for a, b in terms) / v)


def melting(T):
    v = T / T3
    terms = zip((1.19539337e6, 8.08183159e4, 3.33826860e3), (3.0, 25.75, 103.75))
    return P3 * (1 + sum(a * (1 - v ** b) for a, b in terms))


def x(celsius):
    return LEFT + (RIGHT - LEFT) * (np.asarray(celsius, float) - COLD) / (HOT - COLD)


def y(pascal):
    return BOTTOM + (TOP - BOTTOM) * (np.log10(pascal) - LOW) / (HIGH - LOW)


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(246)
    warm = np.linspace(T3, TC, 400)
    cold = np.linspace(200, T3, 400)
    cold = cold[np.log10(sublimation(cold)) >= LOW]
    ice = np.linspace(T3, 251.2, 300)
    ice = ice[np.log10(melting(ice)) <= HIGH]
    boil = np.c_[x(warm - 273.15), y(boiling(warm))]
    sub = np.c_[x(cold - 273.15), y(sublimation(cold))]
    melt = np.c_[x(ice - 273.15), y(melting(ice))]
    shape(ax, [(LEFT, BOTTOM), (RIGHT, BOTTOM), (RIGHT, TOP), (LEFT, TOP)], "#FBF1E0", z=0)
    shape(ax, [(LEFT, BOTTOM), *sub, *melt, (melt[-1][0], TOP), (LEFT, TOP)], "#E4EDF4", z=0.2)
    shape(ax, [*melt[::-1], *boil, (boil[-1][0], TOP), (melt[-1][0], TOP)], "#B9D8EA", z=0.2)
    # above the critical point there is no line between liquid and vapour
    for k, blend in enumerate(np.linspace(0, 1, 24)):
        a = boil[-1][0] + k * 1.5
        shape(ax, [(a, y(PC)), (a + 1.6, y(PC)), (a + 1.6, TOP), (a, TOP)], fs.mix("#B9D8EA", "#FBF1E0", blend), z=0.3)

    for v in range(-100, 501, 100):
        line(ax, [(x(v), BOTTOM), (x(v), TOP)], "white", 0.5, z=0.5)
        label(ax, x(v), BOTTOM - 8, f"{v}".replace("-", "−"), SMALL, SOFT, ha="center")
    for p, name in ((1e2, "0.001"), (1e3, "0.01"), (1e4, "0.1"), (1e5, "1 bar"), (1e6, "10"), (1e7, "100"), (1e8, "1000")):
        line(ax, [(LEFT, y(p)), (RIGHT, y(p))], "white", 0.5, z=0.5)
        label(ax, LEFT - 4, y(p) - (3 if p == 1e8 else 0), name, SMALL, SOFT, ha="right")
    for curve in (boil, sub, melt):
        line(ax, curve, INK, 1.5, z=5)
    line(ax, [(LEFT, y(P3)), (x(0.01), y(P3))], INK, 0.7, (0, (2, 2)), z=4)
    dot(ax, x(0.01), y(P3), 3, INK, "white", 0.8, 9)
    dot(ax, x(TC - 273.15), y(PC), 2.4, "white", INK, 1.1, 9)

    label(ax, x(-60), y(8e6), t["ice"], HEAD, "#3B627D", ha="center", weight="bold")
    label(ax, x(120), y(8e6), t["liquid"], HEAD, "#1B4B6B", ha="center", weight="bold")
    label(ax, x(330), y(1.2e4), t["vapor"], HEAD, "#7A5A3E", ha="center", weight="bold")
    k = 190
    slope = np.degrees(np.arctan2(*(boil[k + 5] - boil[k - 5])[::-1]))
    label(ax, boil[k][0] + 7, boil[k][1] - 7, t["boil"], SMALL, INK, ha="center", rotation=slope, rotation_mode="anchor")
    label(ax, x(0) - 6, y(1.3e6), t["freeze"], SMALL, INK, ha="center", rotation=90)
    label(ax, x(0.01) + 9, y(P3) - 13, t["triple"], SMALL, INK)

    for name, color, dx, dy, side in (("venus", RUST, 0, -13, "center"), ("earth", BLUE, 8, 21, "left"), ("mars", RUST, -4, -14, "center")):
        T, p = PLANETS[name]
        a, b = x(T), y(p)
        if name == "mars":
            line(ax, [(a, y(MARS_SEASONS[0])), (a, y(MARS_SEASONS[1]))], color, 2.4, z=8)
        dot(ax, a, b, 5.6 if name != "mars" else 3.4, {"venus": "#EABA69", "earth": "#6797BA", "mars": "#D3885D"}[name], color, 0.9, 10)
        label(ax, a + dx, b + dy, t[name], HEAD, color, ha=side, weight="bold")
        label(ax, a + dx, b + dy - (15 if name == "mars" else 11), t[name + "2"], SMALL, color, ha=side)
    label(ax, (LEFT + RIGHT) / 2, 8, t["x"], ha="center")
    label(ax, 7, (BOTTOM + TOP) / 2 + 12, t["y"], rotation=90, ha="center")
    fs.save(fig, "ch2_water_phase", lang)


if __name__ == "__main__":
    K = np.linspace(T3, 400, 40000)
    print("boiling at 636 Pa and at 101325 Pa:", *np.interp((636, 101325), boiling(K), K - 273.15).round(2), "degC")
    for language in LABELS:
        draw(language)
