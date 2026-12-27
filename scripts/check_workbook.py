"""Cross-check the installed workbook against both languages and the saved runs. Standard library only."""
from collections import Counter
import csv
import hashlib
from io import TextIOWrapper
import json
from math import cosh, isclose, log, sqrt, tanh, acosh
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1] / 'courses'
O2, AD, SK, ENERGY = [ROOT / path for path in
    ('oxygen-diffusion', 'advection-dispersion', 'saturation-kinetics', 'energy-constraints')]


def check(condition, where):
    if not condition:
        raise ValueError(where)


def readings():
    texts = {}
    for lang in ('en', 'ru'):
        teacher = (ROOT / f'teacher-{lang}.md').read_text()
        expected = []
        for module in (O2, AD, SK, ENERGY):
            folder = module / lang
            if module == O2:
                with (O2 / 'en/exercise-map.csv').open() as source:
                    marks = [(r['exercise_id'], r['points']) for r in csv.DictReader(source)]
                splits = [[2,3,3,2], [4,4,3,4], [3,4,5,5,3], [3,6,3,3],
                          [3,6,5,3,3], [4,4,5,2], [2,1,1,1]]
            else:
                rows = json.loads((folder / 'exercise-outcome-map.json').read_text())['exercises']
                marks = [(r.get('id') or r['exercise_id'], str(r['points'])) for r in rows]
                splits = [list((r.get('rubric') or r['rubric_components']).values()) for r in rows]
            check(sum(int(n) for _, n in marks) == 100, folder)
            expected.extend((i, split, n) for (i, n), split in zip(marks, splits, strict=True))
            packet, = folder.glob('student-packet*md')
            key, = folder.glob('instructor-packet*md' if module == O2 else '*worked-answers*md')
            for path in (packet, key):
                text = path.read_text()
                found = re.findall(r'^## (\w+-E\d+).*?\((\d+) (?:points|баллов)\)', text, re.M)
                check(found == marks, (path, found, marks))
                # Word order can change in translation. Compare numbers and downloads per exercise.
                for part in re.split(r'^## (?=\w+-E\d+)', text, flags=re.M):
                    label = (module.name, path == key, part.split()[0] if '-E' in part[:12] else 'entry')
                    numbers = Counter(re.findall(r'(?<![a-zA-Zа-яА-Я])[-+]?\d+(?:\.\d+)?', part))
                    files = Counter(re.findall(r'\]\(([^)]+\.xlsx)\)', part))
                    if path == packet and files:
                        stem = {O2:'oxygen', AD:'pulse', SK:'saturation', ENERGY:'energy'}[module]
                        check(files == {'../../tables/' + stem + '.xlsx': 1}, (label, files))
                    if lang == 'en':
                        texts[label] = numbers, files
                    else:
                        check(texts[label] == (numbers, files), (label, texts[label][0]-numbers, numbers-texts[label][0]))
            yield lang, module, packet.read_text(), key.read_text()
        rubric = [(i, list(map(int, re.findall(r'\b\d+\b', parts))), n) for i, parts, n in
                  re.findall(r'^\| (\w+-E\d+) \| (.*?) \| (\d+) \|', teacher, re.M)]
        check(rubric == expected, (lang, 'rubric', [p for p in rubric if p not in expected]))
        check(all(sum(split) == int(n) for _, split, n in rubric), (lang, 'mark totals'))


def sheets(record):
    """Read cached values by address. Keep formulas and a digest of every sheet reviewable."""
    result = {}
    for name in ('oxygen', 'pulse', 'saturation', 'energy'):
        result[name] = {}
        with ZipFile(ROOT / 'tables' / (name + '.xlsx')) as book:
            tabs = ET.fromstring(book.read('xl/workbook.xml')).findall('.//{*}sheet')
            for index, tab in enumerate(tabs, 1):
                title = tab.get('name')
                values, formulas = {}, {}
                for _, cell in ET.iterparse(book.open(f'xl/worksheets/sheet{index}.xml')):
                    if not cell.tag.endswith('}c'):
                        continue
                    ref, value = cell.get('r'), cell.findtext('{*}v')
                    if cell.find('{*}f') is not None:
                        check(value is not None, (title, ref, 'missing cache'))
                        formulas[ref] = [cell.findtext('{*}f'), value]
                    if value is not None:
                        values[ref] = float(value) if cell.get('t') == 'n' else value
                    cell.clear()
                record[name + '/' + title] = dict(formulas=formulas,
                    values_sha256=hashlib.sha256(json.dumps(values, sort_keys=True).encode()).hexdigest())
                result[name][title] = values
    return result


def compare(tab, rows, columns, label):
    next(rows)
    for count, row in enumerate(rows, 1):
        for letter, index in zip('ABCDEFGHIJKL', columns):
            ref = letter + str(count + 4)
            check(tab[ref] == float(row[index]), (label, ref))
    check('A' + str(count + 5) not in tab, (label, 'extra rows'))


