// Default ebook-press Typst template (pandoc --template). Overridden by style/book.typ if present.
#set document(title: "$title$")
#set text(font: ("Libertinus Serif", "DejaVu Serif"), size: 11pt, lang: "$lang$")
#set par(justify: true, leading: 0.7em)
#set page(width: 6in, height: 9in, margin: (x: 0.8in, y: 0.9in))
#set heading(numbering: none)
#show heading.where(level: 1): it => { pagebreak(weak: true); v(2em); text(size: 18pt, it.body); v(1em) }
#show heading.where(level: 2): it => { v(1em); text(size: 13pt, it.body); v(0.4em) }
#page(numbering: none)[
  #v(30%)
  #align(center)[#text(size: 24pt)[$title$] \ #v(0.6em) #text(size: 12pt)[$subtitle$] \ #v(2em) $author$ \ #v(1em) Volume $volume$ of $volumes$ · $phase$]
]
#page(numbering: none)[#outline(title: [Contents $if(volume)$— Volume $volume$$endif$], depth: 2)]
#set page(numbering: "1", footer: context align(center, counter(page).display()))
#counter(page).update(1)
$body$
