// ebook-press book.typ v0 — Pandoc Typst template (pandoc --pdf-engine=typst --template=style/book.typ)
// 6x9in, EB Garamond, running heads "Title · Volume N", page numbers. One build per volume.
// Variables (via -M / -V or YAML): title, subtitle, author, phase, volume, volumes, toc, lang
#let horizontalrule = align(center, block(above: 0.8em, below: 0.8em, text(fill: luma(110))[⁂]))
#let endnote(num, contents) = contents
#set document(title: "$title$"$if(author)$, author: ($for(author)$"$author$"$sep$, $endfor$)$endif$)
#set text(font: ("EB Garamond", "Crimson Pro", "DejaVu Serif"), size: 10.5pt, lang: "$if(lang)$$lang$$else$en$endif$", fill: luma(10), hyphenate: true)
#set par(justify: true, leading: 0.4em, first-line-indent: 0em, spacing: 0.32em)
#set page(width: 6in, height: 9in, margin: (inside: 0.8in, outside: 0.65in, top: 0.7in, bottom: 0.65in),
  header: context {
    let p = counter(page).get().first()
    if p > 1 {
      set text(size: 8.5pt, fill: luma(90), tracking: 0.06em)
      if calc.even(p) [#smallcaps[$title$]] else { align(right)[#smallcaps[$if(volume)$Volume $volume$$if(volumes)$ of $volumes$$endif$$else$$title$$endif$]] }
      v(-0.4em); line(length: 100%, stroke: 0.3pt + luma(180))
    }
  },
  footer: context { if counter(page).get().first() > 1 { align(center, text(size: 9pt, fill: luma(70), counter(page).display())) } })
#let _pl = state("pl", false)
#show heading: set text(weight: "regular")
#show heading: set par(justify: false)
#show heading.where(level: 1): it => { context if not _pl.get() { pagebreak(weak: true); v(0.5in) }; _pl.update(false); block(below: 1.1em, text(size: 18pt, it.body)) }
#show heading.where(level: 2): it => block(above: 0.9em, below: 0.35em, sticky: true, text(size: 12pt, it.body))
#show heading.where(level: 3): it => block(above: 0.7em, below: 0.25em, sticky: true, text(size: 10.5pt, style: "italic", it.body))
// PART label (F1): build emits `#part-label[PART ONE]` as raw typst right before the chapter heading.
#let part-label(body) = { pagebreak(weak: true); _pl.update(true); v(0.35in); block(below: 0.6em, sticky: true, text(size: 8.5pt, fill: luma(110), upper(body))) }
#show link: set text(fill: luma(40))
#show quote: set text(style: "italic")
#show outline.entry.where(level: 1): set block(above: 0.9em)
// Title page
#page(header: none, footer: none)[
  #v(2.2in)
  #align(center)[
    #text(size: 26pt)[$title$]
    $if(subtitle)$#v(0.6em) #text(size: 12pt, style: "italic", fill: luma(70))[$subtitle$]$endif$
    #v(1.4em) #line(length: 1in, stroke: 0.4pt + luma(140)) #v(1.2em)
    $if(author)$#text(size: 11pt, tracking: 0.08em)[#smallcaps[$for(author)$$author$$sep$, $endfor$]]$endif$
    #v(1fr)
    #text(size: 9pt, fill: luma(90), tracking: 0.1em)[#smallcaps[$if(phase)$$phase$$endif$$if(volume)$ · Volume $volume$$if(volumes)$ of $volumes$$endif$$endif$]]
    #v(0.4in)
  ]
]
#counter(page).update(1)
$if(toc)$
#outline(title: [Contents], depth: $if(toc-depth)$$toc-depth$$else$2$endif$, indent: 1.2em)
#pagebreak(weak: true)
$endif$
$body$
