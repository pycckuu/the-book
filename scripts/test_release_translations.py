"""Check the delivered two-volume file contract and complete source selection."""
import importlib.util
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
sys.dont_write_bytecode = True


def check_reading_headings(case, repo, lang, readings):
    """Resolve reading instructions in the original sources against this edition."""
    base = repo / 'translations/ru' if lang == 'ru' else repo
    courses = repo / 'courses'
    books = [base / 'index.md'] + sorted(base.glob('chapters/*.md')) + sorted(base.glob('appendices/*.md'))
    titles, sections, numbers = {}, {}, {}
    errors, checked = [], set()

    def clean(s):
        return ' '.join(s.split())

    def prose(path):
        fence = ''
        for n, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if fence:
                if re.fullmatch(r'\s*' + fence[0] + '{' + str(len(fence)) + r',}\s*', line):
                    fence = ''
            elif start := re.match(r'^\s*(```+|~~~+)', line):
                fence = start[1]
            else:
                yield n, line

    # A module also assigns a reading from the previous module. Keep its scope separate.
    saturation = courses / 'saturation-kinetics' / lang / 'scientific-reading.md'
    for source in books + [saturation]:
        headings = []
        for _, line in prose(source):
            if m := re.match(r'^(?:title:\s*|#{1,6}\s+)(.+)', line):
                text = re.sub(r'\s*\{[#.][^}]*\}\s*$', '', m[1])
                text = re.sub(r'`[^`]+`\{=latex\}', '', text)
                headings.append(clean(text.strip('"')))
        case.assertTrue(headings, source)
        title, sections[source] = headings[0], headings[1:]
        case.assertNotIn(title, titles, source)
        titles[title] = source
        if source in books and '-' in source.name:
            numbers[source.name.split('-')[0].lstrip('0').upper()] = source

    # Reading lists use a parent title (often bold), a chapter/appendix number,
    # or the oxygen packet's implicit Chapter 8. Inspect every quote in the list.
    parent = r'\b(?:chapter|глав(?:а|ы|е|у|ах|ой)?)\s*(\d+)\b|\b(?:appendix|приложени\w*)\s+([A-E])\b'
    token = re.compile(parent + r'|\*\*([^*]+)\*\*|"([^"]+)"|“([^”]+)”|«([^»]+)»', re.I)
    cue = re.compile(parent + r'|\b(?:reading|чтение):|\b(?:book|chapter|sections?|heading|see|см|'
                     r'глав(?:а|ы|е|у|ах|ой)?|раздел(?:а|ов|ы|е|ах|у)?|приложени\w*|прочита\w*|read)\b|^\| (?:AD-LO|\*\*)', re.I)
    def inspect(line, module, role, where):
        # Paper titles in citations and quoted examples in code are not readings.
        if line.startswith(('title:', '[^')):
            return
        line = re.sub(r'\[[^\]]+\]\((?:https?://|scientific-reading\.md)[^)]*\)|`[^`]*`', '', line)
        if not re.search(r'["“«]', line):
            if re.search(r'\b(?:follows|следует за разделом) \*\*', line, re.I):
                for label in re.findall(r'\*\*([^*]+)\*\*', line):
                    if titles.get(label) != saturation:
                        yield f'{where}: unknown prerequisite {label!r}'
            return
        if not (cue.search(line) or role == 'module' or re.search(r'\*\*[^*]+\*\*,', line)
                or any(f'«{t}»' in line or f'“{t}”' in line or f'"{t}"' in line for t in titles)):
            return
        owner = numbers.get('8') if module == 'oxygen-diffusion' else None
        for m in token.finditer(line):
            if m[1] or m[2]:
                owner = numbers.get((m[1] or m[2]).upper())
                if not owner:
                    yield f'{where}: unknown {m[0]}'
                continue
            label = clean(next(x for x in m.groups()[2:] if x))
            if label in titles:
                owner = titles[label]
            elif m[3] or not owner or label not in sections[owner]:
                target = owner.relative_to(repo) if owner else 'a reading title'
                yield f'{where}: {label!r} missing in {target}'
            elif owner in books:
                checked.add((module, role))

    # A missing section and a real heading from the wrong chapter must both fail.
    prefix = 'Reading: Chapter 8 ' if lang == 'en' else 'Чтение: глава 8 '
    other = next(h for h in sections[numbers['1']] if h not in sections[numbers['8']])
    foreign = 'Что движется: перенос' if lang == 'en' else 'What moves: transport'
    for quote in ['"Missing section"', f'“{other}”', '«Нет такого раздела»', f'«{foreign}»']:
        case.assertTrue(list(inspect(prefix + quote, '', '', 'control')), quote)

    inputs = {repo / name for name in readings if name.startswith('courses/')}
    for leaf in ('README.md', 'DEPENDENCIES.md', 'fragments/*.md'):
        inputs.update(courses.glob(f'*/{lang}/{leaf}'))
    for path in sorted(inputs):
        module = path.relative_to(courses).parts[0]
        role = path.stem.split('-')[0]
        for n, line in prose(path):
            errors.extend(inspect(line, module, role, f'{lang} {path.relative_to(repo)}:{n}'))

    ad = courses / 'advection-dispersion' / lang
    maps = {'dependencies.json': 'external_readings'}
    if lang == 'ru':
        maps['reading-map.json'] = 'existing_book_required_not_translated_here'
    for name, key in maps.items():
        data = json.loads((ad / name).read_text(encoding='utf-8'))
        rows = data[key]
        case.assertEqual({titles.get(row['title']) for row in rows},
                         {numbers['8'], numbers['10'], numbers['B']}, name)
        for i, row in enumerate(rows):
            owner = titles.get(row['title'])
            where = f'{lang} {name} {key}[{i}]'
            if owner not in books:
                errors.append(f"{where}: unknown title {row['title']!r}")
            else:
                case.assertTrue(row['headings'], where)
                for label in row['headings']:
                    if label not in sections[owner]:
                        errors.append(f'{where}: {label!r} missing in {owner.relative_to(repo)}')
        for route in data.get('new_translated_locators', []):
            file, anchor = route['target'].split('#')
            heading = f"## {route['Русский']} {{#{anchor}}}"
            case.assertIn(heading, (ad / file).read_text(encoding='utf-8').splitlines(), name)

    # Losing a quote syntax or an entire reading list must not turn this green.
    for module in ('oxygen-diffusion', 'advection-dispersion', 'saturation-kinetics', 'energy-constraints'):
        if (module, 'curriculum') not in checked:
            errors.append(f'{lang} {module}: no book section checked')
    case.assertFalse(errors, '\n'.join(errors))


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


