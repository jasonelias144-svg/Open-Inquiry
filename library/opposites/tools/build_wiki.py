#!/usr/bin/env python3
"""Build the GitHub reader from the accepted Revision 20 digital sources.

Run with Python 3, PyMuPDF and Pandoc 3.1.3 or 3.1.11.1.
Use --check to compare the committed reader with a fresh rendering.
"""
import argparse
from collections import defaultdict
from html import escape
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
from zipfile import ZipFile

import fitz

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source"
PDF = "source/pdf/AMTO_Revision_20_Complete.pdf"
STEM = "A_Mathematical_Theory_of_Opposites_20"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SOURCE / "tools"))
from generate_digital_exports_20 import READER, normalize_rendering, reading_markdown

PAGE = re.compile(r"^# (.+) \{#([\w-]+)\}$", re.M)
HEADER = re.compile(r"^(#{2,3}) (.+) \{#(section-[\w.]+|figure-\d+)\}$", re.M)
TERM = re.compile(r"^\*\*(.+?)\*\* — (.+) \[([^\[\]]+)\]$", re.M)
BREAK = "<!-- amto-reader-page -->"


def anchor(identifier):
    return '<a name="' + identifier + '"></a>\n\n'


def sections(locator):
    """Expand the inclusive, same-chapter ranges used by the book's glossary."""
    for span in locator.split("; "):
        first, _, last = span.partition("–")
        yield first
        if last:
            chapter, start = first.split(".")
            end_chapter, end = last.split(".")
            if chapter != end_chapter or int(start) >= int(end):
                raise ValueError(f"Unexpected glossary range {span}")
            for n in range(int(start) + 1, int(end) + 1):
                yield f"{chapter}.{n}"


def illustrations(out):
    """Reuse the published SVGs, alt text and placement IDs from the EPUB."""
    tags = {}
    with ZipFile(SOURCE / "digital" / (STEM + ".epub")) as book:
        for name in book.namelist():
            if not name.endswith(".xhtml"):
                continue
            root = ElementTree.fromstring(book.read(name))
            for img in root.findall(".//{*}img[@data-kind]"):
                key = img.attrib["id"]
                media = PurePosixPath(img.attrib["src"]).name
                data = book.read("EPUB/media/" + media)
                (out / "images" / (key + ".svg")).write_bytes(data)
                alt = escape(img.attrib["alt"], quote=True)
                tags[key] = f'<img src="../images/{key}.svg" alt="{alt}">'
    if len(tags) != 121:
        raise ValueError("Expected 116 plates, four inline diagrams and one construction plate")
    return tags


def link_references(node, destinations):
    """Link explicit references in prose. Preserve equations, existing links and code."""
    if isinstance(node, dict):
        if node.get("t") not in {"Link", "Image", "Code", "CodeBlock", "Math", "Header"}:
            link_references(node.get("c"), destinations)
    elif isinstance(node, list):
        i = 0
        while i < len(node):
            current = node[i]
            link_references(current, destinations)
            triple = node[i:i + 3]
            if (len(triple) == 3 and all(isinstance(x, dict) for x in triple)
                    and current.get("t") == "Str" and current["c"] in
                    {"Chapter", "Section", "Figure", "Appendix", "Definition", "Result"}
                    and triple[1].get("t") in {"Space", "SoftBreak"} and triple[2].get("t") == "Str"):
                match = re.fullmatch(r"([\dA-M]+(?:\.\d+)*)([.,;:)?!]*)", triple[2]["c"])
                if match:
                    ref, suffix = match.groups()
                    kind = current["c"].lower()
                    if kind == "chapter" and "." in ref:
                        kind = "section"
                    if kind in {"definition", "result"}:
                        kind, ref = "section", ref.rsplit(".", 1)[0]
                    target = destinations.get(f"{kind}-{ref.lower()}")
                    if target:
                        word = {"t": "Str", "c": match[1]}
                        link = {"t": "Link", "c": [["", [], []], [current, triple[1], word], [target, ""]]}
                        node[i:i + 3] = [link] + ([{"t": "Str", "c": suffix}] if suffix else [])
            i += 1


