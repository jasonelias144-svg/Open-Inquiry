-- EPUB only (pipeline): --split-level=1 would leave a `[PART …]{.part-label}` paragraph that sits just above a
-- chapter heading at the END of the previous chapter file. So for EPUB we move it to right after its h1 here;
-- build.py then swaps it back above the h1 inside each chapter XHTML (fix_epub_part_labels).
-- Runs BEFORE style/part-label.lua, which renders the label. No-op for HTML and Typst.
local function is_label(b)
  return b.t == "Para" and #b.content == 1 and b.content[1].t == "Span" and b.content[1].classes:includes("part-label")
end
function Pandoc(doc)
  if not FORMAT:match("epub") then return nil end
  local out, pending = pandoc.Blocks{}, nil
  for _, b in ipairs(doc.blocks) do
    if is_label(b) then pending = b
    elseif pending and b.t == "Header" and b.level == 1 then out:insert(b); out:insert(pending); pending = nil
    else if pending then out:insert(pending); pending = nil end; out:insert(b) end
  end
  if pending then out:insert(pending) end
  doc.blocks = out; return doc
end
