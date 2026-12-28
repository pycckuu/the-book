-- Print each source note once per chapter, number adjacent marks as "15,16", and
-- leave out "(Author Year)" after a note that already names the work.
-- Works dropped from a note stay cited, so they still appear in the References.
local words = {
  en = {see = 'See note', page = 'p.'},
  ru = {see = 'См. примечание', page = 'с.'}
}

local website = FORMAT:match('html') and not FORMAT:match('epub')

local function squeeze(text)
  return (pandoc.text.lower(text):gsub('[%s%p]', ''))
end

local function words_of(note)
  return pandoc.utils.stringify(pandoc.Div(note.content))
end

-- Two notes are the same when their words and their link addresses agree.
local function note_key(note)
  local key = words_of(note)
  note:walk({Link = function(link) key = key .. '|' .. link.target end})
  return key
end

local function plain(value)
  return value and pandoc.utils.stringify(value) or ''
end

-- Title, DOI, first author and year of all cited works, to compare with a note's text.
local function works(doc)
  local found, shared = {}, {}
  for _, ref in ipairs(pandoc.utils.references(doc)) do
    local people = ref.author or ref.editor or {}
    local family = people[1] and squeeze(plain(people[1].family or people[1].literal)) or ''
    local issued = ref.issued and ref.issued['date-parts']
    local year = issued and issued[1] and plain(issued[1][1]):match('%d%d%d%d') or nil
    local title, doi = squeeze(plain(ref.title)), squeeze(plain(ref.doi or ref.DOI))
    local pair = family ~= '' and year and family .. '|' .. year or nil
    found[ref.id] = {title = title, doi = doi, family = family, year = year, pair = pair}
    if pair then shared[pair] = (shared[pair] or 0) + 1 end
  end
  -- "Hamilton 1964" fits two works: the label stays unless the note cites them both.
  for _, work in pairs(found) do work.namesakes = work.pair and shared[work.pair] end
  return found
end

local function without_repeated_labels(note, known, dropped)
  -- Compare with the note's own words, not with the label being tested.
  local text, links = squeeze(words_of(note:walk({Cite = function() return {} end}))), ''
  note:walk({Link = function(link) links = links .. squeeze(link.target) end})
  local here = {}
  note:walk({Cite = function(cite)
    for _, citation in ipairs(cite.citations) do
      local pair = known[citation.id] and known[citation.id].pair
      if pair then here[pair] = (here[pair] or 0) + 1 end
    end
  end})
  local function spelled_out(id)
    local work = known[id]
    if not work then return false end
    return (work.title ~= '' and text:find(work.title, 1, true) ~= nil)
      or (work.doi ~= '' and (links .. text):find(work.doi, 1, true) ~= nil)
      or (work.pair ~= nil and here[work.pair] == work.namesakes and text:find(work.family, 1, true) ~= nil and text:find(work.year, 1, true) ~= nil)
  end
  return note:walk({
    Inlines = function(inlines)
      local kept = pandoc.Inlines({})
      for _, item in ipairs(inlines) do
        local gone, removed = false, pandoc.List({})
        if item.t == 'Cite' then
          local citations = pandoc.List({})
          for _, citation in ipairs(item.citations) do
            if citation.mode == 'NormalCitation' and #citation.prefix == 0
                and #citation.suffix == 0 and spelled_out(citation.id) then
              dropped[citation.id] = true
              removed:insert(citation.id)
            else
              citations:insert(citation)
            end
          end
          gone = #citations == 0
          if not gone and #citations < #item.citations then
            item = pandoc.Cite(item.content, citations)
          end
        end
        if gone then
          if #kept > 0 and kept[#kept].t == 'Space' then kept:remove(#kept) end
        else
          kept:insert(item)
        end
        if website and #removed > 0 then
          -- Quarto collects a website's References from these spans, not from nocite.
          kept:insert(pandoc.RawInline('html', '<span class="citation" data-cites="' ..
            table.concat(removed, ' ') .. '"></span>'))
        end
      end
      return kept
    end
  })
end

