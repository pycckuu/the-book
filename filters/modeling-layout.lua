-- Layout only: let long companion filenames and automatically sized tables wrap.
function Code(code)
  if FORMAT:match('latex') and code.text:match('^[%w_./-]+%.[%w]+$') then
    return pandoc.RawInline('latex', '\\nolinkurl{' .. code.text .. '}')
  end
end

function Table(tbl)
  if not FORMAT:match('latex') then return nil end
  -- This syllabus table otherwise becomes three unwrapped natural-width columns.
  if #tbl.colspecs == 3 and pandoc.utils.stringify(tbl):find('Planned minutes', 1, true) then
    local specs = tbl.colspecs
    local widths = {0.33, 0.20, 0.47}
    for index, spec in ipairs(specs) do spec[2] = widths[index] end
    tbl.colspecs = specs
    return tbl
  end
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
