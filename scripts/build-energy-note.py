"""Add the standalone molecular energy note to one rendered language site."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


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
    page = 'notes/molecular-energy-levels.md'
    filters = ['filters/notes.lua', 'filters/language-switch.lua']
    with tempfile.TemporaryDirectory(prefix='energy-note-') as tmp:
        stage = Path(tmp)
        for name in [*filters, 'sources/bibliograph.bib', 'sources/site.css']:
            (stage / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(repo / name, stage / name)
        text = (source / page).read_text(encoding='utf-8')
        for name in [chapter, 'index']:
            text = text.replace(f'](../{name}.md)', f'](../{name}.html)')
        (stage / 'notes').mkdir()
        (stage / page).write_text(text, encoding='utf-8')
        config = {
            'project': {'type': 'default', 'output-dir': '_site', 'render': [page]},
            'execute': {'enabled': False}, 'filters': filters,
            'bibliography': 'sources/bibliograph.bib',
            'format': {'html': {'theme': 'cosmo', 'toc': True, 'css': 'sources/site.css'}},
        }
        (stage / '_quarto.yml').write_text(json.dumps(config), encoding='utf-8')
        subprocess.run([args.quarto, 'render', '--to', 'html'], check=True, cwd=stage)
        built = stage / '_site/notes'
        if not (built / 'molecular-energy-levels.html').is_file():
            raise SystemExit(f'Missing HTML for {source / page}')
        # Keep the page's own scripts and styles alongside it.
        shutil.copytree(built, args.output / 'notes', dirs_exist_ok=True)


if __name__ == '__main__':
    main()
