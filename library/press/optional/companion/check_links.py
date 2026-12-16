"""Verify every index/companion anchor resolves. Usage: python3 companion/check_links.py out/<book-id>
Checks: index.json anchors exist as heading ids in chapter Markdown AND as id= in html/<ch>.html;
shipped companion.md absolute links match book.json base_url and resolve; index.html links resolve; index-vol-N.typ labels
only reference ids in that volume; book.json lists index + companion. Exit 1 on any failure."""
import json, re, sys, pathlib
HERE = pathlib.Path(__file__).parent
root = pathlib.Path(sys.argv[1]); bad = []
chapters = json.loads((root / "chapters.json").read_text())
md_ids, html_ids, vol = set(), {}, {}
for c in chapters:
    for m in re.finditer(r"\{#([\w-]+)\}", (root / c["file"]).read_text()): md_ids.add(m.group(1)); vol[m.group(1)] = c["volume"]
    h = root / f"html/{c['id']}.html"
    html_ids[c["id"]] = set(re.findall(r'id="([^"]+)"', h.read_text())) if h.exists() else set()
idx = json.loads(((root / "index.json") if (root / "index.json").exists() else HERE / "index.json").read_text())
def ok_html(ch, a): return ch in html_ids and a in html_ids[ch]
n = 0
for t in idx["terms"]:
    for a in t["anchors"]:
        n += 1
        if a not in md_ids: bad.append(f"index: {t['term']} -> {a} not a heading id")
# N4-1: companion links are absolute {base_url}/ch/ch-NNN.html#id; read the SHIPPED file, require host == book.json base_url
bjd = json.loads((root / "book.json").read_text()) if (root / "book.json").exists() else {}
base = (bjd.get("base_url") or "").rstrip("/")
comp = root / "companion.md"
if not comp.exists():
    if any(f.get("format") == "companion" for f in bjd.get("files", [])): bad.append("companion.md listed in book.json but not shipped")
else:
    if not base: bad.append("book.json has no base_url to check companion.md links against")
    txt = comp.read_text()
    links = re.findall(r"(?i)https?://[^\s)>\]\"']+", txt)  # N5-3: every absolute URL, any syntax
    for u in links:
        n += 1
        m = re.fullmatch(r"(?i)(https?://.+)/ch/(ch-[\w-]+)\.html#([\w-]+)", u)
        if not m: bad.append(f"companion.md: unexpected link {u}"); continue
        if base and m.group(1) != base: bad.append(f"companion.md: host {m.group(1)} != base_url {base}: {u}")
        if not ok_html(m.group(2), m.group(3)): bad.append(f"companion.md: broken anchor {m.group(2)}.html#{m.group(3)}")
    if not links: bad.append("companion.md has no links")
    # N5-4/N6-1/N6-2: every link TARGET (inline, reference def, href=, autolink) must be absolute http(s)
    tg = re.findall(r"\]\(\s*<?([^)\s>]+)", txt)                                   # [x](t) [x](<t>)
    tg += re.findall(r"(?m)^\s{0,3}\[[^\]]+\]:\s*<?([^\s>]+)", txt)                # [r]: t
    tg += re.findall(r"(?i)\bhref\s*=\s*[\"']?([^\"'\s>]+)", txt)                  # href=
    tg += [a for a in re.findall(r"<([^<>\s]+)>", txt)                             # <t>, not tags
           if (":" in a or "/" in a) and not re.fullmatch(r"/?[A-Za-z][\w-]*/?", a)]
    for u in tg:
        n += 1
        if not re.match(r"(?i)https?://", u): bad.append(f"companion.md: non-absolute link {u}")
ih = (root / "html/book-index.html") if (root / "html/book-index.html").exists() else HERE / "index.html"
for ch, a in re.findall(r'href="(ch-[\w-]+)\.html#([\w-]+)"', ih.read_text()):
    n += 1
    if not ok_html(ch, a): bad.append(f"index.html: {ch}.html#{a}")
TYP = root if any(root.glob("index-vol-*.typ")) or (root / "book.json").exists() else HERE  # N4-2
for f in sorted(TYP.glob("index-vol-*.typ")):
    v = int(re.search(r"(\d+)", f.name).group(1))
    for a in re.findall(r'label\("([\w-]+)"\)', f.read_text()):
        n += 1
        if vol.get(a) != v: bad.append(f"{f.name}: {a} is in vol {vol.get(a)}")
vols = {c["volume"] for c in chapters}; tv = {int(re.search(r"(\d+)", f.name).group(1)) for f in TYP.glob("index-vol-*.typ")}
if vols != tv: bad.append(f"index-vol files {sorted(tv)} != volumes {sorted(vols)} (re-run build_companion.py)")
bj = root / "book.json"
if bj.exists():
    fm = {f["format"] for f in json.loads(bj.read_text()).get("files", [])}
    for k in ("index", "companion"):
        if k not in fm: bad.append(f"book.json has no '{k}' entry")
print(f"[check_links] {n} links checked, {len(bad)} problems")
for b in bad[:50]: print("  ", b)
sys.exit(1 if bad else 0)
