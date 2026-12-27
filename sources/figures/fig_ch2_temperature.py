"""
Chapter 2: the Sun and the surface temperature of the Earth through time.

Published estimates of different things (a sea, a planet, bacterial habitats)
stay separate marks; nothing is fitted through them. Tables in data/ name
their sources, the single numbers below carry theirs.
"""

import numpy as np

import figstyle as fs
from ch2_plate import BLUE, DASH, GOLD, LIGHT, RUST, VIOLET, WATER, dot, line, shape, table
from figstyle import HAIR, HEAD, INK, SMALL, SOFT, label, mix

ALBEDO, FLUX, SIGMA = 0.294, 1361.0, 5.670374e-8                # NASA Earth fact sheet
CHERT = (3.5, 55, 85)           # oxygen isotopes only, Knauth and Lowe 2003, doi:10.1130/0016-7606(2003)115<0566:HACTIF>2.0.CO;2
BUCK_REEF = (3.42, 40)          # oxygen and hydrogen isotopes, upper limit, Hren et al. 2009, doi:10.1038/nature08518
ICE_AGES = ((2.45, 2.2), (0.717, 0.635))    # Sobolev and Brown 2019, doi:10.1038/s41586-019-1258-4; Pu et al. 2022, doi:10.1126/sciadv.adc9430
PROTEINS = (3.5, 0.5)           # Gaucher et al. 2008, doi:10.1038/nature06510: about 30 degrees cooler over this time
LABELS = {
    "en": dict(
        sun="Light of the Sun, % of today", freeze="water freezes", bare="without greenhouse gases",
        chert="Chert, oxygen only\n55 to 85 °C", buck="Buck Reef sea,\n40 °C or cooler", model="whole Earth, climate model",
        ice="ice ages", proteins="proteins: homes of bacteria cool by about 30 °C", billions="billion years ago",
        zoom="The last 485 million years: mean surface temperature, °C", millions="million years ago",
        cold="ice age", warm="warm age\nof dinosaurs", now="Holocene 14 °C"),
    "ru": dict(
        sun="Свет Солнца, % от нынешнего", freeze="вода замерзает", bare="без парниковых газов",
        chert="Кремень, только кислород\nот 55 до 85 °C", buck="Море в Бак-Рифе,\nне теплее 40 °C", model="вся Земля, модель климата",
        ice="оледенения", proteins="белки: среда бактерий остыла примерно на 30 °C", billions="миллиардов лет назад",
        zoom="Последние 485 млн лет: средняя температура у поверхности, °C", millions="миллионов лет назад",
        cold="оледенение", warm="тёплая эпоха\nдинозавров", now="голоцен 14 °C"),
}
LEFT, RIGHT = 28, 342


def x(ga):
    return RIGHT - (RIGHT - LEFT) * np.asarray(ga, float) / 4.5


def zoom(ma):
    return RIGHT - (RIGHT - LEFT) * np.asarray(ma, float) / 500


def y_sun(percent):
    return 292 + 1.3 * (np.asarray(percent, float) - 70)


def y(celsius):
    return 207.9 + 0.82 * np.asarray(celsius, float)


def y_zoom(celsius):
    return 17 + 1.8 * np.asarray(celsius, float)


def sun(ga):
    """Luminosity in per cent of today, Gough 1981, doi:10.1007/BF00151270, equation 1."""
    return 100 / (1 + 0.4 * np.asarray(ga, float) / 4.7)


def bare(ga):
    """Temperature of a planet that radiates straight to space, at today's reflectivity."""
    return (FLUX * sun(ga) / 100 * (1 - ALBEDO) / (4 * SIGMA)) ** 0.25 - 273.15


