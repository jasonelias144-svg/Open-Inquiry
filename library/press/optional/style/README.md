# style/ — ebook-press style kit v0 (🪴)

- `book.css`: one stylesheet for the EPUB and the per-chapter HTML. Serif stack, 33em measure, 1.5 line-height, greys only. Includes TOC, `::: index`, `::: companion` and `nav.chapter-nav`.
- `book.typ`: Pandoc Typst template for the PDF. 6x9in, EB Garamond, title page, running heads (even pages: title, odd pages: "Volume N of M"), page numbers. **One build per volume.**

Requires: pandoc ≥ 3.1.2 (tested 3.1.11.1), typst (tested 0.15.1, `/usr/local/bin/typst`), font EB Garamond (falls back to Crimson Pro or DejaVu Serif).

## Metadata (from book.json → YAML or -M)
`title`, `subtitle`, `author`, `phase`, `lang`; PDF only: `volume`, `volumes` (count).

## Commands
```sh
# EPUB
pandoc book.md --metadata-file=meta.yaml --css=style/book.css --toc --toc-depth=2 \
  --split-level=1 --epub-cover-image=cover/out/cover.png -o out/book.epub
java -jar /usr/bin/epubcheck out/book.epub   # Debian's /usr/bin/epubcheck wrapper is a jar; run it via java

# Per-chapter HTML (link the css relative to the output page)
pandoc chapters/ch-001.md --metadata-file=meta.yaml -s --css=../style/book.css -o out/html/ch-001.html

# PDF, one per volume (concatenate only that volume's chapter files)
pandoc chapters/ch-001.md ... chapters/ch-010.md --metadata-file=meta.yaml \
  --pdf-engine=typst --template=style/book.typ --toc -V volume=1 -V volumes=3 -o out/book-vol-1.pdf
```
Index: wrap the list in `::: index` … `:::`. Companion: `::: companion` with `::: summary` blocks. Headings keep their `{#ch-001-s02}` ids, which become the anchors in all three formats.

Use the synthetic Paper Boats fixture from the public guide.

## PART labels (QC F1)
A paragraph holding only `[PART …]{.part-label}` becomes a small grey letterspaced label above its chapter heading, sharing that heading's page. Every pandoc call (EPUB, HTML, Typst/PDF) must pass `--lua-filter=style/part-label.lua`; without it the label prints as plain text.
