-- F1: turn a paragraph holding only [PART ...]{.part-label} into the styled label for each format.
function Para(el)
  if #el.content == 1 and el.content[1].t == "Span" and el.content[1].classes:includes("part-label") then
    local txt = pandoc.utils.stringify(el.content[1])
    if FORMAT:match("typst") then
      return pandoc.RawBlock("typst", "#part-label[" .. txt:gsub("([%[%]#\\])", "\\%1") .. "]")
    elseif FORMAT:match("html") or FORMAT:match("epub") then
      return pandoc.RawBlock("html", '<p class="part-label">' .. txt:gsub("&","&amp;"):gsub("<","&lt;") .. "</p>")
    end
  end
end
