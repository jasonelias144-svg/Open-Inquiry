#!/usr/bin/env python3
"""Check the Revision 20 reader's internal links, glossary and illustration inventory."""
from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "wiki"


def check():
    pages = {p: p.read_text() for p in WIKI.rglob("*.md")}
    anchors = {}
    for path, body in pages.items():
        names = re.findall(r'<a name="([^"]+)"></a>', body)
        if len(set(names)) != len(names):
            raise ValueError(f"Repeated anchor in {path}")
        anchors[path] = set(names)

    links = 0
    image_uses = Counter()
    for path, body in pages.items():
        # In math, e.g. F[mx](t), the bracket pair is an operator argument.
        prose = re.sub(r"\$\$.*?\$\$|\$[^\n$]+\$", "", body, flags=re.S)
        urls = re.findall(r'\]\(([^\s)]+)\)|<img src="([^"]+)"', prose)
        for target, img in urls:
            url = urlsplit(target or img)
            if url.scheme or url.netloc:
                continue
            dest = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not dest.is_relative_to(ROOT) or not dest.is_file():
                raise ValueError(f"Missing destination in {path.name}: {target or img}")
            if url.fragment and dest.suffix == ".md" and url.fragment not in anchors[dest]:
                raise ValueError(f"Missing anchor in {path.name}: {target}")
            if url.fragment and dest.suffix == ".pdf" and not re.fullmatch(r"page=[1-9]\d*", url.fragment):
                raise ValueError(f"Invalid PDF destination in {path.name}: {target}")
            links += 1
            if img:
                image_uses[dest] += 1

    digital = ROOT / "source" / "digital" / "A_Mathematical_Theory_of_Opposites_20.epub"
    with ZipFile(digital) as epub:
        for item in epub.namelist():
            if not item.endswith(".xhtml"):
                continue
            for img in ElementTree.fromstring(epub.read(item)).findall(".//{*}img[@data-kind]"):
                asset = WIKI / "images" / (img.attrib["id"] + ".svg")
                if image_uses[asset] != 1 or asset.read_bytes() != epub.read("EPUB/media/" + Path(img.attrib["src"]).name):
                    raise ValueError(f"Illustration differs from the accepted EPUB: {asset.name}")
    if len(image_uses) != 121 or len(list(WIKI.glob("text/chapter-*.md"))) != 132:
        raise ValueError("Incomplete reader inventory")
    if len(list(WIKI.glob("text/appendix-*.md"))) != 13:
        raise ValueError("Incomplete appendices")

    glossary = WIKI / "text" / "appendix-i.md"
    entries = re.findall(r'<a name="(term-[^"]+)"></a>\n\n([^\n]+)', pages[glossary])
    if len(entries) != 119:
        raise ValueError("Incomplete glossary")
    for term, entry in entries:
        if "text/appendix-i.md#" + term + ")" not in pages[WIKI / "concepts.md"]:
            raise ValueError(f"Missing index entry for {term}")
        targets = re.findall(r'\]\(([\w-]+\.md)#(section-[\w-]+)\)', entry)
        if not targets:
            raise ValueError(f"Missing section links for {term}")
        for filename, section in targets:
            target_body = pages[glossary.parent / filename]
            following = target_body.split(f'<a name="{section}"></a>', 1)[1].split('<a name=', 1)[0]
            if f"(appendix-i.md#{term})" not in following:
                raise ValueError(f"Missing return link for {term} in {section}")
    print(f"Checked {links:,} internal links, {len(entries)} glossary entries and {len(image_uses)} original illustrations.")


if __name__ == "__main__":
    check()
