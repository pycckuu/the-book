"""Write the three handouts, or verify them with --check. No solver required.

Run python3 courses/final-assignment/make_data.py from a checkout.
--root PATH selects another checkout for the source tables.
"""
import argparse
import csv
import io
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = {"A": "fixed", "B": "decay 0.04", "C": "decay 0.5", "D": "dormant"}
# feed_pause_model.times(), starting at the end of day 3. Recover the exact
# grid before subtracting day 133. The source rounds day stamps to six digits.
DAYS = [3, 3.25, 3.5, *range(4, 134)]
MINUTES = [0, *range(5, 361, 5), *range(390, 721, 30), *range(780, 7201, 60)]


def encode(rows):
    data = io.StringIO(newline="")
    csv.writer(data, lineterminator="\n").writerows(rows)
    return data.getvalue().encode("utf-8")


def tables(root):
    path = root / "courses/modeling-guide/feed-pause/outlet-and-cells.csv"
    with path.open(encoding="utf-8", newline="") as src:
        reader = csv.reader(src)
        if next(reader) != ["case", "day", "outlet_toluene_over_feed",
                            "active_inlet_cells_over_maximum", "all_inlet_cells_over_maximum"]:
            raise ValueError(f"{path}: unexpected columns")
        rows = [r for r in reader if float(r[1]) >= DAYS[0]]
    grid = DAYS + [DAYS[-1] + minute / 1440 for minute in MINUTES[1:]]
    blocks = []
    for name in CASES.values():
        block = [r for r in rows if r[0] == name]
        if [r[1] for r in block] != [format(t, ".6g") for t in grid]:
            raise ValueError(f"{name}: check saved dates and row count")
        blocks.append(block)
    before = (DAYS[0] - DAYS[-1]) * 1440
    water = [["minute", *CASES], [before, *(block[0][2] for block in blocks)]]
    for i, minute in enumerate(MINUTES, len(DAYS) - 1):
        water.append([minute, *(block[i][2] for block in blocks)])
    cells = [["day", *(key + "_total" for key in CASES), *(key + "_active" for key in CASES)]]
    for i, day in enumerate(DAYS):
        cells.append([day, *(block[i][j] for j in (4, 3) for block in blocks)])
    return {"water.csv": encode(water), "cells.csv": encode(cells), "record.csv": record(root)}


def record(root):
    path = root / "sources/figures/data/ch10_restart.csv"
    with path.open(encoding="utf-8", newline="") as src:
        facts = {r["id"]: r for r in csv.DictReader(s for s in src if not s.startswith("#"))}
    for key, value, unit, qualifier, page in [
        ("recovery", "0.25", "d", "within", "119"),
        ("bottom", "steady", "trend", "attached cell counts", "119"),
        ("drop_low", "30", "%", "approximate middle and top", "119"),
        ("drop_high", "70", "%", "approximate middle and top", "119"),
        ("fit_upper", "slight increase", "trend", "middle and top", "120")
    ]:
        if [facts[key][k] for k in ("value", "unit", "qualifier", "page")] != [value, unit, qualifier, page]:
            raise ValueError(f"{path}: recheck {key} and both translations")
    # Additional qualitative observations and parameter provenance from the
    # Mellage et al. supplement, PDF pp. 4-7, and Eckert p. 119. No digitisation.
    # https://pstorage-acs-6854636.s3.amazonaws.com/3792025/es5058538_si_001.pdf
    return encode([
        ["part", "kind", "source", "EN", "RU"],
        ["water", "observation", "Eckert p. 119 / Mellage SI p. 6",
         "The column regained its earlier capacity to remove toluene within 0.25 d.",
         "Не позднее чем через четверть суток (0.25 d) колонка снова удаляла толуол с прежней скоростью."],
        ["water", "observation", "Mellage SI p. 7 Fig. SI 1 (top right)",
         "On the scale from zero to the feed concentration the outlet rose visibly above its earlier level and fell again.",
         "На шкале от нуля до входной концентрации хорошо видно, как концентрация на выходе поднялась выше прежнего уровня и снова упала."],
        ["cells", "observation", "Eckert p. 119",
         "During the pause the attached count at the bottom held steady.",
         "За время перерыва число клеток на зёрнах в нижнем слое практически не изменилось."],
        ["cells", "observation", "Eckert p. 119",
         "Attached counts in the middle and at the top fell by roughly 30 to 70% (one range for both layers).",
         "В среднем и верхнем слоях число прикреплённых клеток уменьшилось примерно на 30-70%. Для двух слоёв указан один диапазон."],
        ["control", "observation", "Mellage SI pp. 5-6",
         "Cells arrived with the water. In a parallel column fed the same water without prior inoculation with F1 there was no significant toluene loss.",
         "Вода приносила клетки. В контрольную колонку подавали ту же воду, но бактерии F1 туда не вносили. Заметной убыли толуола в ней не было."],
        ["fit", "published model", "Eckert p. 119 / Mellage SI p. 4",
         "The researchers fitted both rates of switching between activity and rest to these data.",
         "По данным этого опыта исследователи подобрали скорости перехода в покой и обратно."],
        ["fit", "published model", "Eckert p. 120",
         "The fitted model predicted a small increase in attached counts in the middle and at the top.",
         "По расчёту в среднем и верхнем слоях число прикреплённых клеток должно было немного вырасти."]
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parents[1])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, data in tables(args.root).items():
        target = HERE / name
        if args.check:
            if target.read_bytes() != data:
                raise SystemExit(f"stale handout: {name}")
        else:
            target.write_bytes(data)
        print(name, len(data.splitlines()) - 1, "rows")


if __name__ == "__main__":
    main()