def draw(lang):
    t = LABELS[lang]
    fig, ax = fs.canvas(338)
    late = table("ch2_phanda_temperature")
    young, old, cool, middle, warm = (np.array([float(r[k]) for r in late]) for k in ("young_Ma", "old_Ma", "T05_C", "T50_C", "T95_C"))
    model = table("ch2_climate_model")
    age, low, mid, high = (np.array([float(r[k]) for r in model]) for k in ("age_Ga", "T025_C", "T50_C", "T975_C"))
    ga = np.linspace(4.5, 0, 451)

    # the Sun
    for v in range(0, 10):
        line(ax, [(x(v / 2), y(-45)), (x(v / 2), y_sun(100))], "#E7EAEC", 0.45, z=0)
    for v in (70, 80, 90, 100):
        line(ax, [(LEFT, y_sun(v)), (RIGHT, y_sun(v))], HAIR, 0.4, z=0)
        label(ax, LEFT - 5, y_sun(v), str(v), SMALL, SOFT, ha="right")
    ax.fill_between(x(ga), y_sun(70), y_sun(sun(ga)), color="#FBF0CB", linewidth=0, zorder=1)
    line(ax, np.c_[x(ga), y_sun(sun(ga))], LIGHT, 1.8)
    label(ax, LEFT + 6, y_sun(96), t["sun"], HEAD, GOLD, weight="bold", halo="white")
    a, limit = BUCK_REEF
    line(ax, [(x(a), y_sun(sun(a))), (x(a), y(limit))], GOLD, 0.8, (0, (1.3, 2)), z=2)
    dot(ax, x(a), y_sun(sun(a)), 2.4, GOLD)
    label(ax, x(a) + 5, y_sun(sun(a)) - 6, f"{sun(a):.0f}%", color=GOLD, weight="bold")

    # temperatures
    for v in range(-40, 81, 20):
        line(ax, [(LEFT, y(v)), (RIGHT, y(v))], HAIR, 0.4, z=0)
        label(ax, LEFT - 5, y(v), str(v).replace("-", "−"), SMALL, SOFT, ha="right")
    label(ax, LEFT - 5, y(92), "°C", ha="right", weight="bold")
    shape(ax, [(LEFT, y(-45)), (RIGHT, y(-45)), (RIGHT, y(0)), (LEFT, y(0))], "#EAF0F5", z=0)
    line(ax, [(LEFT, y(0)), (RIGHT, y(0))], WATER, 1, z=3)
    label(ax, LEFT + 4, y(0) - 7, t["freeze"], SMALL, WATER)
    line(ax, np.c_[x(ga), y(bare(ga))], GOLD, 1.3, DASH, z=4)
    label(ax, x(1.95), y(-17), t["bare"], SMALL, GOLD, ha="center", weight="bold")
    keep = age >= 0.485
    ax.fill_between(x(age[keep]), y(low[keep]), y(high[keep]), color=mix(WATER, amount=0.72), linewidth=0, zorder=2)
    line(ax, np.c_[x(age[keep]), y(mid[keep])], WATER, 1, DASH, z=4)
    label(ax, x(1.95), y(20.5), t["model"], SMALL, BLUE, ha="center", weight="bold")
    edges = np.c_[young, old].ravel() / 1000
    ax.fill_between(x(edges), y(np.repeat(cool, 2)), y(np.repeat(warm, 2)), color=WATER, linewidth=0, zorder=5)

    a, bottom, top = CHERT
    line(ax, [(x(a), y(bottom)), (x(a), y(top))], RUST, 2.6, z=6)
    for v in (bottom, top):
        line(ax, [(x(a) - 3, y(v)), (x(a) + 3, y(v))], RUST, 1.1, z=6)
    label(ax, x(a) + 13, y(74), t["chert"], color=RUST, weight="bold", halo="white")
    line(ax, [(x(BUCK_REEF[0]) - 4.5, y(limit)), (x(BUCK_REEF[0]) + 4.5, y(limit))], BLUE, 1.7, z=8)
    fs.arrow(ax, (x(BUCK_REEF[0]), y(limit)), (x(BUCK_REEF[0]), y(limit) - 15), BLUE, head=5, width=1.3)
    label(ax, x(BUCK_REEF[0]) + 10, y(limit) + 6, t["buck"], color=BLUE, weight="bold", halo="white")

    # below the axis: things without a place on the temperature scale
    base = y(-45)
    line(ax, [(LEFT, base), (RIGHT, base)], SOFT)
    for v in range(0, 10):
        label(ax, x(v / 2), base - 8, f"{v / 2:g}", SMALL, SOFT, ha="center", halo="white")
    label(ax, LEFT, base - 19, t["billions"], SMALL, SOFT)
    for a, b in ICE_AGES:
        shape(ax, [(x(a), base - 14), (x(b), base - 14), (x(b), base - 20), (x(a), base - 20)], "#9CC4DF", BLUE, 0.6)
    label(ax, (x(2.2) + x(0.717)) / 2, base - 17, t["ice"], SMALL, BLUE, ha="center", weight="bold")
    a, b = PROTEINS
    ramp = np.linspace(0, 1, 200)[None, :, None]
    colors = np.array(mix("#D98B5F", amount=0)) * (1 - ramp) + np.array(mix("#A9CBE0", amount=0)) * ramp
    ax.imshow(colors, extent=(x(a), x(b), base - 41, base - 27), aspect="auto", zorder=3)
    label(ax, (x(a) + x(b)) / 2, base - 34.4, t["proteins"], SMALL, INK, ha="center", weight="bold")

    # the last half billion years, enlarged
    top = y_zoom(43)
    line(ax, [(x(0.487), y(9)), (x(0.487), base - 46), (LEFT, top + 17), (LEFT, y_zoom(5))], HAIR, 0.8, z=1)
    line(ax, [(RIGHT, base), (RIGHT, y_zoom(5))], HAIR, 0.8, z=1)
    label(ax, LEFT + 4, top + 5, t["zoom"], color=BLUE, weight="bold")
    for v in (10, 20, 30, 40):
        line(ax, [(LEFT, y_zoom(v)), (RIGHT, y_zoom(v))], HAIR, 0.4, z=0)
        label(ax, LEFT - 5, y_zoom(v), str(v), SMALL, SOFT, ha="right")
    for v in range(0, 501, 100):
        label(ax, zoom(v), y_zoom(5) - 7, str(v), SMALL, SOFT, ha="center")
    edges = np.c_[young, old].ravel()
    ax.fill_between(zoom(edges), y_zoom(np.repeat(cool, 2)), y_zoom(np.repeat(warm, 2)), color=mix(WATER, amount=0.66), linewidth=0, zorder=2)
    line(ax, np.c_[zoom(edges), y_zoom(np.repeat(middle, 2))], BLUE, 1.2, z=4)
    line(ax, [(LEFT, y_zoom(5)), (RIGHT, y_zoom(5))], SOFT)
    label(ax, zoom(326), y_zoom(35), t["cold"], SMALL, BLUE, ha="center", weight="bold", halo="white")
    label(ax, zoom(185), y_zoom(37), t["warm"], SMALL, BLUE, ha="center", weight="bold", halo="white")
    label(ax, zoom(22), y_zoom(10), t["now"], SMALL, BLUE, ha="right", weight="bold")
    label(ax, RIGHT, y_zoom(5) - 17, t["millions"], SMALL, SOFT, ha="right")
    fs.save(fig, "ch2_temperature", lang)


if __name__ == "__main__":
    print("without greenhouse gases at 4.5, 3.42 and 0 Ga:", bare([4.5, 3.42, 0]).round(1), "degC; light:", sun([4.5, 3.42]).round(1), "%")
    for language in LABELS:
        draw(language)
