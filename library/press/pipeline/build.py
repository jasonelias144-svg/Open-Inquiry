#!/usr/bin/env python3
"""ebook-press slice 1: .txt -> out/<id>/ {chapters, chapters.json, epub, html+search.json, pdf vols, azw3, mobi, book.json}."""
import argparse, hashlib, html, json, os, re, shutil, subprocess, sys, time, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from pipeline.split import split_text, to_markdown, assign_volumes, assign_volumes_at, review, scan_artifacts, clean_citations
ROOT = pathlib.Path(__file__).parents[1]
T = {}
EPUBCHECK = ["java", "-Xss256m", "-jar", "/usr/share/java/epubcheck.jar"] if pathlib.Path("/usr/share/java/epubcheck.jar").exists() else ["epubcheck"]

LUA = [f"--lua-filter={ROOT / 'pipeline/part-section.lua'}"] + ([f"--lua-filter={ROOT / 'style/part-label.lua'}"] if (ROOT / "style/part-label.lua").exists() else [])
def run(cmd, **kw):
    if cmd and cmd[0] == "pandoc": cmd = cmd + LUA
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode: sys.exit(f"FAILED: {' '.join(map(str, cmd))}\n{r.stdout[-3000:]}\n{r.stderr[-3000:]}")
    return r, time.time() - t

def slug(s): return re.sub(r"[^a-z0-9]+", "-", re.sub(r"^(the|a|an)\s+", "", s.lower())).strip("-")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def meta_for(txt, front, args):
    m = {}
    mp = txt.with_suffix(".yml")   # simple 'key: value' book config (no YAML lib needed)
    if mp.exists():
        for l in mp.read_text(encoding="utf-8").splitlines():
            if ":" in l and not l.lstrip().startswith("#"):
                k, v = l.split(":", 1); m[k.strip()] = v.strip().strip('"\'')
    lines = [l for _, l in front if l.strip() and not l.strip().startswith(("PART", "⸻"))]
    m.setdefault("title", lines[0].strip().title() if lines else txt.stem)
    m.setdefault("subtitle", lines[1].strip() if len(lines) > 1 else "")
    m.setdefault("author", "[Author placeholder]"); m.setdefault("phase", "Phase 1"); m.setdefault("language", "en")
    m.setdefault("id", slug(m["title"]))
    book_id = pathlib.PureWindowsPath(m["id"])
    if not m["id"] or m["id"] in {".", ".."} or book_id.name != m["id"]:
        raise SystemExit("Book id must be a nonempty directory name inside the output folder")
    if args.version: m["version"] = args.version
    m.setdefault("version", "0.1.0")
    return m

def yaml_meta(m, extra=""):
    q = lambda s: json.dumps(s, ensure_ascii=False)
    return f"---\ntitle: {q(m['title'])}\nsubtitle: {q(m['subtitle'])}\nauthor: {q(m['author'])}\nlang: {m['language']}\n{extra}---\n\n"

def fix_epub_part_labels(epub):
    """Move <p class="part-label"> from just after a chapter <h1> to just before it (see pipeline/part-section.lua).
    Rewrites the zip with mimetype first/stored. Returns number of labels moved."""
    import zipfile
    pat = re.compile(r'(<h1\b[^>]*>.*?</h1>)(\s*)(<p class="part-label">.*?</p>)', re.S); n = 0
    src = zipfile.ZipFile(epub); items = [(i, src.read(i.filename)) for i in src.infolist()]; src.close()
    with zipfile.ZipFile(epub, "w") as z:
        for i, data in items:
            if i.filename.endswith(".xhtml") and b"part-label" in data:
                t, k = pat.subn(r"\3\2\1", data.decode("utf-8")); n += k; data = t.encode("utf-8")
            z.writestr(i, data, compress_type=zipfile.ZIP_STORED if i.filename == "mimetype" else zipfile.ZIP_DEFLATED)
    return n

DEFAULT_BASE_URL = "https://example.invalid/living-codex"
def validate_base_url(v):
    """QC R3: base_url must be an absolute http(s) URL string (trailing / stripped) or None; anything else fails."""
    if v is None: return None
    if not isinstance(v, str): raise ValueError(f"base_url must be a string http(s) URL or null, got {type(v).__name__}: {v!r}")
    from urllib.parse import urlsplit
    s = v.strip().rstrip("/"); u = urlsplit(s)
    if not s or u.scheme not in ("http", "https") or not u.netloc or s != v.strip().rstrip("/") or any(c.isspace() for c in s):
        raise ValueError(f"base_url must be an absolute http(s) URL like https://host/path, got {v!r}")
    if u.query or u.fragment or "?" in s or "#" in s:   # QC R3a
        raise ValueError(f"base_url must not have a query string or fragment, got {v!r}")
    return s