def main():
    record = {}
    tables = sheets(record)
    reference = json.loads((ROOT / 'tables/formulas.json').read_text())
    check(reference == record, ('sheet drift', [k for k in set(record)|set(reference)
                                                  if record.get(k) != reference.get(k)]))
    oxygen, pulse, sat, energy = tables.values()
    for tab, file, cols in [('Profile', 'model/results/profiles.csv', 4), ('Fit', 'data/synthetic-profile.csv', 3)]:
        with (O2 / 'en' / file).open() as f:
            compare(oxygen[tab], csv.reader(f), range(cols), tab)
    results = AD / 'model/results'
    cases = ['conservative', 'reactive', 'faster-flow', 'more-dispersion']
    for tab, case in zip(['Tracer', 'Loss', 'Fast', 'Spread'], cases):
        with (results / (case + '-pulse-budget.csv')).open() as f:
            compare(pulse[tab], csv.reader(f), [1,2,4,5,6,7,8,20,10], tab)
    with (SK / 'model/results/time-refinement.csv').open() as f:
        rows = [r for r in csv.DictReader(f) if r['case'] == 'low']
        for i, row in enumerate(rows, 5):
            for col, frac in zip('LMN', ('0.5','0.1','0.01')):
                value = row[f'fraction_{frac}_halfstep_time_relative_difference']
                check(sat['Check'].get(col+str(i)) == (float(value) if value else None), (col, i))
    with ZipFile(SK / 'model/saved-results.zip') as archive:
        for case in ('low', 'high'):
            with TextIOWrapper(archive.open(f'results/{case}-snapshots.csv')) as f:
                compare(sat[case.title()], csv.reader(f), [0,2,3,4], case)
    fields = ('actual_h_s c_A c_B n_A n_B delta_Xi_plus delta_Xi_minus Xi_plus Xi_minus xi_net G_ex '
              'delta_D_state P_diss endpoint_power_energy dissipation_gap total_residual A_extent_residual B_extent_residual')
    with ZipFile(ENERGY / 'model/saved-results.zip') as archive, TextIOWrapper(archive.open('results-r2/step-ledger.csv')) as f:
        steps = [r for r in csv.DictReader(f) if r['run_id'] == 'forward:100s' and float(r['time_s']) <= 200]
    for col, row in zip('BCD', steps, strict=True):
        for i, field in enumerate(fields.split(), 5):
            ref = col + str(i)
            if col == 'D' and i not in (5,6,7,15,17) or not row[field]:
                check(ref not in energy['Steps'], (ref, 'leave blank'))
            else:
                check(isclose(energy['Steps'][ref], float(row[field]), abs_tol=1e-19), (ref, field))

    for lang, module, packet, key in readings():
        def answer(eid, *values):
            body = key.split('## ' + eid, 1)[1].split('\n## ', 1)[0]
            for value in values:
                check(value in body, (lang, eid, value))
        if module == O2:
            answer('O2-E03', '1.922799', '0.994499')
            answer('O2-E05', '9671.840685391', '2.603122386')
            answer('O2-E07', '9.93%')
            for i in range(5, 12):
                length, d, k, phi, c = [oxygen['Depth'][x+str(i)] for x in 'BCDEF']
                scale = sqrt(d/k)
                ratio = 1/cosh(length/scale)
                flux = phi*c*sqrt(d*k)*tanh(length/scale)
                answer('O2-E04', f'{ratio:.9f}', f'{flux*86400000:.9f}')
                if ratio <= .05:
                    answer('O2-E04', f'{1000*(length-scale*acosh(.05/ratio)):.6f}')
        if module == AD:
            answer('AD-E03', '2.57278115', '1.28372718')
            with (results / 'scenario-summary.csv').open() as f:
                for r in csv.DictReader(f):
                    answer('AD-E04', *(format(float(r[x]), '.9g') for x in ('peak_C','t50_s','width_time_s')))
            for letter in 'DEF':
                residuals = [sum(pulse['Series'][letter+str(j)] for j in range(5+100*i,105+100*i))/100
                             - pulse['Bottles']['D'+str(i+5)] for i in range(8)]
                answer('AD-E05', f'{sqrt(sum(x*x for x in residuals)/8):.9g}')
        if module == SK:
            answer('SK-E04', '1.9514517161560465', '0.496995')
            for i in range(5, 11):
                start, fraction = (.001 if i < 8 else 10), sat['Events']['B'+str(i)]
                time = (start*(1-fraction)+.1*log(1/fraction))/1e-5
                answer('SK-E03', f'{time:.6f}', f"{sat['Events']['F'+str(i)]:.6f}")
        if module == ENERGY:
            answer('ENERGY-E01', '0.19999999999999996', '5.50')
            answer('ENERGY-E04', '83333', '208', '133')
            for r in steps[1:]:
                answer('ENERGY-E04', f"{1000*float(r['dissipation_gap']):.4f}")
            check('10^{-11}' in packet and '0.005' in packet, lang)
    print('Workbook OK. 23 exercises per language, four totals of 100, sheet data and answer checks passed.')


if __name__ == '__main__':
    main()
