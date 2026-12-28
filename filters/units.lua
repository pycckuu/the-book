-- Keep a number on the same line as its unit ("28 mM") and "p.", "Fig.", "рис." on the
-- same line as the number that follows.
local NBSP = '\u{a0}'
local units, before = {}, {}
for u in ([[m cm mm km nm µm L mL µL g mg µg kg ng fg eV C-mol s h d min mol mmol µmol nmol pmol M mM µM nM
  J kJ mJ W mW µW V mV K °C °F Pa kPa MPa bar atm Ga Ma ka ppm ppb kb Mb bp % ‰ млн млрд]]):gmatch('%S+') do units[u] = true end
for w in ([[p. pp. Fig. Figs. Table Tables Eq. Eqs. Chapter Appendix с. рис. табл. гл. ур. Рис. Табл.
  рисунок рисунке рисунка таблица таблице таблицы глава главе главы главу Рисунок Таблица Глава]]):gmatch('%S+') do before[w] = true end

function Inlines(list)
  for i = 2, #list - 1 do
    local left, right = list[i - 1], list[i + 1]
    if list[i].t == 'Space' and right.t == 'Str' then
      local number = left.t == 'Math' or left.t == 'Str' and left.text:match('%d$')
      local unit = right.text
      for _, tail in ipairs({'[/,.;:%)?!].*$', '·.*$', '».*$', '²$', '³$', '¹$', '⁻$'}) do unit = unit:gsub(tail, '') end
      local word = left.t == 'Str' and left.text:gsub('^%(', ''):gsub('^«', '')
      if number and units[unit] or before[word] and right.text:match('^%d') then
        list[i] = pandoc.Str(NBSP)
      end
    end
  end
  return list
end
