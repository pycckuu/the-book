-- Give every figure a short text for screen readers: the first sentence of its caption
-- after the kind of figure ("Data.", "Calculated.", "Schematic."). The caption keeps the rest.
if not (FORMAT:match('html') or FORMAT:match('epub')) then return {} end

local root = quarto.project.directory
local website = FORMAT:match('html') and not FORMAT:match('epub')

local function describe(content, caption)
  local text = pandoc.utils.stringify(caption):gsub('[ \t\r\n]+', ' ')
  text = text:match('^[^ %.]+%. (.+)$') or text
  text = text:match('^(.-[%.%?!]) ') or text
  if text == '' then return content end
  return content:walk({Image = function(image)
    if not image.attributes.alt then image.attributes.alt = text end
    if website then
      image.attributes.loading = 'lazy'
      -- Keep the place free, so that a link to a note below still lands on it.
      local file = image.src:gsub('^/', (root or '') .. '/')
      local ok, size = pcall(function() return pandoc.image.size(select(2, pandoc.mediabag.fetch(file))) end)
      if ok then
        image.attributes.style = ('aspect-ratio: %d / %d; width: %s'):format(size.width, size.height, image.attributes.width or '100%')
        image.attributes.width = nil
      end
    end
    return image
  end})
end

return {{
  FloatRefTarget = function(float)
    float.content = describe(pandoc.Blocks(quarto.utils.as_blocks(float.content)), float.caption_long or {})
    return float
  end,
  Figure = function(figure) return describe(figure, figure.caption.long or {}) end,
}}
