# Modeling / Моделирование

Open [Modeling](https://pycckuu.github.io/the-book/modeling-en.pdf) or the [EPUB](https://pycckuu.github.io/the-book/modeling-en.epub). Begin with the oxygen questions. Use one spreadsheet per module. The worked answers and graphs come after all four modules. Teaching notes follow.

Откройте [«Моделирование»](https://pycckuu.github.io/the-book/modeling-ru.pdf) или [EPUB](https://pycckuu.github.io/the-book/modeling-ru.epub). Начните с вопросов о кислороде. Для каждого модуля нужен один файл с таблицами. После четырёх модулей идут решения и разбор графиков, затем заметки для преподавателя.

The page [Modeling: files and answers](https://pycckuu.github.io/the-book/workbook.html) lists every file and the answers to the chapter problems. Its text is in [files-en.md](files-en.md). Страница [«Моделирование: файлы и ответы»](https://pycckuu.github.io/the-book/ru/workbook.html) собрана из [files-ru.md](files-ru.md).

Use these files for offline work. Для работы без сети скачайте нужные таблицы.

| English | По-русски | Data / Данные |
|---|---|---|
| [Oxygen](oxygen-diffusion/en/student-packet-en.md) | [Кислород](oxygen-diffusion/ru/student-packet-ru.md) | [oxygen.xlsx](tables/oxygen.xlsx) |
| [Flow](advection-dispersion/en/student-packet-en.qmd) | [Перенос](advection-dispersion/ru/student-packet-ru.qmd) | [pulse.xlsx](tables/pulse.xlsx) |
| [Saturation](saturation-kinetics/en/student-packet.md) | [Насыщение](saturation-kinetics/ru/student-packet.md) | [saturation.xlsx](tables/saturation.xlsx) |
| [Energy](energy-constraints/en/student-packet.md) | [Энергия](energy-constraints/ru/student-packet.md) | [energy.xlsx](tables/energy.xlsx) |

For a class, see [teaching notes](teacher-en.md). Для занятия откройте [заметки преподавателя](teacher-ru.md).

## Reviewing a spreadsheet / Проверка таблиц

[formulas.json](tables/formulas.json) lists each worked formula, its address and its stored result. The digest covers the values of all occupied cells on each sheet. Review formula changes alongside their numerical sources before updating this record. The test reads the XLSX files with the Python standard library. [problems.xlsx](tables/problems.xlsx) and [first-bottle.xlsx](tables/first-bottle.xlsx) are written from their CSV files by `scripts/build-problem-tables.py`.

В [formulas.json](tables/formulas.json) для каждой формулы приведены адрес ячейки и сохранённый результат. Контрольная сумма учитывает значения всех заполненных ячеек листа. Прежде чем обновлять этот файл, сверьте изменения с исходными данными. Для проверки XLSX достаточно стандартной библиотеки Python. Файлы [problems.xlsx](tables/problems.xlsx) и [first-bottle.xlsx](tables/first-bottle.xlsx) создаёт из CSV программа `scripts/build-problem-tables.py`.

If units or signs give you trouble, try the first three questions in Appendix D ([English](../appendices/d-math-without-pain.md), [Russian](../translations/ru/appendices/d-math-without-pain.md)), then repeat the self-check of the module. Если путаетесь в единицах или знаках, начните с первых трёх вопросов приложения D, затем повторите проверку в начале модуля.

## Repository records

Each language directory retains earlier planning and delivery records. Numerical sources and results remain with their models. Earlier teaching receipts, translation freezes, file inventories, pilot plans and their references to file names or hashes describe the revisions that produced them. They do not certify the current text. No pilot results are reported. The current workbook selection is tested by `scripts/test_release_translations.py`. See [release instructions](../RELEASES.md).

В папках модулей хранятся прежние учебные планы, материалы проверки перевода и расчётов, списки файлов и планы пробных занятий. Записи относятся к тем версиям, для которых их составили. Результатов пробных занятий нет. Состав текущей тетради проверяет `scripts/test_release_translations.py`. См. [порядок сборки](../RELEASES.md).

Finish with [The first bottle](final-assignment/assignment-en.md), an assignment of about five hours with [marking notes](final-assignment/rubric-en.md). For classes using a particular release, use its source archive, including the CSV files in [final-assignment](final-assignment/). Run `python3 scripts/check_workbook.py` from the repository root to check scores, worked examples and numerical sources. Solver and data checks are separate. Treat even `current_pins` in old integration records as historical.

Завершает курс [«Первая бутылка»](final-assignment/assignment-ru.md), задание примерно на пять часов. К нему есть [указания по оценке](final-assignment/rubric-ru.md). Для занятий берите исходные файлы того же выпуска, что и тетрадь, включая таблицы CSV из папки [final-assignment](final-assignment/). Из корня репозитория запустите `python3 scripts/check_workbook.py` для проверки баллов, примеров и исходных чисел. Программы расчёта проверяются отдельно. В прежних записях даже поле `current_pins` относится к моменту проверки.
