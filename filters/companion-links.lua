-- Keep companion-file links clickable in HTML. PDF and EPUB readers use the
-- named files supplied with the source bundle, rather than missing local URIs.
function Link(link)
  if not (FORMAT:match('latex') or FORMAT:match('epub')) then return nil end
  -- The Modeling build names the reading when it is part of the same volume.
  if link.attributes.reading then
    link.target = '#' .. link.attributes.reading
    link.attributes.reading = nil
    return link
  end
  local target = link.target
  if target:match('^%a[%w+.-]*:') or target:match('^#') then return nil end
  local path = target:gsub('[?#].*$', '')
  -- The book's own appendices are in the same PDF or EPUB: jump there.
  local letter = path:match('^%.%./appendices/(%a)%-[%w-]+%.md$')
  if letter then link.target = '#sec-appendix-' .. letter; return link end
  local extension = path:match('%.([%w]+)$')
  if not ({md=true,qmd=true,csv=true,json=true,tsv=true,py=true,zip=true,html=true})[extension] then return nil end
  local name = path:match('[^/]+$') or path
  if pandoc.utils.stringify(link.content) == name then return pandoc.Code(name) end
  local content = link.content
  content:insert(pandoc.Str(' ('))
  content:insert(pandoc.Code(name))
  content:insert(pandoc.Str(')'))
  return pandoc.Span(content)
end

-- In print, a chapter problem starts a new page unless all of it fits on this one.
-- The estimate counts lines of text up to the next heading.
local function need(lines)
  return pandoc.RawBlock('latex', '\\par\\penalty0\\relax\\ifdim\\dimexpr\\pagegoal-\\pagetotal\\relax<' ..
    lines .. '\\baselineskip\\newpage\\fi')
end

local function lines_from(blocks, first)
  local lines = 4  -- heading and the note that names the source
  for i = first + 1, #blocks do
    local block = blocks[i]
    if block.t == 'Header' then break end
    if block.t == 'Table' then
      lines = lines + 4
      for _, body in ipairs(block.bodies) do lines = lines + #body.body end
    elseif block.t == 'Para' then
      lines = lines + 0.5 + math.ceil(pandoc.text.len(pandoc.utils.stringify(block)) / 60)
    end
  end
  return lines
end

function Pandoc(doc)
  if not FORMAT:match('latex') then return nil end
  return doc:walk({traverse = 'topdown', Blocks = function(blocks)
    local result = pandoc.List()
    for i, block in ipairs(blocks) do
      if block.t == 'Header' and block.identifier:match('^book%-problem%-') then
        result:insert(need(lines_from(blocks, i)))
      end
      result:insert(block)
    end
    return result
  end})
end
