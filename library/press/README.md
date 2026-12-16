# ebook-press

Start with the [public guide](PUBLIC-GUIDE.md) for the tested commands, teaching example and optional extensions. The interfaces below describe all hooks.

A `.txt` book goes in. `out/<id>/` comes out with Markdown chapters, an EPUB, HTML chapter pages, PDF volumes made with Typst, AZW3, MOBI, and `book.json`.

## Run
```
python3 pipeline/build.py tests/fixtures/paper-boats.txt        # synthetic full build
python3 pipeline/build.py tests/fixtures/paper-boats.txt --review-only   # heading detection + review only
python3 tests/run.py                                            # unit tests
```
Options: `--version X.Y.Z`, `--override FILE`, `--rules rules.json`, `--vol-pages 400`, `--strict` (exit 2 on anomalies without override), `--skip pdf,calibre,epubcheck,companion`, `--base-url URL` (canonical site host; see below).

Tools: python3 (stdlib only), pandoc ≥3.1, typst, calibre (`ebook-convert`), epubcheck (run as `java -Xss256m -jar /usr/share/java/epubcheck.jar`; the bigger stack is needed for the 5,600-entry nav). LaTeX is not used.

## Book config
The book config is `source/<stem>.yml` and holds flat `key: value` lines: `title, subtitle, author, phase, language, version, id`. Any field that's missing falls back to a default. `title` and `subtitle` default to the first non-blank lines of the .txt. `author` defaults to `[Author placeholder]`, `phase` to `Phase 1` and `version` to `0.1.0`. `id` defaults to a slug of the title with any leading article dropped (`living-codex`).

