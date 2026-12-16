"""Chapter detection + normalization. Pure functions, no tool deps."""
import re
ROMAN = r"[IVXLCDM]+"
DEFAULT_RULES = {
    "chapter_patterns": [
        r"^#\s+(?P<title>.+)$",                                   # '# Heading'
        r"^(?:CHAPTER|Chapter)\s+(?P<num>\d+|" + ROMAN + r")\.?(?:[:.\s—-]+(?P<title>.+))?$",
        r"^(?P<num>" + ROMAN + r")\.\s+(?P<title>\S.*)$",            # 'IV. Title'
    ],
    "allcaps_headings": False,      # treat standalone ALL-CAPS lines as chapters
    "title_lookahead": 3,           # if 'Chapter N' has no title, take next nonblank line
    "section_pattern": r"^(?P<ch>\d+)\.(?P<sec>\d+)\s+(?P<title>.+)$",  # '1.2 Title'
    "skip_patterns": [r"^PART\s+" + ROMAN + r"\b.*$", r"^⸻$"],
    # Opt-in (a book's --rules file); the defaults keep the original behaviour.
    "unnumbered_units": False,      # a match with no num and no label renders '# Title', not 'Chapter <order> · Title'
    "part_units": False,            # a PART line starts its own unnumbered unit (title + intro text) instead of a label
    "part_pattern": r"^PART\s+(?P<roman>" + ROMAN + r")\b(?:\s*[—:-]+\s*(?P<title>\S.*))?$",
    "tex_math": False,              # '\[' / '\]' lines and '\( … \)' spans become Pandoc $$ … $$ / $ … $ math
    "sections_match_chapter": False,  # 'N.M' starts a section only inside chapter N (or appendix N), else it is prose
    "mermaid_as_edges": False,      # a ```mermaid flowchart becomes a From | Link | To table (no renderer needed)
}

def _match_chapter(line, rules):
    s = line.strip()
    for p in rules["chapter_patterns"]:
        m = re.match(p, s)
        if m: return m
    if rules.get("allcaps_headings") and 3 < len(s) < 80 and s.isupper() and re.search(r"[A-Z]{3}", s):
        return re.match(r"(?P<title>.+)", s)
    return None

def split_text(text, rules=None, forced=None):
    """forced: {line_no(1-based): title_or_empty} overrides detection entirely."""
    rules = {**DEFAULT_RULES, **(rules or {})}
    lines = text.replace("\r\n", "\n").split("\n")
    front, chs, cur, i, part = [], [], None, 0, None
    skip = [re.compile(p) for p in rules["skip_patterns"]]
    part_re = re.compile(rules["part_pattern"]) if rules.get("part_units") else None
    def lookahead(i):   # next nonblank line within title_lookahead, as (index, text) or (None, "")
        for j in range(i + 1, min(i + 1 + rules["title_lookahead"], len(lines))):
            if lines[j].strip(): return j, lines[j].strip()
        return None, ""
    while i < len(lines):
        l = lines[i]; m = None if forced is not None else _match_chapter(l, rules)
        if forced is not None and (i + 1) in forced:
            cur = {"title": forced[i + 1] or lines[i].strip(), "num": None, "line": i + 1, "body": [], "part": part}; part = None
            chs.append(cur); i += 1; continue
        pm = part_re.match(l.strip()) if part_re and forced is None else None
        if pm:   # 'PART IV — TITLE', or 'PART XII' with the title on the next line; intro text stays with it
            start, title = i, l.strip()
            if not pm.group("title"):
                j, nxt = lookahead(i)
                if j is not None and not _match_chapter(lines[j], rules): title, i = f"{title} — {nxt}", j
            cur = {"title": title, "num": None, "kind": "part", "line": start + 1, "body": [], "part": None}
            chs.append(cur); i += 1; continue
        if m:
            start = i
            title = (m.groupdict().get("title") or "").strip()
            if not title:
                j, title = lookahead(i)
                if j is not None: i = j
            num, label = m.groupdict().get("num"), m.groupdict().get("label")
            cur = {"title": title or label or f"Chapter {num}", "num": num, "label": label, "line": start + 1, "body": [], "part": part}; part = None
            chs.append(cur); i += 1; continue
        if any(r.match(l.strip()) for r in skip):
            if l.strip().startswith("PART"): part = {"text": l.strip(), "line": i + 1}  # kept: label for the NEXT chapter
            i += 1; continue
        (cur["body"] if cur else front).append((i + 1, l)); i += 1
    if not chs:
        chs = [{"title": "Text", "num": None, "line": 1, "body": front}]; front = []
    return front, chs