def _base_url_arg(v):
    try: return validate_base_url(v)
    except ValueError as e: raise argparse.ArgumentTypeError(str(e))
def resolve_base_url(cli, env=None, require=False):
    """QC R2/R2b: one canonical host. Order: --base-url, then BASE_URL env, then DEFAULT_BASE_URL with a loud warning.
    Both set and different (after normalization) -> ValueError."""
    env = os.environ if env is None else env
    ev = env.get("BASE_URL")
    ev = validate_base_url(ev) if ev not in (None, "") else None
    cv = validate_base_url(cli) if cli is not None else None
    if cv and ev and cv != ev:
        raise ValueError(f"--base-url {cv!r} and BASE_URL {ev!r} disagree; set one or make them equal")
    if require and not (cv or ev):
        raise ValueError(f"--require-base-url: no --base-url or BASE_URL given (would use placeholder {DEFAULT_BASE_URL})")
    if require and ((cv or ev) == DEFAULT_BASE_URL or is_invalid_host(cv or ev)):
        raise ValueError(f"--require-base-url: base_url {cv or ev} is a placeholder (.invalid host); set a real site URL")
    if cv or ev: return cv or ev
    print(f"WARNING: no --base-url or BASE_URL given; using placeholder {DEFAULT_BASE_URL} — companion links will NOT work in production",
          file=sys.stderr)
    return DEFAULT_BASE_URL

BUILD_ONLY = re.compile(r"index-vol-\d+\.typ")   # Chief of Staff contract: shipped to out/ as build files only
LINK_RE = re.compile(r"\]\((\S+?)\)|<(https?://[^>\s]+)>|(https?://[^\s)>\]]+)")
def check_shipped_companion(od, base_url):
    """QC R2: every link in the SHIPPED od/companion.md must start with book.json base_url; no reader.invalid, no /html/.
    Returns a list of problems (empty = ok)."""
    p = pathlib.Path(od) / "companion.md"
    if not p.exists(): return []
    from urllib.parse import urlsplit
    t = p.read_text(encoding="utf-8"); bad = []
    if "reader.invalid" in t: bad.append("contains reader.invalid placeholder")
    pre = base_url.rstrip("/") + "/"; n = 0
    for mm in LINK_RE.finditer(t):
        link = next(g for g in mm.groups() if g)
        if not urlsplit(link).scheme: continue   # relative/in-page links are not host links
        n += 1
        u = urlsplit(link)
        if not (link.startswith(pre)) or "/html/" in u.path: bad.append(f"bad link: {link}")
    if n == 0: bad.append("no absolute links found")
    return bad[:20] + ([f"... {len(bad) - 20} more"] if len(bad) > 20 else [])

def pdf_index_for(od, n, do_comp):
    """QC N5-1: the back-of-book index for PDF volume n. --skip companion -> None (no index). Otherwise ONLY the
    index-vol-n.typ this build's companion step wrote into od/; missing -> build fails. Never reads companion/."""
    if not do_comp: return None
    p = pathlib.Path(od) / f"index-vol-{n}.typ"
    if not p.exists(): sys.exit(f"FAILED: companion step did not write {p} (no stale fallback to companion/)")
    return p

def is_invalid_host(url):
    """QC N5-2: RFC 2606 reserved TLD: host 'invalid' or '*.invalid', case-insensitive."""
    from urllib.parse import urlsplit
    h = (urlsplit(url).hostname or "").lower().rstrip(".")
    return h == "invalid" or h.endswith(".invalid")

def companion_env(base_url):
    """Environment for the companion/ scripts: BASE_URL is the site base for absolute reader links (QC N2)."""
    return {**os.environ, "BASE_URL": base_url.rstrip("/")}

def run_companion(comp, od, txt, base_url):
    (pathlib.Path(od) / "companion.md").unlink(missing_ok=True)   # never ship a stale one
    env = companion_env(base_url)
    run([sys.executable, str(comp / "build_index.py"), str(od)], env=env)
    run([sys.executable, str(comp / "build_companion.py"), str(od), str(txt)], env=env)
    ship_companion(comp, od)

