"""Citation style of the Russian editions.

It is the default Chicago style of Pandoc. Only the year loses its " г." and lists
of authors keep "et al." and "and", because almost all sources are in English.
"""
import subprocess

STYLE = 'russian-citations.csl'
LOCALE = '''
  <locale xml:lang="ru">
    <date form="text">
      <date-part name="day" suffix="."/>
      <date-part name="month" form="numeric-leading-zeros" suffix="."/>
      <date-part name="year"/>
    </date>
    <terms>
      <term name="et-al">et al.</term>
      <term name="and">and</term>
      <term name="page-range-delimiter">-</term>
    </terms>
  </locale>'''


def write_style(stage, quarto='quarto'):
    """Write the style into a build folder and return the setting that uses it."""
    style = subprocess.run([quarto, 'pandoc', '--print-default-data-file', 'default.csl'],
                           check=True, capture_output=True, text=True, encoding='utf-8').stdout
    head, info, rest = style.partition('</info>')
    if not info:
        raise SystemExit('The default citation style has an unknown form.')
    (stage / STYLE).write_text(head + info + LOCALE + rest, encoding='utf-8')
    return {'csl': STYLE}