release = load('release', 'build-release-translations.py')
modeling = load('modeling', 'build-modeling.py')
# Only stand in for the external renderer; release naming and failure policy are real.
HELPER = '''import argparse
from pathlib import Path
p = argparse.ArgumentParser()
p.add_argument('--to'); p.add_argument('--output'); p.add_argument('--quarto')
p.add_argument('--lang', default='ru')
a = p.parse_args()
folder = Path(a.output) / a.to
folder.mkdir(parents=True)
name = 'modeling-' + a.lang if Path(__file__).name == 'build-modeling.py' else 'the-invisible-architects-ru'
(folder / (name + '.' + a.to)).write_bytes(b'rendered document')
'''


class TwoVolumeRelease(unittest.TestCase):
    def test_russian_pages_keep_decimal_points_and_latin_units(self):
        # "2,600" reads as 2.6 in Russian, so numbers never contain a comma here.
        root = Path(__file__).resolve().parents[1] / 'translations/ru'
        pages = sorted((root / 'chapters').glob('*.md')) + sorted((root / 'appendices').glob('*.md'))
        pages.append(root / 'notes/molecular-energy-levels.md')
        for chapter in pages:
            for number, line in enumerate(chapter.read_text(encoding='utf-8').splitlines(), 1):
                if line.startswith('[^'):
                    continue  # Notes quote English titles such as "A 3,800-million-year record".
                with self.subTest(chapter=chapter.name, line=number):
                    self.assertIsNone(re.search(r'(?<![\w/.\-])\d+,\d+(?![\w,/])', line))
                    self.assertIsNone(re.search(r'\d (?:м|км|с|см|мм|Па|атм|бар)(?![\w-])', line))

    def test_release_contract_and_render_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo, output = root / 'repo', root / 'dist'
            repo.mkdir()
            with self.assertRaisesRegex(SystemExit, 'requires two-volume'):
                release.build(repo, output, 'quarto')
            for name in ['translations/ru/build-chapters.py', 'scripts/build-modeling.py']:
                helper = repo / name
                helper.parent.mkdir(parents=True)
                helper.write_text(HELPER)
            output.mkdir()
            for fmt in ['pdf', 'epub']:
                (output / f'the-invisible-architects.{fmt}').write_bytes(b'English book')
            # Old standalone modules must not silently reappear as extra release files.
            extra = output / 'oxygen-diffusion-module-ru.pdf'
            extra.write_bytes(b'old module')
            with self.assertRaisesRegex(SystemExit, 'unexpected='):
                release.build(repo, output, 'quarto')
            extra.unlink()
            # The first failed run already produced files. A rerun must not overwrite them.
            with self.assertRaisesRegex(SystemExit, 'overwrite'):
                release.build(repo, output, 'quarto')
            for file in output.iterdir():
                if not file.name.startswith('the-invisible-architects.'):
                    file.unlink()
            assets = release.build(repo, output, 'quarto')
            self.assertEqual(len(assets), 8)
            self.assertEqual({(a['language'], a['scope']) for a in assets},
                             {('en', 'book'), ('ru', 'book'), ('en', 'modeling'), ('ru', 'modeling')})
            for lang in ['en', 'ru']:
                for scope in ['book', 'modeling']:
                    self.assertEqual(sum(a['language'] == lang and a['scope'] == scope for a in assets), 2)
            self.assertEqual(json.loads((output / 'translation-assets.json').read_text())['assets'], assets)
            (repo / 'scripts/build-modeling.py').write_text(HELPER + "\nraise SystemExit(3)\n")
            with self.assertRaises(subprocess.CalledProcessError):
                release.build(repo, root / 'failed', 'quarto')

    def test_site_downloads(self):
        repo = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            for path in release.downloads(repo):
                target = site / path.relative_to(repo)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(path.read_bytes())
            release.check_downloads(repo, site)
            for path in release.downloads(repo):
                target = site / path.relative_to(repo)
                target.write_bytes(b'old')
                with self.assertRaisesRegex(SystemExit, path.name):
                    release.check_downloads(repo, site)
                target.write_bytes(path.read_bytes())

    def test_workbook_data_and_marks(self):
        subprocess.run([sys.executable, '-B', str(Path(__file__).with_name('check_workbook.py'))],
                       check=True)

    def test_final_assignment_handouts(self):
        folder = Path(__file__).resolve().parents[1] / 'courses/final-assignment'
        subprocess.run([sys.executable, '-B', str(folder / 'make_data.py'), '--check'], check=True)

    def test_module_previews(self):
        repo = Path(__file__).resolve().parents[1]
        for lang in ('en', 'ru'):
            for module, prefix in zip(modeling.MODULES, modeling.PREFIXES):
                with self.subTest(lang=lang, module=module), tempfile.TemporaryDirectory() as tmp:
                    stage = Path(tmp) / 'project'
                    modeling.prepare(repo, stage, lang, module)
                    config = json.loads((stage / '_quarto.yml').read_text())
                    self.assertFalse(config['execute']['enabled'])
                    self.assertEqual(len(config['project']['resources']), 1)
                    rubric = (stage / f'courses/teacher-{lang}.md').read_text()
                    self.assertEqual(set(re.findall(r'^\| (\w+)-E', rubric, re.M)), {prefix})

    def test_complete_modeling_readings_and_no_execution(self):
        repo = Path(__file__).resolve().parents[1]
        for lang in ['en', 'ru']:
            with self.subTest(lang=lang), tempfile.TemporaryDirectory() as temporary:
                stage = Path(temporary) / 'project'
                readings = modeling.prepare(repo, stage, lang)
                config = json.loads((stage / '_quarto.yml').read_text())
                self.assertFalse(config['execute']['enabled'])
                self.assertIn('numbers=noenddot', config['format']['pdf']['classoption'])
                self.assertEqual(len(readings), len(set(readings)))
                suffix = '-ru' if lang == 'ru' else ''
                comparison = 'courses/oxygen-diffusion/optional-observed-data/data-comparison-'
                tasks = [f'courses/oxygen-diffusion/{lang}/student-packet-{lang}.md',
                         comparison + 'task' + suffix + '.md',
                         f'courses/advection-dispersion/{lang}/student-packet-{lang}.qmd',
                         f'courses/saturation-kinetics/{lang}/student-packet.md',
                         f'courses/energy-constraints/{lang}/student-packet.md',
                         f'courses/final-assignment/assignment-{lang}.md']
                keys = [f'courses/oxygen-diffusion/{lang}/instructor-packet-{lang}.md',
                        comparison + 'solutions' + suffix + '.md',
                        f'courses/advection-dispersion/{lang}/worked-answers-{lang}.qmd',
                        f'courses/saturation-kinetics/{lang}/OPEN-worked-answers.md',
                        f'courses/energy-constraints/{lang}/OPEN-worked-answers.md',
                        f'courses/modeling-guide/modeling-guide-{lang}.md',
                        f'courses/final-assignment/answer-{lang}.md',
                        f'courses/chapter-problems/answers-{lang}.md']
                teacher = [f'courses/teacher-{lang}.md', f'courses/final-assignment/rubric-{lang}.md']
                chapters = config['book']['chapters']
                self.assertEqual(chapters[0], 'index.md')
                self.assertEqual([p['chapters'] for p in chapters[1:-1]], [tasks, keys, teacher])
                self.assertIn('references', chapters[-1])
                self.assertEqual(readings, tasks + keys + teacher)
                curricula = [str(p.relative_to(repo)) for p in repo.glob(f'courses/*/{lang}/curriculum*.md')]
                check_reading_headings(self, repo, lang, tasks + teacher + curricula)
                self.assertEqual((stage / 'index.md').read_bytes(),
                                 (repo / f'courses/start-{lang}.md').read_bytes())
                student = '\n'.join((stage / p).read_text() for p in ['index.md'] + tasks)
                self.assertNotRegex(student.lower(),
                    r'\b(accepted|pinned|predeclared|owner|pilot|p0[23]|пилот\w*|владел\w*)\b')
                self.assertNotRegex(student, r'!\[|worked-answers|instructor-packet|verification\.json')
                self.assertLess(student.index('## O2-E01'), 6500)
                outcomes = [('O2', [10,15,20,15,20,15,5]), ('AD', [10,20,25,20,15,10]),
                            ('SK', [15,20,25,25,15]), ('ENERGY', [15,20,20,30,15])]
                for i, (prefix, points) in zip([0,2,3,4], outcomes):
                    packet = (stage / tasks[i]).read_text()
                    key = (stage / keys[i]).read_text()
                    exercise = r'^## (' + prefix + r'-E\d\d)\b'
                    ids = [f'{prefix}-E{j:02}' for j in range(1,len(points)+1)]
                    self.assertEqual(re.findall(exercise, key, re.M), ids)
                    self.assertEqual(re.findall(exercise + r'.*?\((\d+) (?:points|баллов)\)', packet, re.M),
                                     list(zip(ids, map(str, points))))
                    for eid in ids:
                        self.assertIn('{#' + eid.lower() + '}', packet)
                        self.assertIn('{#' + eid.lower().replace('-', '-answer-') + '}', key)
                    for body in re.split(exercise, packet, flags=re.M)[2::2]:
                        links = set(re.findall(r'\]\(([^)]+)\)', body))
                        self.assertLessEqual(sum('d-math-without-pain' not in x for x in links), 3)
                everything = '\n'.join((stage / p).read_text() for p in readings)
                self.assertEqual(set(config['project']['resources']),
                                 {str(p.relative_to(repo)) for p in release.downloads(repo)})
                files = (repo / f'courses/files-{lang}.md').read_text()
                for file in config['project']['resources']:
                    if not file.endswith('problems.xlsx'):  # Linked from the chapters.
                        self.assertIn(modeling.SITE + file, everything if 'feed-pause' in file else student)
                    if 'feed-pause' not in file:
                        self.assertIn(f'{"../" if lang == "ru" else ""}{file})', files)
                    self.assertEqual((stage / file).read_bytes(), (repo / file).read_bytes())
                for name in readings:
                    self.assertTrue((stage / name).is_file(), name)
                combined = '\n'.join((stage / name).read_text() for name in readings)
                self.assertNotRegex(combined, '[—–]')
                self.assertLess(len(combined.split()), 20000)
                self.assertLess(len(student.split('## O2-E01')[0].split()), 700)
                self.assertIn('numbers=noenddot', (repo / '_quarto.yml').read_text())
                notes = re.findall(r'^\[\^([^\]]+)\]:', combined, re.MULTILINE)
                anchors = re.findall(r'\{#([\w-]+)', combined)
                self.assertEqual(len(notes), len(set(notes)), 'ambiguous note definitions')
                self.assertEqual(len(anchors), len(set(anchors)), 'ambiguous explicit destinations')
                guide = stage / keys[-3]
                figures = re.findall(r'^!\[.*\]\(([^)]+\.png)\)', guide.read_text(), re.M)
                self.assertEqual(len(figures), 5)
                task, answer = [(stage / p).read_text() for p in (tasks[-1], keys[-2])]
                self.assertEqual(answer.count(f'](../modeling-guide/figures/{lang}/feed-pause.png)'), 1)
                figures.append(f'../modeling-guide/figures/{lang}/feed-pause.png')
                # The handout must not reveal the result. Its three tables open in this order.
                for spoiler in ('91.95', '104.8', '13.88', '30-70%', '30 to 70%', '/summary.csv', 'feed_pause_model'):
                    self.assertNotIn(spoiler, task)
                self.assertLess(task.index('water.csv'), task.index('cells.csv'))
                self.assertLess(task.index('cells.csv'), task.index('record.csv'))
                self.assertEqual(sum(map(int, re.findall(r'^\d\. \*\*.*?(\d+)\.\*\*',
                                                         (stage / teacher[-1]).read_text(), re.M))), 100)
                chapter = repo / ('translations/ru' if lang == 'ru' else '') / 'chapters/10-the-water-planet.md'
                page = modeling.SITE + ('ru/' if lang == 'ru' else '') + 'workbook.html'
                self.assertIn(page + '#final-assignment', chapter.read_text())
                self.assertIn('{#final-assignment}', files)
                self.assertIn(page, (stage / 'index.md').read_text())
                for image in figures:
                    self.assertTrue((guide.parent / image).is_file(), image)
                self.assertFalse(any(stage.rglob('*pilot-protocol*')))
                self.assertFalse(any(stage.rglob('provenance.json')))
                # Every relative link in the volume leads to one of its readings.
                self.assertEqual(re.findall(r'(?<!!)\[[^\[\]]+\]\((?!https?:|#)[^()\s]+\)(?!\{reading=)', combined), [])
                for place in re.findall(r'\{reading="([^"]+)"', combined):
                    self.assertIn(place, anchors)

    @unittest.skipUnless(shutil.which('quarto') or shutil.which('pandoc'), 'needs Pandoc')
    def test_notes_print_once_and_cited_works_reach_the_references(self):
        repo = Path(__file__).resolve().parents[1]
        text = """---
bibliography: work.bib
---

# One

First.[^a] Second.[^b][^a] Third.[^a]

# Two

Again.[^a]

[^a]: Ann Ash, "Old Mud," 1990. [@Ash1990]
[^b]: A remark without its source. [@Birch1991]
"""
        bib = ('@article{Ash1990, author={Ash, Ann}, title={Old Mud}, year={1990}}\n'
               '@article{Birch1991, author={Birch, Bo}, title={New Mud}, year={1991}}\n')
        with tempfile.TemporaryDirectory() as temporary:
            Path(temporary, 'work.bib').write_text(bib)
            def convert(fmt):
                command = ['quarto', 'pandoc'] if shutil.which('quarto') else ['pandoc']
                return subprocess.run(command + ['--from', 'markdown', '--to', fmt, '--lua-filter',
                                       str(repo / 'filters/notes.lua'), '--citeproc'], input=text, text=True,
                                      cwd=temporary, check=True, capture_output=True).stdout
            latex, page = convert('latex'), convert('html')
        # The full note once per chapter; a distant repeat points back, an immediate one reuses the mark.
        self.assertEqual(latex.count('Old Mud,'), 2)
        self.assertEqual(latex.count('See note'), 1)
        self.assertEqual(latex.count(r'\textsuperscript{\ref{booknote-1}}'), 1)
        self.assertIn(r'\textsuperscript{,}', latex)
        self.assertNotIn('(Ash 1990)', latex)
        self.assertIn('Birch 1991', latex)
        self.assertEqual(latex.count(r'\bibitem'), 2)
        self.assertEqual(page.count('href="#fn1"'), 3)


if __name__ == '__main__':
    unittest.main()