def ship_companion(comp, od):
    """QC R2a: put THIS build's companion.md into od/ right after generation. If build_companion.py already wrote
    od/companion.md (AI Stream's out/ change) that file is kept; otherwise copy the fresh companion/ output.
    Call only after run_companion removed od/companion.md and regenerated."""
    shipped, fresh = pathlib.Path(od) / "companion.md", pathlib.Path(comp) / "companion.md"
    if shipped.exists():   # run_companion deleted any old one, so this was written in this build
        print("[companion] written into out/ by build_companion.py"); return shipped
    if not fresh.exists(): sys.exit("FAILED: companion step produced no companion.md")
    shutil.copy(fresh, shipped); print("[companion] copied companion/companion.md into out/ (fallback)"); return shipped

def make_parser():
    ap = argparse.ArgumentParser()
    ap.add_argument("book"); ap.add_argument("--out", default=str(ROOT / "out"))
    ap.add_argument("--version"); ap.add_argument("--override"); ap.add_argument("--rules")
    ap.add_argument("--vol-pages", type=int, default=400)
    ap.add_argument("--review-only", action="store_true"); ap.add_argument("--strict", action="store_true",
                    help="stop if headings-review has anomalies and no override")
    ap.add_argument("--skip", default="", help="comma list: pdf,calibre,epubcheck,companion")
    ap.add_argument("--require-base-url", action="store_true",
                    help=f"fail (exit 1) if no --base-url/BASE_URL is given or it resolves to the placeholder {DEFAULT_BASE_URL} (QC R2b)")
    ap.add_argument("--base-url", default=None, type=_base_url_arg,
                    help="site base URL (canonical host, written to book.json). Order: --base-url, BASE_URL env, "
                         f"{DEFAULT_BASE_URL} with a warning. --base-url and BASE_URL must agree if both set.")
    return ap

