-- Layout only: let long companion filenames and automatically sized tables wrap.
function Code(code)
  if FORMAT:match('latex') and code.text:match('^[%w_./-]+%.[%w]+$') then
    return pandoc.RawInline('latex', '\\nolinkurl{' .. code.text .. '}')
  end
end

function Table(tbl)
  if not FORMAT:match('latex') then return nil end
  local text = pandoc.utils.stringify(tbl.head)
  local function has(a, b)
    return text:find(a, 1, true) or text:find(b, 1, true)
  end
  local widths
  if #tbl.colspecs == 3 and has('Components', 'За что') then
    widths = {0.24, 0.62, 0.14}
  elseif #tbl.colspecs == 5 and has('Session', 'В классе') then
    widths = {0.2, 0.14, 0.3, 0.14, 0.22}
  elseif #tbl.colspecs == 3 and has('Planned minutes', 'Плановое время') then
    widths = {0.33, 0.2, 0.47}
  end
  if widths then
    local specs = tbl.colspecs
    for i, spec in ipairs(specs) do spec[2] = widths[i] end
    tbl.colspecs = specs
  end
  -- A short table stays on one page. Wrapped rows count twice.
  local rows = #tbl.head.rows
  for _, body in ipairs(tbl.bodies) do rows = rows + #body.body end
  if widths then rows = rows * 2 end
  if rows > 16 then return tbl end
  return {pandoc.RawBlock('latex', '\\par\\penalty0\\relax\\ifdim\\dimexpr\\pagegoal-\\pagetotal\\relax<' ..
    (rows + 4) .. '\\baselineskip\\newpage\\fi'), tbl}
end

-- "(10 points)" in a heading is never split between two lines.
function Header(head)
  if not FORMAT:match('latex') then return nil end
  local words = head.content
  for i = 2, #words - 1 do
    local after = words[i + 1].text
    if words[i].t == 'Space' and (after == 'points)' or after == 'баллов)') then
      words[i] = pandoc.Str('\u{a0}')
    end
  end
  return head
end

-- Long balances whose comma-separated parts need one row each in PDF.
local split_balances = {'\\Xi_+=', '\\frac{dM}{dt}=', 'M^{n+1}-M^n=', '(u-D_Lr_-)a+'}

function Math(math)
  if not FORMAT:match('latex') or math.mathtype ~= 'DisplayMath' then return nil end
  local text = math.text:gsub('^%s+', ''):gsub('%s+$', '')
  for _, start in ipairs(split_balances) do
    if text:sub(1, #start) == start then
      text = text:gsub(',%s*\\qquad%s*', ',\\\\\n'):gsub(',%s*\\quad%s*', ',\\\\\n')
      math.text = '\\begin{gathered}\n' .. text .. '\n\\end{gathered}'
      return math
    end
  end
end

-- A bold label such as "O2-Q01" stays on the page of the equation it names.
function Blocks(blocks)
  if not FORMAT:match('latex') then return nil end
  local result = pandoc.List()
  for i, block in ipairs(blocks) do
    result:insert(block)
    local next_block = blocks[i + 1]
    if block.t == 'Para' and #block.content == 1 and block.content[1].t == 'Strong'
      and next_block and next_block.t == 'Para' and next_block.content[1].t == 'Math' then
      result:insert(pandoc.RawBlock('latex', '\\nopagebreak'))
    end
  end
  return result
end