def _esc(t): return re.sub(r"([\\\[\]*_`<>])", r"\\\1", t)

INLINE_TEX = re.compile(r"\\\((.+?)\\\)")
def _tex(s):
    """Normalize TeX that Pandoc's math reader rejects without changing meaning: '{\\rm CM}' -> '{\\mathrm{CM}}'."""
    return re.sub(r"\{\\rm\s+([^{}]*)\}", r"{\\mathrm{\1}}", s)
def _body_line(l, tex):
    """Escape backslashes for Markdown; with tex_math, '\\( x \\)' spans become '$x$' and are left unescaped."""
    l = l.rstrip()
    if not tex: return l.replace("\\", "\\\\")
    parts = INLINE_TEX.split(l)   # even indexes: prose, odd: math
    return "".join(p.replace("\\", "\\\\") if k % 2 == 0 else f"${_tex(p.strip())}$" for k, p in enumerate(parts))

NODE = r'(?P<{0}>\w+)(?:\["(?P<{0}l>[^"]*)"\])?'
EDGE_RE = re.compile(r"^\s*" + NODE.format("a") + r'\s*(?P<arrow>-->|---)\s*(?:\|"?(?P<lab>[^|"]*)"?\|\s*)?' + NODE.format("b") + r"\s*$")
DECL_RE = re.compile(r"^\s*" + NODE.format("a") + r"\s*$")
def mermaid_edges(src):
    """A Mermaid flowchart as a Markdown table of its connections, or None if any line is not a plain node or edge.
    Only 'A["label"]' nodes and 'A --> B', 'A -->|"label"| B', 'A --- B' edges are understood."""
    lines = [l for l in src if l.strip()]
    if not lines or not re.match(r"^\s*(flowchart|graph)\s+(TD|TB|BT|LR|RL)\s*$", lines[0]): return None
    names, edges = {}, []
    for l in lines[1:]:
        m = EDGE_RE.match(l) or DECL_RE.match(l)
        if not m: return None
        for k in ("a", "b"):
            if m.groupdict().get(k) and m.group(k + "l") is not None: names[m.group(k)] = m.group(k + "l")
        if m.groupdict().get("b"): edges.append((m.group("a"), "→" if m.group("arrow") == "-->" else "—", (m.group("lab") or "").strip(), m.group("b")))
    if not edges: return None
    cell = lambda s: _esc(s).replace("|", "\\|")
    rows = [f"| {cell(names.get(a, a))} | {arrow}{' ' + cell(lab) if lab else ''} | {cell(names.get(b, b))} |" for a, arrow, lab, b in edges]
    return ["*Diagram, shown as its connections:*", "", "| From | Link | To |", "| --- | --- | --- |"] + rows

def _heading_prefix(c, o, rules):
    """'Chapter 12 · ' for numbered chapters, 'Appendix A · ' for labelled units, '' for unnumbered units and parts."""
    num, label = c.get("num"), c.get("label")
    if num and num.isdigit(): return f"Chapter {int(num)} · "
    if label: return f"{' '.join(label.split()).title()} · "
    if num is None and (rules.get("unnumbered_units") or c.get("kind") == "part"): return ""
    return f"Chapter {o} · "   # original behaviour: roman or unnumbered headings take the order number

