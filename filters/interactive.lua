-- Attach the Chapter 8 models to the web pages that hold them.
-- PDF and EPUB never see these blocks: the chapters mark them as website only.
local missing = {
  en = 'The model needs JavaScript. The figure above shows the chapter\'s own result.',
  ru = 'Для модели нужен JavaScript. Результат из главы показан на рисунке выше.'
}
local lang = 'en'

local function attach(div)
  local name = div.attributes.model
  if not name or not quarto.doc.is_format('html:js') then return nil end
  quarto.doc.add_html_dependency({
    name = 'chapter8-models', version = '1',
    scripts = {{path = '../sources/interactive/ch8-models.js', afterBody = true},
               {path = '../sources/interactive/ch8-view.js', afterBody = true}},
    stylesheets = {'../sources/interactive/ch8-models.css'}
  })
  return pandoc.RawBlock('html', ('<div id="model-%s" data-model="%s"><noscript><p>%s</p></noscript></div>')
    :format(name, name, missing[lang]))
end

return {
  {Meta = function(meta) if meta.lang and pandoc.utils.stringify(meta.lang) == 'ru' then lang = 'ru' end end},
  {Div = attach}
}
