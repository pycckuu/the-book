"""Add the pages that are only on the website to one rendered language site.

They are the note on molecular energy levels and the page with all workbook files
and the answers to the chapter problems.
"""
import argparse
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from russian_citations import write_style

NOTE = 'notes/molecular-energy-levels.md'
# A link to an answer opens it.
OPEN = '''<script>
function openAnswer() {
  const answer = document.getElementById(location.hash.slice(1));
  if (answer && answer.tagName === 'DETAILS') { answer.open = true; answer.scrollIntoView(); }
}
addEventListener('hashchange', openAnswer);
addEventListener('load', openAnswer);
// The other language opens at the answer opened last.
const other = document.querySelector('a.language-switch');
if (other) document.querySelectorAll('details.answer').forEach(answer => answer.addEventListener('toggle', () => {
  if (answer.open) other.hash = answer.id;
  else if (other.hash === '#' + answer.id) other.hash = '';
}));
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


def add_pages(output):
    index = output / 'search.json'
    pages = ['workbook.html', 'notes/molecular-energy-levels.html']
    rows = [r for r in json.loads(index.read_text(encoding='utf-8'))
            if r['href'].split('#')[0] not in pages]
    for page in pages:
        doc = (output / page).read_text(encoding='utf-8')
        title = html.unescape(doc.split('<title>')[1].split('</title>')[0])
        main = doc.split('</header>', 1)[1].split('</main>', 1)[0]
        main = re.sub(r'<script\b.*?</script>', '', main, flags=re.S)
        parts = re.split(r'<(?:section|details) id="([^"]+)"[^>]*>', main)
        for anchor, body in zip([''] + parts[1::2], parts[::2]):
            if anchor.startswith('answer-'):  # The answers and their notes stay closed until the reader opens them.
                break
            heading = re.search(r'<h[23][^>]*>(.*?)</h[23]>', body, re.S)
            if heading:
                body = body[heading.end():]
            href = page + ('#' + anchor if anchor else '')
            text = html.unescape(re.sub(r'<[^>]+>', ' ', body))
            rows.append(dict(objectID=href, href=href, title=title,
                             section=html.unescape(re.sub(r'<[^>]+>', '', heading[1])) if heading else '',
                             text=' '.join(text.split()), crumbs=[title]))
    index.write_text(json.dumps(rows, ensure_ascii=False), encoding='utf-8')


def share(output, lang):
    root = 'https://pycckuu.github.io/the-book/'
    base = root + ('ru/' if lang == 'ru' else '')
    card = base + ('img/' if lang == 'ru' else 'sources/img/') + 'social-card.png'
    sm = output / 'sitemap.xml'
    xml = sm.read_text(encoding='utf-8')
    for page in ('workbook.html', 'notes/molecular-energy-levels.html'):
        path = output / page
        doc = path.read_text(encoding='utf-8')
        title = doc.split('<title>')[1].split('</title>')[0]
        if page == 'workbook.html':
            desc = 'Таблицы, данные и решения к задачам книги «Невидимые архитекторы».' if lang == 'ru' else 'Spreadsheets, data files and worked answers for the exercises in The Invisible Architects.'
        else:
            desc = 'Откуда у молекулы уровни энергии и когда можно считать, что энергия меняется непрерывно? Заметка к главе 1 книги «Невидимые архитекторы».' if lang == 'ru' else 'What sets the energy levels of a molecule, and when can we treat them as continuous? A note to Chapter 1 of The Invisible Architects.'
        tags = f'''<link rel="canonical" href="{base}{page}">
<link rel="icon" href="{base}sources/img/favicon.png">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{card}">
<meta name="twitter:card" content="summary_large_image">'''
        path.write_text(doc.replace('</head>', tags + '\n</head>', 1), encoding='utf-8')
        loc = f'<loc>{base}{page}</loc>'
        if loc not in xml:
            xml = xml.replace('</urlset>', f'  <url>{loc}</url>\n</urlset>')
    sm.write_text(xml, encoding='utf-8')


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
    filters = ['filters/notes.lua', 'filters/language-switch.lua', 'filters/units.lua']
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
        if args.lang == 'ru':
            config['language'] = {'skip-to-content': 'Перейти к основному тексту'}
            config.update(write_style(stage, args.quarto))
        (stage / '_quarto.yml').write_text(json.dumps(config), encoding='utf-8')
        subprocess.run([args.quarto, 'render', '--to', 'html'], check=True, cwd=stage)
        built = stage / '_site'
        for page in ['notes/molecular-energy-levels.html', 'workbook.html']:
            if not (built / page).is_file():
                raise SystemExit(f'Missing {page} ({args.lang})')
        # Keep the scripts and styles of each page alongside it.
        shutil.copytree(built, args.output, dirs_exist_ok=True)
        add_pages(args.output)
        share(args.output, args.lang)


if __name__ == '__main__':
    main()
