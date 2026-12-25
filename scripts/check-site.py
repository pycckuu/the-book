"""Fail when a page of the finished website points to a missing file or place.

Checks relative links, images, scripts and anchors, and addresses that name the
public site itself, such as translations and preview images.

    python3 scripts/check-site.py _book
"""
import html
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

SITE = 'https://pycckuu.github.io/the-book/'


def check(root):
    pages = [p for p in root.rglob('*.html') if 'site_libs' not in p.parts]
    text = {p: p.read_text(encoding='utf-8') for p in pages}
    places = {p: set(re.findall(r'\sid="([^"]+)"', t)) for p, t in text.items()}
    missing, count = {}, 0
    for page, source in text.items():
        source = re.sub(r'(<script\b[^>]*>).*?</script>', r'\1', source, flags=re.DOTALL)
        for kind, link in re.findall(r'\s(href|src|content)="([^"]+)"', source):
            link = html.unescape(link)
            if link.startswith(SITE):
                start, address = root, link[len(SITE):]
            elif kind == 'content' or re.match(r'[a-zA-Z][\w+.-]*:|//', link):
                continue
            else:
                start, address = page.parent, link
            parts = urlsplit(address)
            target = (start / unquote(parts.path)).resolve() if parts.path or link.startswith(SITE) else page
            if target.is_dir():
                target = target / 'index.html'
            count += 1
            if not target.is_relative_to(root) or not target.is_file():
                missing.setdefault(f'missing file: {link}', page)
            elif parts.fragment and target in places and unquote(parts.fragment) not in places[target]:
                missing.setdefault(f'missing place: {link}', page)
    return len(pages), count, missing


def main():
    root = Path(sys.argv[1]).resolve()
    pages, count, missing = check(root)
    for problem, page in sorted(missing.items()):
        print(f'{page.relative_to(root)}: {problem}')
    print(f'{pages} pages, {count} links, {len(missing)} problems.')
    if missing or not pages:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
