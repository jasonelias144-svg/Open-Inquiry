# Build an ebook from plain text

Start with [Paper Boats](tests/fixtures/paper-boats.txt). A few lines exercise part headings, equations, a diagram, an appendix and a volume break. Its [rules](tests/fixtures/paper-boats.rules.json) force the appendix into a second volume. Run these commands from this directory in a working copy. Each build replaces the book's output directory.

## Find the headings

Use Python 3.10 or later. These steps use only the standard library.

```sh
python3 tests/run.py
python3 pipeline/build.py tests/fixtures/paper-boats.txt --review-only
python3 index/demo.py
```

The snapshot passed 53 tests. Look in `out/paper-boats/headings-review.md` for three units and two short-unit warnings. Those warnings are expected for the tiny example. The [indexing exercise](index/README.md) runs separately.

## Read the result

With Pandoc 3.1.11.1 installed, run the following command. The placeholder host does not need to resolve.

```sh
python3 pipeline/build.py tests/fixtures/paper-boats.txt --skip pdf,calibre,epubcheck --base-url https://example.invalid/boats
```

Open `out/paper-boats/html/index.html` or `out/paper-boats/paper-boats.epub`. Compare the generated chapter Markdown with the fixture. Check the table of diagram edges and the formula in section 1.1. In `book.json`, trace the files and their hashes. The page count here is an estimate. Skip flags leave out PDF typesetting, Kindle conversion and external EPUB validation.

## Add a style and a companion

The [style](optional/style/README.md), [companion](optional/companion/README.md) and [cover](optional/cover/README.md) came from separate development branches. The main builder detects them by directory name. In a fresh copy, try the first two together.

```sh
cp -R optional/style optional/companion .
python3 pipeline/build.py tests/fixtures/paper-boats.txt --skip pdf,calibre,epubcheck --base-url https://example.invalid/boats
```

This example passed 20 link checks. Look at `html/book-index.html` and `companion.md` in the book output. The generated companion uses the example host. The test checks anchor targets against local pages.

For covers, also copy `optional/cover` alongside `pipeline` and install `rsvg-convert` and the design fonts. For all formats, see the [pipeline reference](README.md) for Typst, Calibre and EPUBCheck requirements. The public export check covered HTML, EPUB and the companion. It skipped cover rendering, PDF, Calibre and external EPUBCheck. The [historical build recipe](recipes/build.yml.txt) is inert.

## Study the editorial process

- [How to review and revise a manuscript](process/edit-loop.md) explains how to track each change and its evidence.
- [Early revision history](runs/a-theory-of-opposites/README.md) documents the introduction of figure and notation checks.
- [The original proof audit](runs/a-theory-of-opposites/proof-audit.md) records which claims were formalized and which required reading.
- [A Mathematical Theory of Opposites](../opposites/PUBLIC-GUIDE.md) uses its own production scripts. Follow that guide to reproduce the illustrated book.

The examples use synthetic input. Personal correspondence, raw conversation records, extracted prompts, source indexes tied to those records and unrelated manuscript excerpts remain outside this release. The indexing code and worked example let you test the method without that material.
