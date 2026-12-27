"""Check the two HTML notes, the two book appendices and the four EPUBs."""
from pathlib import Path
import html
import re
import sys
import zipfile

SITE = 'https://pycckuu.github.io/the-book/'
NOTE = 'notes/molecular-energy-levels.html'
APP = 'appendices/d-math-without-pain.html'
IDS = ['d-' + key for key in 'units slope cell log decay floor separate compare'.split()]
MOVED = {'Planck1901', 'Einstein1905', 'Davisson1927', 'Kaertner2006Quantum',
         'Adams2013Quantum', 'FieldGriffin2008StatThermo', 'IrikuraThermo'}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def epub(path):
    with zipfile.ZipFile(path) as archive:
        return '\n'.join(archive.read(name).decode('utf-8') for name in archive.namelist()
                         if name.endswith(('.html', '.xhtml', '.opf', '.ncx')))


def check(root, lang):
    ru = lang == 'ru'
    prefix = 'ru/' if ru else ''
    site = root / prefix
    base = SITE + prefix
    app = (site / APP).read_text(encoding='utf-8')
    note = (site / NOTE).read_text(encoding='utf-8')
    chapter = (site / 'chapters/01-budget-of-the-universe.html').read_text(encoding='utf-8')
    refs = (site / 'references.html').read_text(encoding='utf-8')
    book = epub(root / ('the-invisible-architects-ru.epub' if ru else 'the-invisible-architects.epub'))
    model = epub(root / f'modeling-{lang}.epub')
    switch = ('../../' if ru else '../ru/') + NOTE
    require(f'class="language-switch" href="{switch}"' in note and
            re.search(r'<html\b[^>]* lang="' + lang + '"', note),
            f'{lang} note language switch')
    for locale, path in (('en', ''), ('ru', 'ru/'), ('x-default', '')):
        require(f'rel="alternate" hreflang="{locale}" href="{SITE}{path}{NOTE}"' in note,
                f'{lang} missing alternate {locale}')
    require('href="../chapters/01-budget-of-the-universe.html"' in note, f'{lang} return link')
    for text in (chapter, book):
        require(f'href="{base}{NOTE}"' in text, f'{lang} missing Chapter 1 URL')
    topic = 'Тепловая заселённость и статистическая сумма' if ru else 'Thermal population and the partition function'
    require(topic in note and all(topic not in text for text in (app, book, model)), f'{lang} quantum topic placement')
    for text in (app, book):
        caption = 'Рисунок' if ru else 'Figure'
        require(re.search(caption + r'\s+D\.1[:.]', html.unescape(text)), f'{lang} figure number')
        for anchor in ['sec-appendix-d', *IDS, 'd-answers']:
            require(text.count(f' id="{anchor}"') == 1, f'{lang} absent or duplicate {anchor}')
    require('href="../index.html"' in note and 'class="math display"' in note, f'{lang} note content')
    for key in MOVED | {'NISTSP330'}:
        require(note.count(f'id="ref-{key}"') == 1, f'{lang} note reference {key}')
    require('id="ref-NISTSP330"' in refs and 'id="ref-Atkins2010"' in refs, f'{lang} book references')
    for text in (refs, app, book, model):
        for key in MOVED:
            require(f'id="ref-{key}"' not in text, f'{lang} misplaced {key}')
    for number, anchor in enumerate(IDS, 1):
        require(re.search(r'<section id="' + anchor + r'"[^>]*data-number="D\.' + str(number) + '"', app),
                f'{lang} website section number for {anchor}')
        heading = re.search(r'<section id="' + anchor + r'"[^>]*>\s*<h2[^>]*>(.*?)</h2>', book, re.S)
        require(heading and re.sub('<[^>]*>', '', heading[1]).strip().startswith(f'D.{number} '),
                f'{lang} offline section number for {anchor}')

    for dest in re.findall(r'href="([^"]*d-math-without-pain\.html#[^"]+)"', model):
        address, _, anchor = dest.partition('#')
        require(address == base + APP and anchor in IDS, f'{lang} wrong Modeling destination {dest}')
    print(f'{lang} appendix, web note, references and EPUBs OK')


if __name__ == '__main__':
    for language in ('en', 'ru'):
        check(Path(sys.argv[1]), language)
