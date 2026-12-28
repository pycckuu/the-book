-- On the website, link every page to the same page in the other language and tell
-- search engines that the two are translations. PDF and EPUB are left alone.
local SITE = 'https://pycckuu.github.io/the-book/'

function Pandoc(doc)
  if not quarto.doc.is_format('html:js') then return nil end
  local root = quarto.project.directory
  if not root then return nil end
  local page = pandoc.path.make_relative(quarto.doc.input_file, root)
  page = pandoc.path.split_extension(page):gsub('\\', '/') .. '.html'
  local russian = doc.meta.lang and pandoc.utils.stringify(doc.meta.lang) == 'ru'
  local up = select(2, page:gsub('/', ''))                 -- folders between the page and its site
  local other = string.rep('../', russian and up + 1 or up) .. (russian and '' or 'ru/') .. page
  local address = page == 'index.html' and '' or page
  local head = {}
  for _, l in ipairs({{'en', ''}, {'ru', 'ru/'}, {'x-default', ''}}) do
    head[#head + 1] = ('<link rel="alternate" hreflang="%s" href="%s%s%s">'):format(l[1], SITE, l[2], address)
  end
  -- Formulas: fit a wide one to the screen and leave them out of the Tab order. MathJax
  -- speaks no Russian, so there screen readers get MathML and read it themselves.
  -- The three wide ones in the chapters shrink a little; the long ones in the appendices break.
  head[#head + 1] = '<script>window.MathJax = {output: {displayOverflow: "' ..
    (page:match('^chapters/') and 'scale' or 'linebreak') .. '"}, options: {a11y: {inTabOrder: false}' ..
    (russian and ', menuOptions: {settings: {speech: false, braille: false, assistiveMml: true, inTabOrder: false}}' or '') ..
    '}};</script>'
  quarto.doc.include_text('in-header', table.concat(head, '\n'))
  -- The way to the next chapter also stands before the notes, where the text ends.
  quarto.doc.include_text('after-body', [[<script>{
  const pages = document.querySelector('.page-navigation'), notes = document.querySelector('section.footnotes');
  if (pages && notes) notes.before(pages.cloneNode(true));
}</script>]])
  quarto.doc.include_text('before-body', ('<a class="language-switch" href="%s" hreflang="%s" lang="%s">%s</a>')
    :format(other, russian and 'en' or 'ru', russian and 'en' or 'ru', russian and 'English' or 'По-русски'))
  return nil
end