def main():
    ap = make_parser()
    a = ap.parse_args(); skip = set(filter(None, a.skip.split(",")))
    try: a.base_url = resolve_base_url(a.base_url, require=a.require_base_url)
    except ValueError as e: sys.exit(f"FAILED: {e}")
    print(f"[base_url] {a.base_url}")
    t0 = time.time(); txt = pathlib.Path(a.book).resolve()
    rp = pathlib.Path(a.rules) if a.rules else txt.with_suffix(".rules.json")   # book rules: --rules, else <stem>.rules.json
    rules = json.loads(rp.read_text()) if a.rules or rp.exists() else None
    if rules: print(f"[rules] {rp}")
    ov = pathlib.Path(a.override) if a.override else txt.parent / "headings.override.json"
    forced = {int(c["line"]): c.get("title", "") for c in json.loads(ov.read_text())["chapters"]} if ov.exists() else None
    src_text, removed = clean_citations(txt.read_text(encoding="utf-8"))
    front, raw = split_text(src_text, rules, forced)
    chs = to_markdown(raw, rules)
    for c in chs: c["volume"] = 1
    m = meta_for(txt, front, a); od = pathlib.Path(a.out) / m["id"]
    if od.exists(): shutil.rmtree(od)
    (od / "chapters").mkdir(parents=True); (od / "html").mkdir(); (od / "build").mkdir()
    rep, an = review(chs)
    parts = [c for c in chs if c.get("part")]
    rep += (f"\n\n## Headings: PART labels and numbering (QC F1, F3)\n\n"
            f"- {len(parts)} PART lines kept as a small `part-label` above their chapter heading (not a TOC level).\n"
            "- Chapter headings render as `Chapter N · Title`, section headings as `N.M Title`; ids unchanged (`ch-NNN`, `ch-NNN-sMM`).\n"
            "- book.json / chapters.json `title` stays the bare title; store word counts exclude the added labels/numbers.\n\n"
            + "".join(f"- L{c['part']['line']}  {c['part']['text']}  → `{c['id']}`\n" for c in parts))
    arts = scan_artifacts(src_text)
    if removed:
        from collections import Counter
        rc_ = Counter(x["match"] for x in removed)
        rep += (f"\n\n## Cleanup: file-citation artifacts removed at build time ({len(removed)})\n\nSource file is untouched.\n\n"
                + "".join(f"- `{k}` x{v}\n" for k, v in rc_.items()) + "\n"
                + "".join(f"- L{x['line']}  `{x['match']}`  ({x['kind']})\n" for x in removed))
    if arts:
        from collections import Counter
        cnt = Counter(x["match"] for x in arts)
        rep += (f"\n\n## Warnings: source artifacts ({len(arts)})\n\nFilename/page-footer strings found in the source text. "
                "Source is not edited; they appear in all outputs until the author removes them.\n\n"
                + "".join(f"- `{k}` x{v}\n" for k, v in cnt.most_common()) + "\n"
                + "".join(f"- L{x['line']}  `{x['match']}`  …{x['context']}\n" for x in arts))
    (od / "headings-review.md").write_text(rep)
    print(f"[detect] {len(chs)} chapters, {sum(len(c['sections']) for c in chs)} sections, {len(an)} anomalies, {len(arts)} artifact warnings, {len(removed)} citations removed "
          f"(override: {'yes' if forced else 'no'}) -> {od/'headings-review.md'}")
    if a.review_only or (a.strict and an and not forced): sys.exit(0 if a.review_only else 2)
    T["detect"] = time.time() - t0

    # measure real typeset pages per chapter (one Typst pass of the whole book, same 6x9 template)
    tmpl = ROOT / "style/book.typ"; tmpl = tmpl if tmpl.exists() else ROOT / "pipeline/default.typ"
    if "pdf" not in skip:
        t = time.time(); mm = od / "build/measure.md"; mt = od / "build/measure.typ"
        mm.write_text(yaml_meta(m) + "\n\n".join(c["md"] for c in chs), encoding="utf-8")
        run(["pandoc", str(mm), "-t", "typst", "-s", f"--template={tmpl}", "-V", "volume=1", "-V", "volumes=1", "-o", str(mt)])
        mt.write_text(mt.read_text() + '\n#context [#metadata((starts: query(heading.where(level: 1, outlined: true)).map(h => h.location().page()), end: here().page())) <chpages>]\n')
        r = subprocess.run(["typst", "query", str(mt), "<chpages>", "--field", "value", "--one"], capture_output=True, text=True, check=True)
        q = json.loads(r.stdout); st = q["starts"] + [q["end"] + 1]
        assert len(q["starts"]) == len(chs), (len(q["starts"]), len(chs))
        for i, c in enumerate(chs): c["print_pages"] = st[i + 1] - st[i]
        T["measure"] = time.time() - t; key = "print_pages"
    else: key = "est_pages"
    if rules and rules.get("volume_start_lines"):   # the book chose its breaks (e.g. at PART lines)
        try: assign_volumes_at(chs, rules["volume_start_lines"])
        except ValueError as e: sys.exit(f"FAILED: {e}")
    else: assign_volumes(chs, a.vol_pages, key)

    # chapters + chapters.json
    cj = []
    for c in chs:
        f = f"chapters/{c['id']}.md"; (od / f).write_text(c["md"], encoding="utf-8")
        cj.append({k: c[k] for k in ("id", "title", "order", "words", "est_pages", "volume")} | {"print_pages": c.get("print_pages"), "file": f})
    (od / "chapters.json").write_text(json.dumps(cj, indent=1, ensure_ascii=False))
    pages = sum(c["est_pages"] for c in chs)

    css = next((p for p in [ROOT / "style/book.css", ROOT / "style/epub.css"] if p.exists()), ROOT / "pipeline/default.css")
    vols = []
    for n in range(1, max(c["volume"] for c in chs) + 1):
        vc = [c for c in chs if c["volume"] == n]
        vols.append({"n": n, "first_chapter": vc[0]["id"], "last_chapter": vc[-1]["id"], "pages": sum(c.get("print_pages") or c["est_pages"] for c in vc), "est_pages": sum(c["est_pages"] for c in vc)})
    pre = {"id": m["id"], "version": m["version"], "title": m["title"], "subtitle": m["subtitle"], "author": m["author"],
           "phase": m["phase"], "language": m["language"], "pages": pages, "volumes": vols}
    (od / "book.json").write_text(json.dumps(pre, indent=1, ensure_ascii=False))
    cdir = od / "cover"; cdir.mkdir(exist_ok=True); rc = ROOT / "cover/render_cover.py"
    if rc.exists():
        t = time.time(); run([sys.executable, str(rc), str(od / "book.json"), "--out", str(cdir)])
        for v in vols: run([sys.executable, str(rc), str(od / "book.json"), "--volume", str(v["n"]), "--out", str(cdir)])
        T["covers"] = time.time() - t
    else:
        for p in (ROOT / "cover").glob("cover*.png") if (ROOT / "cover").exists() else []: shutil.copy(p, cdir)
    cover = cdir / "cover.png" if (cdir / "cover.png").exists() else None
    body = "\n\n".join(c["md"] for c in chs)
    full = od / "build/full.md"; full.write_text(yaml_meta(m) + body, encoding="utf-8")

    # EPUB
    epub = od / f"{m['id']}.epub"
    cmd = ["pandoc", str(full), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}", "--mathml",
           "--metadata", f"identifier=urn:ebook-press:{m['id']}:{m['version']}"]
    if cover: cmd.append(f"--epub-cover-image={cover}")
    _, T["epub"] = run(cmd)
    print(f"[epub] part labels placed above chapter headings: {fix_epub_part_labels(epub)}")
    if "epubcheck" not in skip:
        r = subprocess.run(EPUBCHECK + [str(epub)], capture_output=True, text=True)
        (od / "build/epubcheck.log").write_text(r.stdout + r.stderr)
        if r.returncode: sys.exit(f"epubcheck FAILED, see {od/'build/epubcheck.log'}")
        print("[epubcheck] OK")

    # HTML per chapter + search.json
    shutil.copy(css, od / "html/book.css")
    for i, c in enumerate(chs):
        nav = ['<nav class="chapnav"><a href="index.html">Contents</a>']
        if i: nav.append(f' · <a href="{chs[i-1]["id"]}.html">Previous</a>')
        if i + 1 < len(chs): nav.append(f' · <a href="{chs[i+1]["id"]}.html">Next</a>')
        nav = "".join(nav) + "</nav>"
        src = od / "build" / f"{c['id']}.md"
        src.write_text(yaml_meta({**m, "title": c["title"], "subtitle": ""}) + c["md"])
        run(["pandoc", str(src), "-s", "-o", str(od / f"html/{c['id']}.html"), "--css=book.css", "--mathml",
             "--metadata", f"pagetitle={c['title']} — {m['title']}", "-V", f"include-before={nav}", "-V", f"include-after={nav}"])
    toc = "".join(f'<li><a href="{c["id"]}.html">{html.escape(c["title"])}</a></li>' for c in chs)
    (od / "html/index.html").write_text(f'<!doctype html><html lang="{m["language"]}"><meta charset="utf-8"><title>{html.escape(m["title"])}</title>'
        f'<link rel="stylesheet" href="book.css"><body><h1>{html.escape(m["title"])}</h1><p>{html.escape(m["subtitle"])}</p><ol>{toc}</ol></body></html>')
    T["html"] = time.time() - t0 - sum(T.values())

    # companion (AI Stream, companion/*.py; same steps as companion/make.sh) — generated against this build's headings,
    # BEFORE the PDF volumes so index-vol-N.typ matches the current split.
    comp = ROOT / "companion"; do_comp = "companion" not in skip and (comp / "build_index.py").exists()
    if do_comp:
        t = time.time()
        for p in comp.glob("index-vol-*.typ"): p.unlink()   # stale volume indexes (generated files)
        # Provisional book.json (od was rmtree'd above, so nothing stale): build_companion.py reads base_url from it,
        # gets the same value as BASE_URL, and writes companion.md straight into od/. Replaced by the full book.json below.
        (od / "book.json").write_text(json.dumps({"id": m["id"], "version": m["version"], "title": m["title"], "language": m["language"],
                                                  "base_url": a.base_url, "provisional": True}, indent=1, ensure_ascii=False))
        run_companion(comp, od, txt, a.base_url)
        if (comp / "index.html").exists(): shutil.copy(comp / "index.html", od / "html/book-index.html")
        T["companion"] = time.time() - t

    # PDF volumes via Pandoc -> Typst
    nvol = len(vols)
    tmpl = ROOT / "style/book.typ"; tmpl = tmpl if tmpl.exists() else ROOT / "pipeline/default.typ"
    for v in vols:
        n = v["n"]
        if "pdf" in skip: continue
        vc = [c for c in chs if c["volume"] == n]
        vm = od / f"build/vol-{n}.md"
        vm.write_text(yaml_meta(m, f"phase: {json.dumps(m['phase'])}\n") + "\n\n".join(c["md"] for c in vc))
        ty = od / f"build/vol-{n}.typ"
        run(["pandoc", str(vm), "-t", "typst", "-s", f"--template={tmpl}", "-V", f"volume={n}", "-V", f"volumes={nvol}",
             "-V", "toc=true", "-V", "toc-depth=2", "-o", str(ty)])
        src = ty.read_text()
        cv = cdir / f"cover-vol-{n}.png"
        if cv.exists():
            shutil.copy(cv, od / "build" / cv.name)
            src = f'#page(width: 6in, height: 9in, margin: 0pt, header: none, footer: none, image("{cv.name}", width: 100%, height: 100%))\n' + src
        idx = pdf_index_for(od, n, do_comp)   # N5-1: only this build's out/ index, never companion/
        if idx: shutil.copy(idx, od / "build" / idx.name); src += f'\n#pagebreak()\n#include "{idx.name}"\n'
        ty.write_text(src)
        _, t = run(["typst", "compile", str(ty), str(od / f"{m['id']}-vol-{n}.pdf")]); T[f"pdf vol {n}"] = t
        v["pages"] = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(od / f"{m['id']}-vol-{n}.pdf")], capture_output=True, text=True).stdout).group(1))
    # Calibre
    if "calibre" not in skip:
        for fmt in ("azw3", "mobi"):
            _, T[fmt] = run(["ebook-convert", str(epub), str(od / f"{m['id']}.{fmt}")],
                             env={**os.environ, "PYTHONPATH": "/usr/lib/python3/dist-packages"})  # avoid pip lxml clash

    # book.json — file entries per CONTRACT v0
    files = []
    BUYER = {"epub", "pdf", "azw3", "mobi", "companion"}
    def add(fmt, p, vol=None, chapter=None, variant=None):
        if not p.exists() or BUILD_ONLY.fullmatch(p.name): return   # build files: never in book.json, no URL/signed link
        e = {"variant": variant}
        files.append(e | {"format": fmt, "volume": vol, "chapter_id": chapter, "path": str(p.relative_to(od)),
                      "bytes": p.stat().st_size, "sha256": sha(p),
                      "r2_key": f"books/{m['id']}/{m['version']}/{p.relative_to(od)}",
                      "access": "buyer" if fmt in BUYER else "public"})
    add("epub", epub); add("azw3", od / f"{m['id']}.azw3"); add("mobi", od / f"{m['id']}.mobi")
    for v in vols: add("pdf", od / f"{m['id']}-vol-{v['n']}.pdf", v["n"])
    for c in chs: add("html", od / f"html/{c['id']}.html", chapter=c["id"])
    add("html", od / "html/book-index.html", chapter="index")
    add("chapters", od / "chapters.json")
    p = ROOT / "companion" / "index.json"
    if p.exists(): shutil.copy(p, od / "index.json"); add("index", od / "index.json")
    if do_comp: add("companion", od / "companion.md")   # shipped by run_companion from THIS build only (R2)
    else: (od / "companion.md").unlink(missing_ok=True)   # --skip companion: no companion file, no entry
    for p in sorted(cdir.glob("cover*.png")):
        if re.fullmatch(r"cover(-vol-\d+)?(-thumb)?\.png", p.name): add("cover", p, int(re.search(r"-vol-(\d+)", p.name).group(1)) if "-vol-" in p.name else None, variant="thumb" if p.stem.endswith("-thumb") else "full")
    try: base_url = validate_base_url(a.base_url)
    except ValueError as e: sys.exit(f"FAILED: book.json {e}")
    book = {"id": m["id"], "version": m["version"], "title": m["title"], "subtitle": m["subtitle"], "author": m["author"],
            "phase": m["phase"], "language": m["language"], "pages": pages,
            "base_url": base_url, "volumes": vols, "files": files}
    (od / "book.json").write_text(json.dumps(book, indent=1, ensure_ascii=False))
    if do_comp:   # R2: shipped companion must match book.json base_url
        bad = check_shipped_companion(od, base_url)
        if bad: sys.exit("FAILED: shipped companion.md does not match book.json base_url " + base_url + ":\n  " + "\n  ".join(bad))
        print(f"[host] shipped companion.md links all start with {base_url}/")
    if do_comp:
        r = subprocess.run([sys.executable, str(comp / "check_links.py"), str(od)], capture_output=True, text=True)
        (od / "build/check_links.log").write_text(r.stdout + r.stderr)
        print("[links] " + (r.stdout.strip().splitlines() or ["(no output)"])[-1])
        if r.returncode: sys.exit(f"check_links FAILED, see {od/'build/check_links.log'}")
    T["total"] = time.time() - t0
    print(f"[done] {m['id']} v{m['version']}: {pages} pages, {len(vols)} volumes, {len(files)} files -> {od}")
    print("[timing] " + ", ".join(f"{k} {v:.1f}s" for k, v in T.items()))

if __name__ == "__main__": main()
