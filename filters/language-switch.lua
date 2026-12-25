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
  quarto.doc.include_text('in-header', table.concat(head, '\n'))
  quarto.doc.include_text('before-body', ('<a class="language-switch" href="%s" hreflang="%s" lang="%s">%s</a>')
    :format(other, russian and 'en' or 'ru', russian and 'en' or 'ru', russian and 'English' or 'По-русски'))
  return nil
end