function Pandoc(doc)
  local lang = pandoc.utils.stringify(doc.meta.lang or 'en'):sub(1, 2)
  local say = words[lang] or words.en
  local latex = FORMAT:match('latex')
  local html = FORMAT:match('html') or FORMAT:match('epub')
  if not (latex or html) then return nil end
  if website and quarto then  -- The arrow of a note leads back to the mark that was used, not to the first.
    quarto.doc.include_text('after-body', [[<script>
document.querySelectorAll('a.footnote-ref').forEach((mark, i) => {
  mark.id ||= 'repeat-' + i;
  mark.addEventListener('click', () => {
    const back = document.getElementById(mark.hash.slice(1))?.querySelector('a.footnote-back');
    if (back) back.hash = mark.id;
  });
});
</script>]])
  end

  local known, dropped = works(doc), {}
  doc.blocks = doc.blocks:walk({
    Note = function(note) return without_repeated_labels(note, known, dropped) end
  })
  local silent = pandoc.List({})
  for id in pairs(dropped) do silent:insert(id) end
  if #silent > 0 then
    silent:sort()
    local cites = pandoc.Inlines({})
    for _, id in ipairs(silent) do
      cites:insert(pandoc.Cite({pandoc.Str('@' .. id)}, {pandoc.Citation(id, 'AuthorInText')}))
      cites:insert(pandoc.Space())
    end
    if pandoc.utils.type(doc.meta.nocite) == 'Inlines' then cites:extend(doc.meta.nocite) end
    doc.meta.nocite = pandoc.MetaInlines(cites)
  end

  -- Adjacent marks otherwise read as one number.
  doc.blocks = doc.blocks:walk({
    Inlines = function(inlines)
      local out = pandoc.Inlines({})
      for index, item in ipairs(inlines) do
        out:insert(item)
        if item.t == 'Note' and inlines[index + 1] and inlines[index + 1].t == 'Note' then
          out:insert(pandoc.Superscript(','))
        end
      end
      return out
    end
  })

  -- One PDF or EPUB source holds all chapters; a level 1 heading starts the next.
  local chapter, uses = 0, {}
  doc.blocks:walk({
    traverse = 'topdown',
    Header = function(head) if head.level == 1 then chapter = chapter + 1 end end,
    Note = function(note)
      local key = chapter .. '|' .. note_key(note)
      uses[key] = (uses[key] or 0) + 1
      return nil, false
    end
  })
  chapter = 0
  local serial, number, last, first, repeats = 0, 0, nil, {}, 0
  doc.blocks = doc.blocks:walk({
    traverse = 'topdown',
    Header = function(head)
      if head.level == 1 then chapter = chapter + 1; number = 0 end
      last = nil  -- A bare repeated mark is clear only close to its note.
    end,
    Para = function() last = nil end,  -- The note may be on another page by now.
    Plain = function() last = nil end,  -- Items of a tight list, too.
    Note = function(note)
      local key = chapter .. '|' .. note_key(note)
      if not first[key] then
        number = number + 1
        serial = serial + 1
        first[key] = {number = number, label = 'booknote-' .. serial}
        last = key
        if latex and uses[key] > 1 then
          note.content[1].content:insert(1, pandoc.RawInline('latex', '\\label{' .. first[key].label .. '}'))
          return note, false
        end
        if html and not website then  -- EPUB: a way back to the text, as on the website.
          local blocks = note.content
          if blocks[#blocks].t ~= 'Para' and blocks[#blocks].t ~= 'Plain' then blocks:insert(pandoc.Para({})) end
          for n = 1, uses[key] do
            blocks[#blocks].content:extend({pandoc.Space(), pandoc.RawInline('html', ('<a href="#fnref%d%s" role="doc-backlink">↩︎%s</a>')
              :format(number, n > 1 and '-' .. n or '', n > 1 and '<sup>' .. n .. '</sup>' or ''))})
          end
          return note, false
        end
        return nil, false
      end
      local target = first[key]
      if website then
        return pandoc.RawInline('html', '<a href="#fn' .. target.number ..
          '" class="footnote-ref" role="doc-noteref"><sup>' .. target.number .. '</sup></a>'), false
      elseif html then  -- EPUB readers open notes in place and raise the mark by style.
        target.count = (target.count or 1) + 1
        return pandoc.RawInline('html', ('<a id="fnref%d-%d" href="#fn%d" class="footnote-ref" epub:type="noteref" role="doc-noteref">%d</a>')
          :format(target.number, target.count, target.number, target.number)), false
      end
      if last == key then
        return pandoc.RawInline('latex', '\\textsuperscript{\\ref{' .. target.label .. '}}'), false
      end
      last = key
      repeats = repeats + 1
      local here = 'repeatnote-' .. repeats  -- No page number when the note is on this page.
      return pandoc.Note({pandoc.Para({pandoc.RawInline('latex', say.see .. '~\\ref{' .. target.label ..
        '}\\ifnum\\getpagerefnumber{' .. target.label .. '}=\\getpagerefnumber{' .. here .. '}\\else, ' .. say.page ..
        '~\\pageref{' .. target.label .. '}\\fi.\\label{' .. here .. '}')})}), false
    end
  })
  return doc
end
