"""Write the spreadsheets for the chapter problems and the final assignment from their CSV files.

    python3 scripts/build-problem-tables.py

Needs openpyxl. Run it after changing one of the CSV files and commit the result.
scripts/test_chapter_problems.py compares every cell with the CSV.
"""
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
# Chapter: data file, English title, Russian title.
PROBLEMS = {
    '1': ('ch9_acetate', 'Two colonies', 'Две колонии'),
    '2': ('ch2_zircon_oxygen', 'Two ages, two cutoffs', 'Два возраста и два порога'),
    '3': ('ch3_lake_phosphate', 'Four bottles', 'Четыре пробы'),
    '4': ('ch4_mat_light', 'Where to stop the sensor', 'Где остановить датчик'),
    '5': ('ch5_spring', 'Before the shade lifts', 'Пока источник в тени'),
    '6': ('ch6_myxococcus', 'Inside the mound', 'Внутри холмика'),
    '7': ('ch7_hydrogen', 'Sharing hydrogen', 'Как поделить энергию'),
    '9': ('ch9_drops', 'Taking turns', 'Работа по очереди'),
    '10': ('ch10_stordalen', 'What leaves in the water', 'Что уносит вода'),
}
BOTTLE = {
    'Water': ('water', 'Outlet / feed. Minute 0 is day 133.   Доля от входной концентрации. Минута 0: 133-й день.'),
    'Cells': ('cells', 'Attached cells / capacity, near the inlet.   Доля занятых мест на зёрнах у входа.'),
    'Record': ('record', 'What the researchers reported.   Что сообщили исследователи.'),
}


def read(path):
    """Split a CSV file into its source notes (lines starting with #) and its rows."""
    lines = path.read_text(encoding='utf-8').splitlines()
    notes = [line.lstrip('# ') for line in lines if line.startswith('#')]
    return notes, list(csv.reader(line for line in lines if not line.startswith('#')))


def value(text, column):
    """Numbers become numbers. Names that happen to be digits stay text."""
    if column == 'crystal' or not re.fullmatch(r'[-+]?\d+(\.\d+)?([eE][-+]?\d+)?', text):
        return text or None
    return float(text) if re.search(r'[.eE]', text) else int(text)


def tables(root=ROOT):
    """Yield file, sheet, two lines of heading, source notes and rows."""
    for n, (stem, en, ru) in PROBLEMS.items():
        notes, rows = read(root / f'sources/figures/data/{stem}.csv')
        yield ('problems', n, f'Chapter {n}. {en}   Глава {n}. {ru}',
               'Sources: last sheet.   Источники: последний лист.', notes, rows)
    for sheet, (stem, about) in BOTTLE.items():
        notes, rows = read(root / f'courses/final-assignment/{stem}.csv')
        yield 'first-bottle', sheet, 'The first bottle.   Первая бутылка.', about, notes, rows


def main():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    books, sources = {}, []
    for file, sheet, title, about, notes, rows in tables():
        if file not in books:
            books[file] = Workbook()
            books[file].remove(books[file].active)
        tab = books[file].create_sheet(sheet)
        tab['A1'], tab['A2'] = title, about
        tab['A1'].font = Font(name='Carlito', size=12, bold=True)
        tab['A2'].font = Font(name='Carlito', size=10)
        for i, row in enumerate(rows, 4):
            for j, text in enumerate(row, 1):
                cell = tab.cell(i, j, value(text, rows[0][j - 1]))
                cell.font = Font(name='Carlito', size=10)
                if i == 4:
                    cell.font = Font(name='Carlito', size=10, bold=True, color='FFFFFFFF')
                    cell.fill = PatternFill('solid', fgColor='FF14435A')
                if i == 4 or len(text) > 30:
                    cell.alignment = Alignment(wrap_text=True, vertical='top')
        for j in range(1, len(rows[0]) + 1):
            longest = max(len(row[j - 1]) for row in rows)
            tab.column_dimensions[get_column_letter(j)].width = min(max(longest + 3, 11), 60)
        tab.freeze_panes = 'A5'
        sources += [(sheet, note) for note in notes]
    tab = books['problems'].create_sheet('Sources')
    tab['A1'] = 'Sources by chapter.   Источники по главам.'
    tab['A1'].font = Font(name='Carlito', size=12, bold=True)
    for i, (n, note) in enumerate(sources, 4):
        tab.cell(i, 1, int(n)).font = Font(name='Carlito', size=10, bold=True)
        tab.cell(i, 2, note).font = Font(name='Carlito', size=10)
        tab.cell(i, 2).alignment = Alignment(wrap_text=True, vertical='top')
        tab.cell(i, 1).alignment = Alignment(vertical='top')
    tab.column_dimensions['A'].width, tab.column_dimensions['B'].width = 8, 110
    for file, book in books.items():
        book.properties.creator = 'Igor Markelov'
        book.save(ROOT / f'courses/tables/{file}.xlsx')
        print(file, book.sheetnames)


if __name__ == '__main__':
    main()
