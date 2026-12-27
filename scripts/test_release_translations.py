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
    def test_russian_chapters_keep_decimal_points_and_latin_units(self):
        # "2,600" reads as 2.6 in Russian, so numbers never contain a comma here.
        folder = Path(__file__).resolve().parents[1] / 'translations/ru/chapters'
        for chapter in sorted(folder.glob('*.md')):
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

    def test_complete_modeling_readings_and_no_execution(self):
        repo = Path(__file__).resolve().parents[1]
        for lang in ['en', 'ru']:
            with self.subTest(lang=lang), tempfile.TemporaryDirectory() as temporary:
                stage = Path(temporary) / 'project'
                readings = modeling.prepare(repo, stage, lang)
                config = json.loads((stage / '_quarto.yml').read_text())
                self.assertFalse(config['execute']['enabled'])
                self.assertEqual(len(readings), len(set(readings)))
                # Compare with the independently maintained module source inventories.
                for module in ['oxygen-diffusion', 'advection-dispersion',
                               'saturation-kinetics', 'energy-constraints']:
                    folder = repo / 'courses' / module / lang
                    for source in folder.iterdir():
                        if source.suffix in ['.md', '.qmd'] and any(
                                word in source.name for word in ['student-packet', 'instructor-packet',
                                'worked-answers', 'curriculum', 'pilot-protocol', 'verification-methods',
                                'scientific-reading', 'module-reading']):
                            self.assertIn(str(source.relative_to(repo)), readings)
                for name in readings:
                    self.assertTrue((stage / name).is_file(), name)
                combined = '\n'.join((stage / name).read_text() for name in readings)
                notes = re.findall(r'^\[\^([^\]]+)\]:', combined, re.MULTILINE)
                anchors = re.findall(r'\{#([\w-]+)', combined)
                self.assertEqual(len(notes), len(set(notes)), 'ambiguous note definitions')
                self.assertEqual(len(anchors), len(set(anchors)), 'ambiguous explicit destinations')
                self.assertTrue(any('modeling-guide' in name for name in readings))
                # Each volume carries the live Chapter 8 and Appendix B, not a module's pinned copy.
                prefix = 'translations/ru/' if lang == 'ru' else ''
                for source in [f'{prefix}chapters/08-the-equation.md', f'{prefix}appendices/b-model-toolkit.md']:
                    self.assertIn(source, config['book']['chapters'][2]['chapters'])
                    # A stale copy staged under the current name must fail too.
                    live = (repo / source).read_text().split('---\n', 2)[2].lstrip()
                    staged = (stage / source).read_text().split('\n\n', 1)[1]
                    live = modeling.link_files(repo, source, live, readings)
                    self.assertEqual(live, re.sub(r'\[\^volume-\d+-', '[^', staged))
                    # A caption may hold links of its own, so the image path follows the last bracket.
                    images = re.findall(r'!\[(?:[^\[\]]|\[[^\]]*\](?:\([^)]*\))?)*\]\(([^)]+)\)',
                                        (stage / source).read_text())
                    self.assertEqual(len(images), (stage / source).read_text().count('!['))
                    for image in images:
                        target = stage / image[1:] if image.startswith('/') else (stage / source).parent / image
                        self.assertTrue(target.is_file(), image)
                # Every relative link in the volume leads to one of its readings.
                self.assertEqual(re.findall(r'(?<!!)\[[^\[\]]+\]\((?!https?:|#)[^()\s]+\)(?!\{reading=)', combined), [])
                for place in re.findall(r'\{reading="([^"]+)"', combined):
                    self.assertIn(place, anchors)
                self.assertFalse(any(name.endswith(('08-the-equation.ru.md', 'b-model-toolkit.ru.md'))
                                     for name in readings))
                # The volume note maps titles cited by exercises to headings that exist now.
                live = (stage / f'{prefix}chapters/08-the-equation.md').read_text()
                headings = re.findall(r'^## (.+?)(?: \{.*)?$', live, re.MULTILINE)
                note = (stage / 'index.md').read_text()
                cited = ({'Conservation: the only law you need': 'Conservation: the framework for the model'}
                         if lang == 'en' else {
                             'Сохранение: единственный необходимый закон': 'Сохранение вещества: основа модели',
                             'Conservation: the only law you need': 'Сохранение вещества: основа модели',
                             'What moves: transport': 'Что движется: перенос',
                             'What reacts: rate expressions': 'Что реагирует: выражения для скоростей',
                             'Let the water move': 'Пусть вода движется',
                             'What we sacrificed': 'Чем мы пожертвовали',
                             'Профиль поровой воды, теперь с объяснением': 'Профиль поровой воды: объяснение'})
                for old, new in cited.items():
                    self.assertIn(old, combined)
                    self.assertIn(old, note)
                    self.assertIn(new, headings)
                    self.assertIn(new, note)
                self.assertEqual(sum('optional-observed-data/' in name for name in readings), 2)

    @unittest.skipUnless(shutil.which('quarto'), 'needs the Quarto command')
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
                return subprocess.run(['quarto', 'pandoc', '--from', 'markdown', '--to', fmt, '--lua-filter',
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
