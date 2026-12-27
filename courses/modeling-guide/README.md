# Reading the graphs / Разбор графиков

After your first attempt, compare your predictions with [four examples](modeling-guide-en.md). The five graphs use saved calculations.

После первой попытки сравните прогнозы с [четырьмя примерами](modeling-guide-ru.md). Пять графиков построены по сохранённым расчётам.

## Build either language

Use Python 3 and Quarto, with XeLaTeX, PT Serif and PT Sans for PDF. Russian PDF needs the `hyphen-russian` and `ruhyphen` TeX packages. A missing font or language pattern is a build setup issue, not permission to substitute unreadable glyphs.

From the repository root:

```sh
python3 courses/modeling-guide/build.py --lang en --output /tmp/model-guide-en
python3 courses/modeling-guide/build.py --lang ru --output /tmp/model-guide-ru
```

Choose new output directories. Use `--to html` for standalone HTML with embedded figures and native MathML, or `--to pdf` for PDF. The helper explicitly supplies `guide-format.json`. It does not run a numerical model.

Figure inputs are documented in [figure-sources.json](figure-sources.json). The model behind [the final assignment](../final-assignment/assignment-en.md) and its full results are in [feed-pause](feed-pause/). Run `python3 courses/final-assignment/make_data.py --check` from the repository root to compare the student tables with those results.
