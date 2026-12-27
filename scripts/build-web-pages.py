"""Add the pages that are only on the website to one rendered language site.

They are the note on molecular energy levels and the page with all workbook files
and the answers to the chapter problems.
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

NOTE = 'notes/molecular-energy-levels.md'
# A link to an answer opens it.
OPEN = '''<script>
function openAnswer() {
  const answer = document.getElementById(location.hash.slice(1));
  if (answer && answer.tagName === 'DETAILS') { answer.open = true; answer.scrollIntoView(); }
}
addEventListener('hashchange', openAnswer);
addEventListener('load', openAnswer);
</script>'''


def workbook(repo, lang):
    """Put each answer from the workbook into a section that opens on a click."""
    text = (repo / f'courses/chapter-problems/answers-{lang}.md').read_text(encoding='utf-8')
    text = re.sub(r'`[^`]+`\{=latex\}', '', text)
    _, *parts = re.split(r'^## (.+?) \{#(answer-\d+) \.unnumbered\}$', text, flags=re.M)
    answers = ''.join(f'\n```{{=html}}\n<details id="{place}" class="answer"><summary>{title}</summary>\n```\n'
                      f'{body}\n```{{=html}}\n</details>\n```\n'
                      for title, place, body in zip(parts[::3], parts[1::3], parts[2::3]))
    page = (repo / f'courses/files-{lang}.md').read_text(encoding='utf-8')
    before, after = page.split('\nANSWERS\n')
    return f'{before}\n{answers}\n```{{=html}}\n{OPEN}\n```\n{after}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lang', choices=['en', 'ru'], required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--quarto', default='quarto')
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    source = repo / 'translations/ru' if args.lang == 'ru' else repo
    chapter = 'chapters/01-budget-of-the-universe'
    for name in ['index.html', chapter + '.html', 'sources/site.css']:
        if not (args.output / name).is_file():
            parser.error(f'Build the book site first. Missing {args.output / name}')
    filters = ['filters/notes.lua', 'filters/language-switch.lua']
    with tempfile.TemporaryDirectory(prefix='web-pages-') as tmp:
        stage = Path(tmp)
        for name in [*filters, 'sources/bibliograph.bib', 'sources/site.css']:
            (stage / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(repo / name, stage / name)
        note = (source / NOTE).read_text(encoding='utf-8')
        for name in [chapter, 'index']:
            note = note.replace(f'](../{name}.md)', f'](../{name}.html)')
        (stage / 'notes').mkdir()
        (stage / NOTE).write_text(note, encoding='utf-8')
        (stage / 'workbook.md').write_text(workbook(repo, args.lang), encoding='utf-8')
        config = {
            'project': {'type': 'default', 'output-dir': '_site', 'render': [NOTE, 'workbook.md']},
            'execute': {'enabled': False}, 'filters': filters,
            'bibliography': 'sources/bibliograph.bib',
            'format': {'html': {'theme': 'cosmo', 'toc': True, 'css': 'sources/site.css'}},
        }
        (stage / '_quarto.yml').write_text(json.dumps(config), encoding='utf-8')
        subprocess.run([args.quarto, 'render', '--to', 'html'], check=True, cwd=stage)
        built = stage / '_site'
        for page in ['notes/molecular-energy-levels.html', 'workbook.html']:
            if not (built / page).is_file():
                raise SystemExit(f'Missing {page} ({args.lang})')
        # Keep the scripts and styles of each page alongside it.
        shutil.copytree(built, args.output, dirs_exist_ok=True)


if __name__ == '__main__':
    main()
