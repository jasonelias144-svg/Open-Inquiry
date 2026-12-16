"""Deterministic back-of-book index (v0). No network, no AI.
Usage: python3 companion/build_index.py out/<book-id>   -> companion/index.json
Reads <build>/chapters.json + chapter Markdown (headings carry {#id} anchors)."""
import json, re, sys, pathlib, collections
HERE = pathlib.Path(__file__).parent
EXCLUDE = re.compile(r"The_Living_Codex(\.txt)?", re.I)  # export artifact in source
HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*\{#([\w-]+)\}\s*$")
MAX_TERMS, MAX_ANCHORS = 650, 12
STOP = set("""a an the and or but if then so of to in on at by for with from as is are was were be been being it its this that these those
we you he she they i me my our your his her their them us not no nor do does did can will would should could may might must have has had
what which who whom when where why how all any each every some such than too very just also only own same other into over under again
there here more most less one two three see chapter part through within without between before after while because toward towards upon
itself themselves yourself ourselves himself herself something nothing everything anything someone everyone way ways thing things
become becomes becoming became begin begins make makes made making take takes taking come comes coming go goes going give gives
know knows knowing knew let lets keep keeps hold holds holding seem seems find finds found feel feels need needs use uses
many much few several often always never sometimes perhaps rather even still yet already almost instead whether either neither
first second third last new old good great small large whole true real like unlike same different certain kind sort part parts
now then today once twice here there where about above below across along among around beyond during except against
may might shall cannot can't don't isn't it's that's what's there's we're you're they're one's
art practice life living four five six seven eight nine ten final help name names moral social pair floor form forms plane morning
simple deep deeper inner outer living human small whole begin end ending note notes question questions answer step steps""".split())
STARTERS = {"The", "A", "An", "This", "That", "These", "Those", "When", "If", "In", "On", "And", "But", "Or", "As", "At",
            "We", "You", "It", "There", "Here", "Each", "Every", "What", "How", "Why", "Who", "Let", "So", "For", "To"}

def load_sections(root):
    chapters = sorted(json.loads((root / "chapters.json").read_text()), key=lambda c: c["order"])
    secs = []  # dict(id, chapter, heading, text, volume, level)
    for ch in chapters:
        cur = None
        for line in (root / ch["file"]).read_text(encoding="utf-8").splitlines():
            m = HEAD.match(line)
            if m:
                cur = {"id": m.group(3), "chapter": ch["id"], "heading": m.group(2), "text": [], "volume": ch["volume"],
                       "level": len(m.group(1))}
                secs.append(cur); continue
            if cur is None:
                cur = {"id": ch["id"], "chapter": ch["id"], "heading": ch["title"], "text": [], "volume": ch["volume"], "level": 1}
                secs.append(cur)
            cur["text"].append(line)
    for s in secs: s["text"] = EXCLUDE.sub(" ", "\n".join(s["text"]))
    return chapters, secs

CAP = re.compile(r"\b([A-Z][a-z'’]+(?:\s+(?:of|the|and|in|to)\s+|\s+)(?:[A-Z][a-z'’]+)(?:\s+[A-Z][a-z'’]+){0,2})\b")
WORD = re.compile(r"\b[a-z][a-z-]{3,}\b")

ADJ = re.compile(r"(ly|est|ful|ed|ic|ous|ive|able|ible|less|er)$")
EXTRA = set("broken enough leave remains turns hidden larger early open page position core function return quality time world beginning infinite ethical temporal distributed strategic sentence archetypal common forward immune long-term matters minds necessary preserve speak ultimate quiet hands".split())

def norm(p):
    w = p.split()
    while w and w[0] in STARTERS: w = w[1:]
    while w and w[-1].lower() in STOP: w = w[:-1]
    return " ".join(w)

def build(root):
    chapters, secs = load_sections(root)
    n = sum(1 for s in secs if s["level"] >= 2)  # N1: real sections only, not chapter-level h1s
    occ = collections.defaultdict(collections.Counter)   # term -> {sec idx: count}
    head_hit = collections.defaultdict(set)              # term -> sec idx whose heading contains it
    multi = set()
    for i, s in enumerate(secs):
        # 1) capitalised multi-word phrases in body
        for p in CAP.findall(s["text"]):
            t = norm(p)
            if len(t.split()) >= 2 and not all(x.lower() in STOP for x in t.split()):
                occ[t][i] += 1; multi.add(t)
        # 2) heading phrase itself (minus articles) and heading content words
        h = norm(re.sub(r"^(The )?Art of ", "", s["heading"]))
        if 2 <= len(h.split()) <= 4: occ[h][i] += 3; head_hit[h].add(i); multi.add(h)
        for w in WORD.findall(s["heading"].lower()):
            if w not in STOP: head_hit[w].add(i)
        # 3) body content words (only kept if they also head something)
        for w in WORD.findall(s["text"].lower()):
            if w not in STOP: occ[w][i] += 1
    # Merge case variants of multi-word phrases: lowercase body mentions count too
    lowtext = [s["text"].lower() for s in secs]
    score = {}
    for t in list(occ):
        k = len(occ[t])
        if t in multi:
            if k < 2 and not head_hit[t]: continue
            if k > n * 0.15: continue
            score[t] = 2.0 * k + 5 * len(head_hit[t]) + len(t.split())
        else:
            if ADJ.search(t) or t in EXTRA: continue
            hh = len(head_hit[t])
            if hh < 2 or k < 4 or k > n * 0.08 or sum(occ[t].values()) < 8: continue
            score[t] = 3.0 * hh + 0.5 * k
    # dedupe: drop a multi phrase that is a strict substring of a better-scored kept phrase covering same sections
    ranked = sorted(score, key=lambda t: (-score[t], t.lower()))
    kept, seen_lower = [], set()
    for t in ranked:
        if t.lower() in seen_lower: continue
        seen_lower.add(t.lower()); kept.append(t)
        if len(kept) >= MAX_TERMS: break
    order = {s["id"]: i for i, s in enumerate(secs)}
    terms = []
    for t in sorted(kept, key=lambda x: x.lower()):
        cand = sorted(occ[t], key=lambda i: (i not in head_hit[t], -occ[t][i], i))[:MAX_ANCHORS]
        terms.append({"term": t[0].upper() + t[1:] if t not in multi else t,
                      "anchors": [secs[i]["id"] for i in sorted(cand)]})
    return {"version": 0, "method": "deterministic-v0", "sections": n, "terms": terms}

if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1])
    idx = build(root)
    (HERE / "index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1))
    print(f"[index] {idx['sections']} sections -> {len(idx['terms'])} terms -> {HERE/'index.json'}")
