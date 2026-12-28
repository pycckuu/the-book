-- Give every figure a short text for screen readers: the first sentence of its caption
-- after the kind of figure ("Data.", "Calculated.", "Schematic."). The caption keeps the rest.
if not (FORMAT:match('html') or FORMAT:match('epub')) then return {} end

local function describe(content, caption)
  local text = pandoc.utils.stringify(caption):gsub('[ \t\r\n]+', ' ')
  text = text:match('^[^ %.]+%. (.+)$') or text
  text = text:match('^(.-[%.%?!]) ') or text
  if text == '' then return content end
  return content:walk({Image = function(image)
    if not image.attributes.alt then image.attributes.alt = text end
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