def build(out):
    (out / "text").mkdir(parents=True, exist_ok=True)
    (out / "images").mkdir(exist_ok=True)
    images = illustrations(out)
    source = reading_markdown((SOURCE / "text" / (STEM + ".md")).read_text())
    heads = list(PAGE.finditer(source))
    pages = {"front-matter": ("Front matter", source[:heads[0].start()])}
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(source)
        pages[head[2]] = (head[1], source[head.end():end])

    destinations = {key: key + ".md" for key in pages}
    for key, (_, body) in pages.items():
        for header in HEADER.finditer(body):
            destinations[header[3]] = key + ".md#" + header[3].replace(".", "-")

    with fitz.open(ROOT / PDF) as pdf:
        page_count = len(pdf)
        bookmarks = {title.casefold(): page for _, title, page in pdf.get_toc()}
    pdf_pages = {"front-matter": 1, "content-map": 3}
    for key, (title, _) in pages.items():
        if key in pdf_pages:
            continue
        printed = re.sub(r"^(CHAPTER|APPENDIX) [\dA-M]+ ", "", title)
        printed = re.sub(r"^PART ([IVX]+)(?: —)? ", r"\1 ", printed)
        pdf_pages[key] = bookmarks[printed.casefold()]
    tags = defaultdict(list)
    concepts = []
    def glossary_entry(m):
        word, definition, locator = m.groups()
        slug = "term-" + re.sub(r"[^a-z0-9]+", "-", word.lower()).strip("-")
        concepts.append((word[0], f"[{word}](text/appendix-i.md#{slug})"))
        links = []
        for number in sections(locator):
            section = "section-" + number.lower()
            links.append(f"[{number}]({destinations[section]})")
            tags[section].append(f"[{word}](appendix-i.md#{slug})")
        return anchor(slug) + f"**{word}** — {definition} " + " · ".join(links)

    title, glossary = pages["appendix-i"]
    pages["appendix-i"] = (title, TERM.sub(glossary_entry, glossary))
    figure_pages = json.loads((SOURCE / "reports/FIGURE_PAGE_LOCATORS_20.json").read_text())["physical_pages"]
    figure_index = []
    used_images = set()
    def image(key):
        if key in used_images:
            raise ValueError("Duplicate illustration " + key)
        used_images.add(key)
        return "\n\n" + images[key] + "\n\n"

    def heading(m):
        level, label, key = m.groups()
        result = "\n\n" + anchor(key.replace(".", "-")) + f"{level} {label}\n\n"
        if key.startswith("figure-"):
            n = key.split("-")[1]
            pdf_page = figure_pages[n]
            figure_index.append(f"- [{label}](text/{destinations[key]}) · [PDF page {pdf_page}](../{PDF}#page={pdf_page})")
            result += image("plate-" + n)
        if tags[key]:
            result += "Concepts · " + " · ".join(tags[key]) + "\n\n"
        return result

    index = ["# A Mathematical Theory of Opposites", "",
             f"[Complete illustrated PDF · {page_count:,} pages](../{PDF}) · [Concepts](concepts.md) · [Figures](figures.md)", "",
             "Choose a chapter or appendix below. Follow a concept in a section to its glossary entry, "
             "then choose another section where the book develops it. The PDF carries the original page layout.", "",
             "To find a word anywhere in the book, open the complete PDF and use Find (Ctrl+F or Command+F). "
             "For an HTML search, download the [single-page edition](../source/digital/" + STEM +
             ".html) and open it in a browser.", ""]
    parts = []
    inline_figures = []
    for key, (title, body) in pages.items():
        if key.startswith("part-") or key == "reference-appendices":
            index.extend(["", f"## [{title}](text/{key}.md)", ""])
        else:
            index.append(f"- [{title}](text/{key}.md)")
        body = HEADER.sub(heading, body)
        if key == "appendix-m":
            body = image("construction-plate") + body
        if "```mermaid" in body:
            diagram = next(k for k in images if k.startswith("inline-diagram-" + key.split("-")[1] + "-"))
            section = diagram.removeprefix("inline-diagram-").replace("-", ".")
            inline_figures.append(f"- [Section {section} · {title}](text/{destinations['section-' + section]})")
            body = body.replace("```mermaid", image(diagram) + "<details><summary>Diagram source</summary>\n\n```text", 1)
            body = re.sub(r"(```text\n.*?\n```)(?=\n)", r"\1\n\n</details>\n", body, count=1, flags=re.S)
        parts.append(f"# {title}\n\n" + body)
    if used_images != set(images):
        raise ValueError("Some illustrations have no destination")

    doc = json.loads(subprocess.check_output(["pandoc", "-f", READER, "-t", "json"],
                     input=("\n\n" + BREAK + "\n\n").join(parts), text=True))
    normalize_rendering(doc)
    link_references(doc["blocks"], destinations)
    rendered = subprocess.check_output(["pandoc", "-f", "json", "-t", "gfm+tex_math_dollars",
                                        "--wrap=none"], input=json.dumps(doc), text=True)
    ids = list(pages)
    for i, (key, content) in enumerate(zip(ids, rendered.split(BREAK), strict=True)):
        nav = ["[Book index](../README.md)", "[Concepts](../concepts.md)", "[Figures](../figures.md)",
               f"[PDF · page {pdf_pages[key]}](../../{PDF}#page={pdf_pages[key]})"]
        if i:
            nav.append(f"[Previous]({ids[i-1]}.md)")
        if i + 1 < len(ids):
            nav.append(f"[Next]({ids[i+1]}.md)")
        (out / "text" / (key + ".md")).write_text(" · ".join(nav) + "\n\n" + content.strip() + "\n")
    (out / "README.md").write_text("\n".join(index) + "\n")
    (out / "figures.md").write_text("# Figures\n\n[Book index](README.md) · [Atlas captions](text/appendix-l.md)\n\n"
        + "\n".join(figure_index) + "\n\n## Inline diagrams\n\n" + "\n".join(inline_figures)
        + "\n\n[Construction plate](text/appendix-m.md)\n")
    term_list = []
    previous_letter = None
    for letter, term in concepts:
        if letter != previous_letter:
            term_list.extend(["", "## " + letter, ""])
        term_list.append("- " + term)
        previous_letter = letter
    (out / "concepts.md").write_text("# Concepts\n\n[Book index](README.md) · [Conceptual index](text/appendix-i.md#section-i-8)\n\n"
        + "Each term opens its definition and the sections cited in Appendix I.\n\n" + "\n".join(term_list) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    wiki = ROOT / "wiki"
    if args.check:
        with TemporaryDirectory() as scratch:
            expected = Path(scratch)
            build(expected)
            files = lambda folder: {p.relative_to(folder) for p in folder.rglob("*") if p.is_file()}
            if files(expected) != files(wiki) or any(
                    (expected / p).read_bytes() != (wiki / p).read_bytes() for p in files(expected)):
                sys.exit("Wiki differs from the Revision 20 sources. Run tools/build_wiki.py.")
            print("Wiki matches the accepted digital sources.")
    else:
        build(wiki)
