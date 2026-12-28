"""Check the paper tables and their companion links in both languages."""
import csv
import json
from pathlib import Path
import re
import runpy
import tempfile
import unittest
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://pycckuu.github.io/the-book/'
FILES = dict(zip(('01', '02', '03', '04', '05', '06', '07', '09', '10'), (
    'ch9_acetate', 'ch2_zircon_oxygen', 'ch3_lake_phosphate', 'ch4_mat_light',
    'ch5_spring', 'ch6_myxococcus', 'ch7_hydrogen', 'ch9_drops', 'ch10_stordalen')))
PREPARE = runpy.run_path(str(ROOT / 'scripts/build-modeling.py'))['prepare']
TABLES = runpy.run_path(str(ROOT / 'scripts/build-problem-tables.py'))
PAGES = runpy.run_path(str(ROOT / 'scripts/build-web-pages.py'))


def cells(path):
    """Read the values of every sheet by row and column, counting columns from zero."""
    result = {}
    with ZipFile(path) as book:
        for i, tab in enumerate(ET.fromstring(book.read('xl/workbook.xml')).iterfind('.//{*}sheet'), 1):
            values = result[tab.get('name')] = {}
            for cell in ET.fromstring(book.read(f'xl/worksheets/sheet{i}.xml')).iterfind('.//{*}c'):
                number = cell.findtext('{*}v')
                text = ''.join(t.text for t in cell.iterfind('.//{*}t'))  # Text is stored in its cell.
                if number or text:
                    letter, row = re.fullmatch(r'([A-Z])(\d+)', cell.get('r')).groups()
                    values[int(row), ord(letter) - 65] = float(number) if number else text
    return result


def expected(n, file):
    with (ROOT / file).open(encoding='utf-8') as stream:
        _, *rows = csv.reader(line for line in stream if not line.startswith('#'))
    data = {r[0]: r[1:] for r in rows}
    if n == '01':
        return [data[k] for k in ('goethite', 'sulfate')]
    if n == '02':
        result = []
        for lo, hi in [(4300, 4410), (4200, 4300), (4100, 4200), (4000, 4100), (3900, 4000)]:
            v = [float(r[3]) for r in rows if lo <= float(r[2]) < hi]
            result.append([lo/1000, hi/1000, len(v), sum(x > 5.9 for x in v), sum(x > 6.5 for x in v)])
        return result
    if n == '03':
        return [[k, *data[k][-2:]] for k in ('C030', 'C032', 'C034', 'C035')]
    if n == '04':
        return [[k, *data[k]] for k in ('500', '700', '800', '900', '1000')]
    if n == '05':
        return [[x for x in data[k][:3] if x] for k in ('evening', 'shade', 'morning')]
    if n == '06':
        sizes = {(r[1], r[2]): r[3] for r in rows}
        age = sizes['section', 'age']
        return [[age, sizes['section', k]] for k in ('height', 'width_limit')] + [
            [sizes['rod', 'length']], [sizes['rod', 'width']], [sizes['spore', 'diameter']]]
    if n == '07':  # Hydrogen coefficients from reactions 1 and 2 of Scholten and Conrad.
        return [[3, data['dg_prop'][0]], [4, data['dg_methane'][0]]]
    if n == '09':
        return [data[k] for k in ('approx_observed', 'lab_cost_low', 'lab_cost_high')]
    return [data[k] for k in ('bog', 'fen')]


def values(tokens):
    return [t if isinstance(t, str) and (':' in t or t.startswith('C')) else float(t) for t in tokens]


class ChapterProblems(unittest.TestCase):
    def test_tables_and_destinations(self):
        for lang, folder in [('en', 'chapters'), ('ru', 'translations/ru/chapters')]:
            with tempfile.TemporaryDirectory() as tmp:
                stage = Path(tmp) / 'project'
                key = f'courses/chapter-problems/answers-{lang}.md'
                self.assertEqual(PREPARE(ROOT, stage, lang).count(key), 1)
                config = json.loads((stage / '_quarto.yml').read_text(encoding='utf-8'))
                self.assertEqual(json.dumps(config['book']['chapters']).count(f'"{key}"'), 1)
                answers = (stage / key).read_text(encoding='utf-8')
            sections = re.split(r'^## .*?\{#answer-(\d+) \.unnumbered\}$', answers, flags=re.M)
            self.assertEqual(sections[1::2], list(FILES))
            for (n, name), answer in zip(FILES.items(), sections[2::2]):
                with self.subTest(lang=lang, chapter=n):
                    chapter, = (ROOT / folder).glob(f'{n}-*.md')
                    _, body = chapter.read_text(encoding='utf-8').split(f'{{#book-problem-{n} .unnumbered}}')
                    body = body.split('\n[^', 1)[0]
                    file = f'sources/figures/data/{name}.csv'
                    self.assertIn(f'[CSV]({SITE}{file})', body)
                    self.assertIn(f']({SITE}courses/tables/problems.xlsx)', body)
                    page = 'ru/workbook.html' if lang == 'ru' else 'workbook.html'
                    self.assertIn(f']({SITE}{page}#answer-{n})', body)
                    self.assertIn(f']({SITE}modeling-{lang}.pdf#nameddest=book-answer-{n})', body)
                    self.assertEqual(re.findall(r'\\hypertarget\{book-answer-(\d+)\}', answer), [n])
                    rows = re.findall(r'^\|.*\|$', body, re.M)[2:]
                    printed = [values(re.findall(r'C\d+|\d+:\d+|-?\d+(?:\.\d+)?', re.sub(r'(?<=\d)[,\u00a0](?=\d{3}\b)', '', r)))
                               for r in rows]
                    self.assertEqual(printed, list(map(values, expected(n, file))))

    def test_spreadsheets_match_the_csv_files(self):
        found = {}
        for file, sheet, *_, rows in TABLES['tables'](ROOT):
            if file not in found:
                found[file] = cells(ROOT / f'courses/tables/{file}.xlsx')
            with self.subTest(file=file, sheet=sheet):
                wanted = {(i, j): TABLES['value'](text, rows[0][j]) for i, row in enumerate(rows, 4)
                          for j, text in enumerate(row) if text}
                self.assertEqual({k: v for k, v in found[file][sheet].items() if k[0] >= 4}, wanted)

    def test_answers_on_the_website(self):
        for lang, up in [('en', ''), ('ru', '../')]:
            page = PAGES['workbook'](ROOT, lang)
            self.assertEqual(re.findall(r'<details id="answer-(\d+)"', page), list(FILES))
            self.assertEqual(re.findall(r'\.html#book-problem-(\d+)\) \| \[CSV\]\(([^)]+)\)', page),
                             [(n, f'{up}sources/figures/data/{name}.csv') for n, name in FILES.items()])
            self.assertNotIn('hypertarget', page)


if __name__ == '__main__':
    unittest.main()
