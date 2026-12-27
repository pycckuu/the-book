# Two-volume releases

Each release contains two volumes per language, each in PDF and EPUB:

| Volume | English basename | Russian basename | Contents |
| --- | --- | --- | --- |
| Book | `the-invisible-architects` | `the-invisible-architects-ru` | Chapters 1-10, Epilogue, Appendices A-E |
| Modeling | `modeling-en` | `modeling-ru` | Four modules, an optional station comparison, a final assignment, worked answers, graph examples and teaching notes |

The eight documents and their SHA256 values appear in `translation-assets.json`. The [spreadsheets](courses/tables/) and the tables of the [final assignment](courses/final-assignment/) and of [its model](courses/modeling-guide/feed-pause/) are site resources. For offline work use these folders from the matching release source archive. The models, full data, curricula, verification records and pilot plans remain in the repository. Local module and guide builds are previews.

## Build

Start in a clean checkout. Keep the site in a new directory while rendering the English Book.

```sh
# Preserve the site while rendering the two English documents.
test ! -e _book_site || exit 1
quarto render --to html
cp -R _book _book_site
for fmt in pdf epub
do
  quarto render --to "$fmt"
  cp "_book/the-invisible-architects.$fmt" _book_site/
done
python3 scripts/build-release-translations.py --output _book_site
```

Add the English web pages after rendering the Book: the note on energy levels and `workbook.html`, which lists the workbook files and the answers to the chapter problems. The Russian site builder stages the translated chapters under `ru/` and adds the same two pages in Russian. They appear only on the sites. Check the completed tree, including downloads, before publishing.

```sh
python3 scripts/build-web-pages.py --lang en --output _book_site
python3 scripts/build-site-ru.py --output _book_site/ru
python3 scripts/check-appendix-d.py _book_site
python3 scripts/check-site.py _book_site
```

The covers, preview images and icon come from `sources/figures/fig_cover.py`.

The release helper expects the English Book PDF and EPUB already in the output folder. It adds the Russian Book and both Modeling volumes, and rejects missing or unexpected PDF/EPUB assets. Every volume is rendered from the selected checkout, with native Quarto contents, page numbers, links and EPUB navigation. No PDF concatenation or numerical model execution is involved.

For one volume:

```sh
python3 translations/ru/build-chapters.py --output /tmp/book-ru
python3 scripts/build-modeling.py --lang en --output /tmp/modeling-en
python3 scripts/build-modeling.py --lang ru --output /tmp/modeling-ru
python3 scripts/check_workbook.py
python3 scripts/test_release_translations.py
node --test scripts/test_interactive.cjs
```

Use `--to pdf` or `--to epub` to render one format. Choose new output directories outside the repository. Quarto, XeLaTeX, PT Serif/PT Sans and `hyphen-russian` are required; workflows install them and rebuild the XeLaTeX format.

## CI and publication

Pull requests build the site and all eight document files without deploying or creating a release. A merge to main uses the same build, then deploys Pages and publishes the versioned release. The `downloads` artifact contains the same eight files and checksum manifest.

The manual rebuild workflow uses sources and build helpers from the selected tag. Older tags without the two-volume helper fail explicitly instead of mixing new sources into a historical release. Existing releases are not rewritten automatically.

The main workflow tags the version before rendering. A tag alone does not prove successful publication: inspect the build, deployment and release results. Source or packaging acceptance does not establish learner performance, field validity or completion of the unexecuted pilot protocols.
