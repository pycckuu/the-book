# Advection, dispersion and parent loss

This module follows the oxygen module with a moving pulse in a finite saturated column. It distinguishes porewater velocity from Darcy flux, physical dispersion from numerical spreading, and aggregate parent disappearance from retained storage or exported mass.

- [English exercises, open answers and teaching materials](en/README.md)
- [Russian reading, exercises and open answers](ru/README.md)
- [Shared model and supplied outputs](model/README.md)
- [Finite-column contract](model/contract-and-evidence/model-contract.md)

Start with the pulse in [Modeling](../README.md). Save your predictions before opening the data. Use Appendix B in the main book for the longer derivation.

Начните с задачи об импульсе в [«Моделировании»](../README.md). Запишите прогнозы, пока не открыли таблицу. Подробный вывод дан в приложении B основной книги.

Six exercises total 100 points and 270 planned minutes, with an optional 20-minute prerequisite bridge. The learner protocol is planned and unexecuted. All numerical observations are synthetic; no field validity or learning gain is claimed.

## Render the language modules locally

From the repository root, use Quarto with XeLaTeX and PT Serif/PT Sans installed:

```sh
python3 courses/advection-dispersion/build.py --lang en --output /tmp/advection-en
python3 courses/advection-dispersion/build.py --lang ru --output /tmp/advection-ru
```

Choose a new directory outside the repository. Select a format with `--to html`, `--to pdf` or `--to epub`. Use `--quarto /path/to/quarto` for a local installation. The preview stages the workbook files and links to the model. For offline work save [pulse.xlsx](../tables/pulse.xlsx).

See [validation scope](VALIDATION.md). Source and build acceptance do not establish field validity, learner outcomes or publication authority.