## Heading detection + review step
The rules are in `DEFAULT_RULES` in `pipeline/split.py`, and a `--rules` JSON file can override them. These patterns count as chapter headings:
- `Chapter N` or `CHAPTER IV` (if the title isn't on the same line, the next non-blank line is used);
- `IV. Title` (a roman numeral with the title on the same line);
- `# Title`;
- optionally, ALL-CAPS lines (`allcaps_headings`).

Sections are matched with `N.M Title`, and the section id is built from M, so `3.4` → `ch-003-s04`. `⸻` separators are skipped. `PART …` lines become `[PART …]{.part-label}` just above the next chapter heading (style/part-label.lua renders it; pipeline/part-section.lua keeps it inside its EPUB chapter). Headings render as `Chapter N · Title` and `N.M Title`; ids are unchanged. One command also runs companion/ (index, companion, index-vol-N.typ, html/book-index.html) before the PDF volumes and ends with companion/check_links.py; `--skip companion` turns that off.

Every build writes `out/<id>/headings-review.md`. It lists every chapter and section with its source line number, plus anomalies: numbering gaps, duplicate titles, very short chapters (<150 words) and very long ones (>5× the median). To correct the detection, add `headings.override.json` next to the .txt:
`{"chapters": [{"line": 9, "title": "optional"}]}`. Those lines then become the exact chapter starts, and detection is skipped.

## Book rules (opt-in)
A book can carry its own rules in `source/<stem>.rules.json` (picked up automatically; `--rules FILE` overrides). The keys merge over `DEFAULT_RULES`, and every new key below is off by default, so books without a rules file build exactly as before.

| Key | Effect |
| --- | --- |
| `chapter_patterns` | Replace the heading patterns. Named groups: `num` (digits → `Chapter N · Title`), `label` (e.g. `APPENDIX A` → `Appendix A · Title`), `title`. With no `title` group, the next non-blank line is the title. |
| `unnumbered_units` | A match with neither `num` nor `label` (e.g. `INTRODUCTION`) renders as `# Title`, without an order number. |
| `part_units` | A `PART …` line starts its own unnumbered unit, so a part's introduction stays with it instead of ending the previous chapter. `PART XII` followed by its title on the next line is joined. No separate part label is added. |
| `tex_math` | `\[` / `\]` lines and `\( … \)` spans become Pandoc math (`$$ … $$`, `$ … $`) and are not backslash-escaped; `{\rm X}` becomes `{\mathrm{X}}`. EPUB and HTML render MathML. An unclosed `\[` is reported in headings-review.md. |
| `sections_match_chapter` | `N.M Title` starts a section only inside chapter `N` (or appendix `N`); a wrapped prose line such as `2.2 merely because …` stays prose. |
| `mermaid_as_edges` | A Mermaid flowchart becomes a `From / Link / To` table of its connections. Other diagram kinds stay as code. |
| `volume_start_lines` | Source lines (unit starts, e.g. PART lines) where a new PDF volume begins, instead of the greedy ~400-page split. A line that is not a unit start fails the build. |

Example, for a book with `CHAPTER 12` headings, lettered appendices and LaTeX math:
```json
{"chapter_patterns": ["^CHAPTER\\s+(?P<num>\\d+)$", "^(?P<label>APPENDIX\\s+[A-J])$", "^(?P<title>INTRODUCTION)$"],
 "section_pattern": "^(?P<ch>\\d+|[A-J])\\.(?P<sec>\\d+)\\s+(?P<title>.+)$",
 "unnumbered_units": true, "part_units": true, "tex_math": true, "sections_match_chapter": true,
 "mermaid_as_edges": true, "volume_start_lines": [16326, 27483]}
```

## CONTRACT v0
**Chapter ids** are `ch-001`, numbered by order. **Section ids** are `ch-001-s02`. Each Markdown heading carries its id (`# Title {#ch-001}`), and the same id becomes the HTML/EPUB anchor and the Typst label (`<ch-001-s02>`).

**chapters.json**: `[{id, title, order, words, est_pages, volume, file}]`
- `est_pages = ceil(words/300)`. 300 words a page is the official page count.
- `file` is `chapters/ch-001.md`.

**Volumes**: PDF volumes hold about 400 pages each and only break at chapter boundaries. Each volume gets its own cover page (`cover-vol-N.png`), title page, TOC and page numbers. If `companion/index-vol-N.typ` exists, it's appended to that volume.

**book.json**:
```
{id, version, title, subtitle, author, phase, language, pages, base_url,
 volumes: [{n, first_chapter, last_chapter, pages}],
 files: [{format, volume, chapter_id, variant, path, bytes, sha256, r2_key, access}]}
```
- `format` is one of `epub | azw3 | mobi | pdf | html | chapters | index | companion | cover`.
- `volume` is an integer for PDF volumes and per-volume covers, and `null` otherwise.
- `chapter_id` is set on html chapter pages and `null` otherwise.
- `variant` is `full` or `thumb` on covers (taken from the `-thumb` suffix), and `null` otherwise.
- `path` is the built file's path, relative to the directory that holds book.json.
- `r2_key` is `books/<id>/<version>/<path>`.
- `access` is `buyer` for epub, pdf, azw3, mobi and companion, and `public` for html, chapters, index and cover.
- `base_url` (optional, additive) is the site base URL the build used (`--base-url`); consumers may ignore it. It is always an absolute `http://` or `https://` URL string with no trailing `/`, no query string and no fragment, or `null` (QC R3, R3a). An empty string, a non-http(s) value (e.g. `ftp://…`, `s.org/b`), or a non-string (e.g. `42`) fails the build: argparse exits 2 on a bad `--base-url`, and the book.json write re-checks the value.
- There are no price fields. Price is set per cart and belongs to checkout.

**Hooks**:
- `style/book.css` is used for the EPUB and HTML; `pipeline/default.css` is the fallback.
- `style/book.typ` is the Pandoc Typst template, called with `-V volume=N -V volumes=M -V toc=true`; `pipeline/default.typ` is the fallback.
- `cover/render_cover.py` renders `cover.png`, `cover-thumb.png`, `cover-vol-N.png` and the matching thumbs. Without it, any `cover/cover*.png` files are copied as they are. `cover.png` is used as the EPUB cover.
- `companion/index.json` and `companion.md` are copied in when present.
- **`base_url` in book.json is the single canonical host (Re-QC 3).** build.py resolves it as: `--base-url`, else the `BASE_URL` environment variable, else `https://example.invalid/living-codex` with a loud stderr `WARNING` (R2b). If `--base-url` and `BASE_URL` are both set and differ after normalization, the build fails.
- `--require-base-url` (QC R2b/N5-2, for release builds): the build fails with a clear error and exit 1 if neither `--base-url` nor `BASE_URL` is given, or if the resolved host is `invalid` or ends in `.invalid` (case-insensitive; e.g. `example.invalid`, `reader.invalid`). The `--base-url`/`BASE_URL` agreement check stays case-sensitive.
- PDF back-of-book index (QC N5-1): each PDF volume includes only `out/<id>/index-vol-N.typ` written by this build's companion step (missing → build fails). With `--skip companion` the PDFs have no index. `companion/index-vol-*.typ` is never read. These `.typ` files are build files and are never listed in book.json. Without the flag, the placeholder is used with a warning and the build still exits 0.
- The companion scripts (`build_index.py`, `build_companion.py`) get that resolved value in `BASE_URL` (QC N2). Before generating, build.py deletes `out/<id>/companion.md`; right after `build_companion.py` runs, the fresh companion is placed in `out/<id>/` (kept as is if the script wrote it there, else copied from `companion/companion.md`). A stale file is never shipped (R2a).
- After book.json is written, build.py checks the shipped `out/<id>/companion.md`: every absolute link must start with `base_url + "/"`, and there must be no `reader.invalid` and no `/html/` links; otherwise the build fails (R2).
- `--skip companion` ships no `companion.md` and no companion entry in book.json (R2).
