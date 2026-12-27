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

-- In print, a chapter problem keeps its table, source and answer link on one page.
function Pandoc(doc)
  if not FORMAT:match('latex') then return nil end
  local problem = false
  return doc:walk({traverse = 'topdown', Blocks = function(blocks)
    local result = pandoc.List()
    for _, block in ipairs(blocks) do
      if block.t == 'Header' then problem = block.identifier:match('^book%-problem%-') ~= nil end
      if problem and block.t == 'Table' then
        local rows = 7
        for _, body in ipairs(block.bodies) do rows = rows + #body.body end
        result:insert(pandoc.RawBlock('latex', '\\par\\ifdim\\dimexpr\\pagegoal-\\pagetotal\\relax<' ..
          rows .. '\\baselineskip\\newpage\\fi'))
      end
      result:insert(block)
    end
    return result
  end})
end
