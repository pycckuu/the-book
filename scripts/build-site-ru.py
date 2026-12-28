"""Render the Russian book as a website with the page addresses of the English one.

The chapter list, parts and site options come from the root _quarto.yml; only the
words are Russian. `chapters/08-the-equation.html` becomes `ru/chapters/08-the-equation.html`.

    python3 scripts/build-site-ru.py --output _book/ru
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from russian_citations import write_style

WORDS = {
    'The Invisible Architects': 'Невидимые архитекторы',
    'How Microbes Built the World': 'Как микробы построили мир',
    'Igor Markelov': 'Игорь Маркелов',
    'Part I: The Rules of the Game': 'Часть I: Правила игры',
    'Part II: The First Society': 'Часть II: Первое общество',
    'Part III: The Great Mergers': 'Часть III: Великие слияния',
    'Part IV: The Hidden World and the Future': 'Часть IV: Скрытый мир и будущее',
}
# Shown by search engines and in link previews.
DESCRIPTION = ('Как невидимые организмы построили планету, на которой мы живём: история микробов '
               'от первых клеток до подземных вод и климата, с формулами и числами там, где слов не хватает.')
CARD = 'img/social-card.png'


def translated(chapters):
    return [name if isinstance(name, str) else
            {'part': WORDS[name['part']], 'chapters': name['chapters']} for name in chapters]


def pages(chapters):
    for entry in chapters:
        if isinstance(entry, str):
            yield entry
        else:
            yield from entry['chapters']


def prepare(repo, stage, english):
    """Stage the Russian sources at the English paths and return the project config."""
    book = english['book']
    names = list(pages(book['chapters'] + book['appendices']))
    russian = repo / 'translations/ru'
    for name in names:
        if not (russian / name).is_file():
            raise SystemExit(f'No Russian page for {name}.')
    for folder in ['chapters', 'appendices', 'img']:
        shutil.copytree(russian / folder, stage / folder)
    for folder in ['courses', 'filters', 'sources']:
        shutil.copytree(repo / folder, stage / folder, ignore=shutil.ignore_patterns('__pycache__', '.*'))
    for name in ['index.md', 'references.md']:
        shutil.copyfile(russian / name, stage / name)
    for name in names:
        page = stage / name
        text = page.read_text(encoding='utf-8').replace('](../../../courses/', '](../courses/')
        if name.endswith('/epilogue.md'):  # Follows Chapter 10 without becoming Chapter 11.
            title = re.search(r'^title: "(.+)"\n', text, re.MULTILINE)
            text = text.replace(title[0], '', 1).replace(
                '---\n\n', f'---\n\n# Эпилог. {title[1]} {{#what-is-life .unnumbered}}\n\n', 1)
        page.write_text(text, encoding='utf-8')
    site = {**book, 'title': WORDS[book['title']], 'subtitle': WORDS[book['subtitle']],
            'author': WORDS[book['author']], 'output-file': book['output-file'] + '-ru',
            'chapters': translated(book['chapters']), 'description': DESCRIPTION,
            'site-url': book['site-url'] + 'ru/',
            'open-graph': {**book['open-graph'], 'image': book['site-url'] + 'ru/' + CARD},
            'twitter-card': {**book['twitter-card'], 'image': book['site-url'] + 'ru/' + CARD}}
    for name in ['render', 'downloads']:  # The Russian PDF and EPUB lie next to the English ones.
        site.pop(name, None)
    site['sidebar'] = {'tools': [{'icon': 'table', 'text': 'Моделирование: файлы и ответы',
                                  'href': book['site-url'] + 'ru/workbook.html'}, {'icon': 'download', 'text': 'Скачать', 'menu': [
        {'text': f'Скачать {kind.upper()}', 'href': f'../{site["output-file"]}.{kind}'} for kind in book['downloads']]}]}
    return {'project': {'type': 'book', 'output-dir': '_book', 'resources': [CARD]}, 'book': site, 'lang': 'ru',
            'language': {'skip-to-content': 'Перейти к основному тексту',
                         'search-text-placeholder': 'Слово или его часть: озёр',
                         'search-no-results-text': 'Ничего не найдено. Попробуйте часть слова, например «озёр».',
                         'search-matching-documents-text': 'стр. с совпадениями'},
            'execute': {'enabled': False}, 'filters': english['filters'],
            'bibliography': 'sources/bibliograph.bib',
            'format': {'html': {k: english['format']['html'][k]
                                for k in ['theme', 'css', 'canonical-url', 'toc', 'number-sections'] if k in english['format']['html']}}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--quarto', default='quarto')
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    if args.output.exists():
        parser.error(f'{args.output} already exists.')
    english = json.loads(subprocess.run([args.quarto, 'inspect', str(repo)], check=True,
                                        capture_output=True, text=True).stdout)['config']
    with tempfile.TemporaryDirectory(prefix='book-ru-') as temporary:
        stage = Path(temporary) / 'site'
        stage.mkdir()
        config = prepare(repo, stage, english) | write_style(stage, args.quarto)
        (stage / '_quarto.yml').write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding='utf-8')
        subprocess.run([args.quarto, 'render', '--to', 'html'], cwd=stage, check=True)
        subprocess.run([sys.executable, str(repo / 'scripts/build-web-pages.py'), '--lang', 'ru',
                        '--output', str(stage / '_book'), '--quarto', args.quarto], check=True)
        shutil.copytree(stage / '_book', args.output)


if __name__ == '__main__':
    main()
