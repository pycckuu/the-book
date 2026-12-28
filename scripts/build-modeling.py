"""Build the bilingual workbook or one local preview without executing models."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

from russian_citations import write_style


SITE = 'https://pycckuu.github.io/the-book/'
SOURCE = 'https://github.com/pycckuu/the-book/'


def link_files(repo, name, text, readings):
    """Give readers working links: a jump to a reading in this volume, a web address for other files."""
    def link(match):
        label, target = match[1], match[2]
        file, _, place = target.partition('#')
        if not file or re.match(r'[a-zA-Z][\w+.-]*:', target):
            return match[0]
        path = ((repo / name).parent / file).resolve()
        if not path.is_relative_to(repo) or not path.exists():
            raise ValueError(f'{name}: missing link {target}')
        path = path.relative_to(repo)
        if str(path) in readings:
            place = place or f'reading-{readings.index(str(path))}'
            return f'{match[0]}{{reading="{place}"}}'
        feed_table = path.parent == Path('courses/modeling-guide/feed-pause') and path.suffix == '.csv'
        if path.suffix in ('.html', '.xlsx') or feed_table:
            return f'[{label}]({SITE}{path})'
        return f'[{label}]({SOURCE}{"tree" if (repo / path).is_dir() else "blob"}/main/{path})'
    return re.sub(r'(?<!!)\[([^\[\]]+)\]\(([^()\s]+)\)(?!\{)', link, text)


MODULES = ('oxygen-diffusion', 'advection-dispersion', 'saturation-kinetics', 'energy-constraints')


PREFIXES = ('O2', 'AD', 'SK', 'ENERGY')


def prepare(repo, stage, lang, focus=None, quarto='quarto'):
    """Select the text explicitly. Keep exercises and keys in separate parts."""
    def copy(name):
        target = stage / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(repo / name, target)

    ru = lang == 'ru'
    references = 'translations/ru/references.md' if ru else 'references.md'
    filters = ['translations/ru/chapter-callouts.lua', 'filters/companion-links.lua',
               'filters/modeling-layout.lua', 'filters/notes.lua', 'filters/delayed-footnotes.lua',
               'filters/figure-alt.lua', 'filters/units.lua']
    for name in ['sources/bibliograph.bib', references] + filters:
        copy(name)
    packets, answers, tables = [], [], []
    for module, packet, key, table in [
            (MODULES[0], f'student-packet-{lang}.md', f'instructor-packet-{lang}.md', 'oxygen'),
            (MODULES[1], f'student-packet-{lang}.qmd', f'worked-answers-{lang}.qmd', 'pulse'),
            (MODULES[2], 'student-packet.md', 'OPEN-worked-answers.md', 'saturation'),
            (MODULES[3], 'student-packet.md', 'OPEN-worked-answers.md', 'energy')]:
        if focus and focus != module:
            continue
        base = f'courses/{module}/{lang}/'
        packets.append(base + packet)
        answers.append(base + key)
        tables.append(f'courses/tables/{table}.xlsx')
        if module == MODULES[0]:
            base = 'courses/oxygen-diffusion/optional-observed-data/data-comparison-'
            suffix = '-ru.md' if ru else '.md'
            packets.append(base + 'task' + suffix)
            answers.append(base + 'solutions' + suffix)
    if not focus:
        final = 'courses/final-assignment/'
        packets.append(f'{final}assignment-{lang}.md')
        answers.append(f'courses/modeling-guide/modeling-guide-{lang}.md')
        answers.append(f'{final}answer-{lang}.md')
        answers.append(f'courses/chapter-problems/answers-{lang}.md')
        for image in (repo / 'courses/modeling-guide/figures' / lang).glob('*.png'):
            copy(image.relative_to(repo))
        tables.extend('courses/modeling-guide/feed-pause/' + name
                      for name in ('summary.csv', 'outlet-and-cells.csv'))
        tables.extend(final + name for name in ('water.csv', 'cells.csv', 'record.csv'))
        tables.extend(f'courses/tables/{name}.xlsx' for name in ('first-bottle', 'problems'))
    start = f'courses/start-{lang}.md'
    teacher = f'courses/teacher-{lang}.md'
    sections = [('Задания' if ru else 'Exercises', packets),
                ('Решения' if ru else 'Worked answers', answers),
                ('Преподавателю' if ru else 'Teaching notes',
                 [teacher] + ([] if focus else [f'{final}rubric-{lang}.md']))]
    readings = [p for _, paths in sections for p in paths]
    for name in readings + tables:
        copy(name)
    (stage / 'index.md').write_text((repo / start).read_text(encoding='utf-8'), encoding='utf-8')
    seen_ids = set()
    for index, name in enumerate(readings):
        path = stage / name
        text = path.read_text(encoding='utf-8')  # A missing reading must fail the whole volume.
        # Move each document title into the book heading hierarchy, preserving its body.
        title = re.search(r'^title: ["\']?(.+?)["\']?$', text, re.MULTILINE)
        if title:
            body = re.sub(r'\A---\n.*?\n---\n\s*', '', text, count=1, flags=re.DOTALL)
            if not re.match(r'# ', body):
                body = '# ' + title[1] + '\n\n' + body
            text = body
        text = link_files(repo, name, text, readings)
        if focus and name == teacher:
            # Keep only this module's timing and rubric in a preview.
            intro, *rubrics = re.split(r'^## ', text, flags=re.M)
            index_in_course = MODULES.index(focus)
            prefix = PREFIXES[index_in_course]
            intro = re.sub(r'^\| (O2|AD|SK|ENERGY) \|.*\n',
                           lambda m: m[0] if m[1] == prefix else '', intro, flags=re.M)
            text = intro + '## ' + rubrics[index_in_course]
        text = re.sub(r'\A(# [^\n{]+?) *\n', rf'\1 {{#reading-{index}}}\n', text, count=1)
        # Each source retains its own note definitions when combined with overlapping readings.
        text = re.sub(r'\[\^([^\]]+)\]', lambda m: f'[^volume-{index}-{m[1]}]', text)
        for anchor in re.findall(r'\{#([\w-]+)', text):
            if anchor in seen_ids:
                renamed = f'volume-{index}-{anchor}'
                text = re.sub(r'(?<=\{#)' + re.escape(anchor) + r'(?=[}\s])', renamed, text)
                text = text.replace('](#' + anchor + ')', '](#' + renamed + ')')
            else:
                seen_ids.add(anchor)
        path.write_text(text, encoding='utf-8')
    title = 'Modeling' if lang == 'en' else 'Моделирование'
    config = {
        'project': {'type': 'book', 'output-dir': '_book', 'resources': tables},
        'book': {'title': title, 'author': 'Игорь Маркелов' if ru else 'Igor Markelov', 'output-file': f'{focus}-module-{lang}' if focus else f'modeling-{lang}',
                 'chapters': ['index.md'] + [dict(part=t, chapters=p) for t, p in sections] + [references]},
        'execute': {'enabled': False}, 'number-sections': False,
        'filters': filters,
        'bibliography': 'sources/bibliograph.bib',
        'lang': lang, 'format': {'html': {'toc': True}, 'epub': {'toc': True},
        'pdf': {'documentclass': 'scrbook', 'pdf-engine': 'xelatex', 'mainfont': 'PT Serif',
                'sansfont': 'PT Sans', 'toc': True, 'toc-depth': 1,
                # The contents take two pages: a third run sets the page labels right.
                'latex-min-runs': 3, 'classoption': ['oneside', 'open=any', 'numbers=noenddot'], 'fontsize': '11pt', 'papersize': 'b5',
                'geometry': ['left=18mm', 'right=18mm', 'top=23mm', 'bottom=23mm'],
                # Links to files and answers must show, on screen and in print.
                'colorlinks': True, 'urlcolor': 'worklink', 'linkcolor': 'worklink', 'toccolor': 'black',
                'include-in-header': {'text': r'\counterwithout{figure}{chapter}\definecolor{worklink}{HTML}{1D5C8A}\makeatletter\renewcommand{\@pnumwidth}{2.8em}\renewcommand{\@tocrmarg}{3.4em}\makeatother\sloppy\interfootnotelinepenalty=10000\def\UrlBreaks{\do\/\do\-\do\_\do\.}'
                    + '\n' + r'\renewcommand{\chaptermark}[1]{\markboth{' + title + '}{' + title
                    + r'}}\renewcommand{\sectionmark}[1]{}'}}}}
    if ru:
        config.update(write_style(stage, quarto))
    (stage / '_quarto.yml').write_text(json.dumps(config, ensure_ascii=False, indent=2) + '\n')
    return readings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lang', choices=['en', 'ru'], required=True)
    parser.add_argument('--to', choices=['html', 'pdf', 'epub', 'all'], default='all')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--quarto', default='quarto')
    parser.add_argument('--module', choices=MODULES, help='local module preview only')
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    output = args.output.resolve()
    if output.is_relative_to(repo):
        parser.error('Choose a new output directory outside the source repository.')
    output.mkdir(parents=True, exist_ok=False)
    stage = output / 'project'
    prepare(repo, stage, args.lang, args.module, args.quarto)
    if args.module:
        inputs = {str(p.relative_to(stage)): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in sorted(stage.rglob('*')) if p.is_file()}
        (output / 'inputs.json').write_text(json.dumps(inputs, indent=2) + '\n')
    for fmt in ['html', 'pdf', 'epub'] if args.to == 'all' else [args.to]:
        command = [args.quarto, 'render', '--to', fmt]
        if fmt == 'pdf':
            command += ['-M', 'latex-auto-install:false']
        log_path = output / f'{fmt}.log'
        try:
            with log_path.open('w') as log:
                subprocess.run(command, cwd=stage, stdout=log, stderr=subprocess.STDOUT, check=True)
        except subprocess.CalledProcessError:
            print(log_path.read_text(encoding='utf-8', errors='replace')[-16000:], flush=True)
            raise
        shutil.copytree(stage / '_book', output / fmt)
        print(f'{args.lang} modeling {fmt}: built', flush=True)


if __name__ == '__main__':
    main()