def to_markdown(chs, rules=None):
    rules = {**DEFAULT_RULES, **(rules or {})}
    sp = re.compile(rules["section_pattern"]); out = []; tex = rules.get("tex_math")
    for o, c in enumerate(chs, 1):
        cid = f"ch-{o:03d}"; prefix = _heading_prefix(c, o, rules)
        md = ([f"[{_esc(c['part']['text'])}]{{.part-label}}", ""] if c.get("part") else []) + [f"# {prefix}{c['title']} {{#{cid}}}", ""]
        n = 0; secs = []; in_disp = False
        own = c.get("num") if (c.get("num") or "").isdigit() else (c["label"].split()[-1] if c.get("label") else None)
        def section(s):
            m = sp.match(s)
            if m and rules.get("sections_match_chapter") and own and m.groupdict().get("ch") and m.group("ch").lstrip("0") != own.lstrip("0"):
                return None   # e.g. a wrapped prose line starting '2.2 merely because …' inside chapter 6
            return m
        mer = None   # lines of a ```mermaid block being collected (mermaid_as_edges)
        for ln, l in c["body"]:
            s = l.strip()
            if rules.get("mermaid_as_edges"):
                if mer is not None:
                    if s == "```":
                        t = mermaid_edges(mer); md += t if t else ["```mermaid"] + mer + ["```"]; mer = None
                    else: mer.append(l.rstrip())
                    continue
                if s == "```mermaid": mer = []; continue
            if tex and (in_disp or s == "\\["):   # display math: '\[' and '\]' on their own lines
                if not in_disp: md.append("$$"); in_disp = True
                elif s == "\\]": md.append("$$"); in_disp = False
                else: md.append(_tex(l.rstrip()))
                continue
            m = section(s)
            if m:
                sec = int(m.group('sec')) if m.groupdict().get('sec') else n + 1; n += 1
                sid = f"{cid}-s{sec:02d}"
                if any(x["id"] == sid for x in secs): sid = f"{sid}-{n}"
                secs.append({"id": sid, "title": m.group('title').strip(), "line": ln, "label": m.group(0).split()[0]})
                md.append(f"## {m.group('ch')}.{m.group('sec')} {m.group('title').strip()} {{#{sid}}}" if m.groupdict().get('sec') else f"## {m.group('title').strip()} {{#{sid}}}")
            else:
                md.append(_body_line(l, tex))
        if mer is not None: md += ["```mermaid"] + mer   # unclosed fence: keep the source as it was
        if in_disp: md.append("$$")   # close it so later chapters still parse; review() reports it
        body = re.sub(r"\n{3,}", "\n\n", "\n".join(md)).strip() + "\n"
        # word count (store pages) excludes the added PART label and Chapter/section number prefixes
        plain = re.sub(r"^\[.*\]\{\.part-label\}$", "", body, flags=re.M)
        if prefix: plain = plain.replace(f"# {prefix}", "# ", 1)
        plain = re.sub(r"^## (?:\d+|[A-Z])\.\d+ ", "## ", plain, flags=re.M)
        words = len(re.sub(r"\{#[^}]+\}", "", plain).split())
        out.append({"id": cid, "title": c["title"], "order": o, "words": words,
                    "est_pages": max(1, -(-words // 300)), "md": body,
                    "line": c["line"], "num": c.get("num"), "part": c.get("part"), "sections": secs,
                    "label": c.get("label"), "kind": c.get("kind"), "math_unclosed": in_disp})
    return out

def assign_volumes(chapters, target=400, key="est_pages"):
    """Greedy grouping at chapter boundaries: start a new volume when adding the next
    chapter would land farther from `target` than stopping here. Count falls where it falls."""
    vol, acc = 1, 0
    for c in chapters:
        p = c[key]
        if acc and abs(acc + p - target) > abs(acc - target):
            vol += 1; acc = 0
        c["volume"] = vol; acc += p
    return chapters

def assign_volumes_at(chapters, start_lines):
    """Book-chosen volume breaks: a new volume starts at each unit whose source line is in start_lines
    (e.g. the PART lines). Every listed line must be a unit start, or the build stops with a clear message."""
    starts = {c["line"] for c in chapters}; missing = sorted(set(start_lines) - starts)
    if missing: raise ValueError(f"volume_start_lines {missing} are not unit starts (see headings-review.md)")
    vol = 1
    for k, c in enumerate(chapters):
        if k and c["line"] in start_lines: vol += 1
        c["volume"] = vol
    return chapters

def review(chapters):
    """Return (markdown report, anomalies list)."""
    an = []; nums = [c["num"] for c in chapters]
    ints = [int(n) for n in nums if n and n.isdigit()]
    for a, b in zip(ints, ints[1:]):
        if b != a + 1: an.append(f"chapter numbering jumps {a} -> {b}")
    seen = {}
    for c in chapters:
        if c["title"] in seen: an.append(f"duplicate title '{c['title']}' ({seen[c['title']]}, {c['id']})")
        seen.setdefault(c["title"], c["id"])
    ws = sorted(c["words"] for c in chapters); med = ws[len(ws)//2] if ws else 0
    for c in chapters:
        if c.get("math_unclosed"): an.append(f"{c['id']} display math opened with \\[ but never closed (closed at chapter end)")
        if c.get("kind") == "part": continue   # part introductions are short by design and have no sections
        if c["words"] < 150: an.append(f"{c['id']} very short ({c['words']} words)")
        elif med and c["words"] > 5 * med: an.append(f"{c['id']} very long ({c['words']} words, median {med})")
        prev = None
        for s in c["sections"]:
            try: ch, sec = s["label"].split(".")[:2]; ch, sec = int(ch), int(sec)
            except Exception: continue
            if c["num"] and c["num"].isdigit() and ch != int(c["num"]): an.append(f"{s['id']} label {s['label']} under chapter {c['num']} (line {s['line']})")
            if prev is not None and sec != prev + 1: an.append(f"{c['id']} section numbering {prev} -> {sec} (line {s['line']})")
            prev = sec
    out = ["# Headings review", "", f"{len(chapters)} chapters, {sum(len(c['sections']) for c in chapters)} sections, median {med} words.", "",
           "## Anomalies", ""] + ([f"- {a}" for a in an] or ["- none"]) + ["", "## Detected", ""]
    for c in chapters:
        out.append(f"- L{c['line']}  `{c['id']}`  {c['title']}  ({c['words']} w, ~{c['est_pages']} pp, vol {c.get('volume')})")
        out += [f"  - L{s['line']}  `{s['id']}`  {s['label']} {s['title']}" for s in c["sections"]]
    out += ["", "To correct: write `headings.override.json` next to the .txt (or pass OVERRIDE=...):",
            '`{"chapters": [{"line": 9, "title": "Optional title"}, ...]}` — exact chapter-start lines; detection is then skipped.', ""]
    return "\n".join(out), an

ARTIFACT_RE = re.compile(r"[\w.-]+\.(?:txt|docx?|pdf|rtf|odt|md)\b|\bPage \d+ of \d+\b", re.I)
def scan_artifacts(text):
    """Filename / page-footer artifacts left in the source (warnings only; source is never edited)."""
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        for mt in ARTIFACT_RE.finditer(line):
            out.append({"line": i, "match": mt.group(0), "context": line.strip()[-120:]})
    return out

CITATION_RE = re.compile(r"\s*\b(The_Living_Codex|Living_Universal_Harmony)\.txt\s*$")
def clean_citations(text):
    """Strip trailing / standalone file-citation artifacts. Standalone lines become blank
    (equivalent to dropping them between paragraphs) so source line numbers stay valid.
    Returns (clean_text, removals[{line, match, kind}])."""
    out, rm = [], []
    for i, line in enumerate(text.split("\n"), 1):
        mt = CITATION_RE.search(line)
        if mt:
            new = line[:mt.start()]
            rm.append({"line": i, "match": mt.group(1) + ".txt", "kind": "standalone" if not new.strip() else "trailing"})
            line = "" if not new.strip() else new
        out.append(line)
    return "\n".join(out), rm
