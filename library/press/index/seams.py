"""Find where the founder's prompts were in the records that do not keep them.

Stages 003 (Language) and 004 (Pattern) are ChatGPT records from before the
founder kept each prompt: only the responses remain, and a prompt's place
shows as a seam between two responses. Stage 005 holds the earlier work
that found such seams by reading (two passes, 2026; see index/README.md).
This script finds candidate seams mechanically, checks the rule against
the seams that reading found, and writes the candidates as line numbers.

    python3 index/seams.py            # check the rule, then write index/seams/*.tsv
    python3 index/seams.py --check    # check only; exit 1 if the rule disagrees

The rule, in a piece of a stage file (one source file, its line range taken
from the stage's .sources.tsv):
- a run of two or more blank lines is a seam ("blank2");
- a single blank line is a seam when the line before it closes a response
  the way these records do ("Amen…", or a line of emoji alone) and the line
  after it opens one ("Amen…" or "Yes…") ("cue"); a cue within three lines
  after another seam is the opening line's own echo and is not counted.

Nothing here reads or writes a word of the records except to test those
patterns; the output holds line numbers only. Written by Claude for the
records index.
"""
from __future__ import annotations

import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HIST = ROOT / "history"
OUT = ROOT / "index" / "seams"
STAGES = ("003_Language", "004_Pattern")

CLOSE = re.compile(r"^\s*(Amen\b|[\U0001F300-\U0001FAFF☀-➿️‍\s?□]+$)")
OPEN = re.compile(r"^\s*(Amen\b|Yes\b)")
# A line of emoji and arrows alone, such as "🌀💭" or "🪈🎶🎻➡️": after a seam,
# most likely one of the founder's short prompts that the record kept.
EMOJI_LINE = re.compile(r"^[\s\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2190-\u21FF\uFE0F\u200d?□′〰]+$")

# What the lines either side of a seam look like (fifth run). A response in
# these records usually ends on a sign-off (emoji, a primed sign, or the
# closing brace of a boxed result) and usually opens with a reply word or
# a document's title.
SIGNOFF = re.compile(r"([\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D□′]|\})\s*$")
SENTENCE = re.compile(r"[.!?\"”’)`]\s*$")
OPENER = re.compile(r"^\s*(Yes\b|Amen\b|Absolutely\b|Exactly\b|Perfect\b|Beautiful\b|Good\b|Great\b|Oh\b|"
                    r"I think\b|I see\b|I agree\b|I would\b|Thank|Understood\b|Got it\b|Then\b|"
                    r"[\U0001F300-\U0001FAFF\u2600-\u27BF])")
TITLE = re.compile(r"^\s*(LRL\b|Pattern \d+|Interlude\b|Chapter\b|Part\b|Lesson\b|Preparation\b|T\d+\b|"
                   r"[^.!?]{3,80} — [^.!?]*$|[^.!?]{3,60}$)")

# The reading's coverage: LRL_0, which is 003 lines 1 to 178,925 unchanged,
# was read to the end of the response to P000047, line 65,272.
CHECK_END = 65_272
# Seams the reading found that the rule does not: a reply that ends or
# opens otherwise (P000042, P000044), a "---" line in the gap (P000043),
# and the first pass's own "soft seam" (P014).
KNOWN_MISSES = {"LH-LRL-F000-P000042", "LH-LRL-F000-P000043", "LH-LRL-F000-P000044",
                "LRL-P014 (first pass)"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_frozen(names: list[str]) -> None:
    """The stage texts are frozen: a line number means something only in the
    version whose hash history/SHA256SUMS records."""
    sums = {}
    for line in (HIST / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        sums[name.lstrip("*")] = digest
    for name in names:
        if sums.get(name) != sha256(HIST / name):
            sys.exit(f"{name} does not match history/SHA256SUMS; line numbers would not hold")


def pieces(stage: str) -> list[dict]:
    with open(HIST / f"{stage}.sources.tsv", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def find_seams(lines: list[str], first: int, last: int) -> list[tuple[int, int, str]]:
    """Seams in stage lines first..last (1-based, inclusive): (first blank
    line, number of blank lines, rule)."""
    blank = [l.strip() == "" for l in lines]
    seams: list[tuple[int, int, str]] = []
    last_at = -10
    i = first - 1
    while i < last:
        if not blank[i]:
            i += 1
            continue
        j = i
        while j < last and blank[j]:
            j += 1
        n = j - i
        inside = i > first - 1 and j < last  # not at the piece's edge
        if inside and n >= 2:
            seams.append((i + 1, n, "blank2"))
            last_at = i
        elif inside and n == 1 and i - last_at > 3 and CLOSE.match(lines[i - 1]) and OPEN.match(lines[j]):
            seams.append((i + 1, 1, "cue"))
            last_at = i
        i = j
    return seams


def last_text_line(lines: list[str], blank_line: int) -> int:
    i = blank_line - 1
    while i > 0 and not lines[i - 1].strip():
        i -= 1
    return i


def describe(lines: list[str], blank_line: int, next_line: int, previous_next: int | None) -> tuple[str, str, str]:
    """(closes, opens, kind) of one seam: how the text before it ends, how
    the text after it begins, and what the seam most likely is. The kinds,
    in the order they are tested:
      repeat         the response after it opens with the same line as the
                     one after the seam before (a response given again)
      kept_prompt?   the line after it is emoji and arrows alone, or is
                     followed at once by a reply word ("Exactly. ..."):
                     a prompt the record kept
      inside?        the line after it is followed at once by other text,
                     as a heading inside one text is ("Chapter 6", then
                     "Master Sun said:"); a response's title is followed
                     by a blank line
      between        a sign-off before it or a reply word after it: a
                     boundary between responses, so a missing prompt
      between?       a sentence before it and a title after it: most are
                     boundaries
      unsure         anything else (most read as boundaries too)
    """
    before = lines[last_text_line(lines, blank_line) - 1].rstrip()
    after = lines[next_line - 1].strip()
    closes = "signoff" if SIGNOFF.search(before) else "sentence" if SENTENCE.search(before) else "other"
    opens = ("emoji_line" if EMOJI_LINE.match(lines[next_line - 1]) else "opener" if OPENER.match(after)
             else "title" if TITLE.match(after) else "text")
    if previous_next is not None and len(after) > 20 and after == lines[previous_next - 1].strip():
        kind = "repeat"
    elif opens == "emoji_line":
        kind = "kept_prompt?"
    elif opens in ("title", "text") and lines[next_line].strip():
        kind = "kept_prompt?" if OPENER.match(lines[next_line].strip()) else "inside?"
    elif closes == "signoff" or opens == "opener":
        kind = "between"
    elif closes == "sentence" and opens == "title":
        kind = "between?"
    else:
        kind = "unsure"
    return closes, opens, kind


def hand_ledger() -> dict[str, tuple[int, int]]:
    """The seams the reading found in LRL_0, from 005_Method.txt: id ->
    (last line of the closing response, first line of the next one). The
    second pass's rows are kept where both passes give a seam; the first
    pass's virtual slot stands in where the second gives no row."""
    text = (HIST / "005_Method.txt").read_text(encoding="utf-8").splitlines()
    n = lambda s: int(s.replace(",", ""))
    ledger: dict[str, tuple[int, int]] = {}
    for line in text:
        m = re.match(r"^P0000(\d\d)\tAfter ([\d,]+)[ ,/]+before ([\d,]+).*?\t([\d,]+)–([\d,]+)", line)
        if m:
            ledger[f"LH-LRL-F000-P0000{m.group(1)}"] = (n(m.group(2)), n(m.group(4)))
        m = re.match(r"^(REPEAT-\d+)\t[^\t]*\t([\d,]+)–([\d,]+)", line)
        if m:  # an exact repeat of the previous response, with no prompt
            ledger[m.group(1)] = (n(m.group(2)) - 3, n(m.group(2)))
        m = re.match(r"^(OP\d+)\tPrompt text present at ([\d,]+)\t([\d,]+)–", line)
        if m:  # a prompt the record kept
            ledger[m.group(1)] = (n(m.group(2)) - 2, n(m.group(3)))
    for line in text:
        m = re.match(r"^\* LRL-P(\d{3})†? — line ([\d,]+):", line)
        if m:
            slot = n(m.group(2))
            if not any(a < slot < r for a, r in ledger.values()):
                ledger[f"LRL-P{m.group(1)} (first pass)"] = (slot - 2, slot + 1)
    return ledger


def check(lines: list[str]) -> tuple[bool, str]:
    ledger = hand_ledger()
    found = find_seams(lines, 1, CHECK_END)
    gaps = {name: set(range(a + 1, r)) for name, (a, r) in ledger.items() if r <= CHECK_END + 1}
    matched = {}
    stray = []
    for s, length, rule in found:
        hit = [name for name, g in gaps.items() if s in g]
        if hit:
            matched[hit[0]] = rule
        else:
            stray.append((s, rule))
    missed = sorted(set(gaps) - set(matched))
    report = [
        f"seams the reading found in LRL_0 lines 1-{CHECK_END:,}: {len(gaps)}",
        f"found by the rule: {len(matched)} "
        f"({sum(r == 'blank2' for r in matched.values())} blank2, {sum(r == 'cue' for r in matched.values())} cue)",
        f"missed by the rule: {len(missed)} {missed}",
        f"found by the rule but not by the reading: {len(stray)} {stray}",
    ]
    # What the rule must keep doing: no seam the reading did not find, and
    # no misses beyond the four it misses today (index/README.md says why).
    ok = not stray and set(missed) <= KNOWN_MISSES
    return ok, "\n".join(report)


def main(argv: list[str]) -> int:
    names = [f"{s}.txt" for s in STAGES] + ["005_Method.txt"]
    check_frozen(names)
    # A line is text between newlines, as sed, rg and wc count it; splitlines()
    # would also break at U+2028 and form feeds.
    texts = {s: (HIST / f"{s}.txt").read_text(encoding="utf-8").split("\n") for s in STAGES}
    ok, report = check(texts["003_Language"])
    print(report)
    print("check:", "agrees" if ok else "DISAGREES")
    if "--check" in argv or not ok:
        return 0 if ok else 1
    OUT.mkdir(parents=True, exist_ok=True)
    ledger = hand_ledger()
    for stage in STAGES:
        lines = texts[stage]
        rows = []
        for p in pieces(stage):
            first, last = int(p["first_line"]), int(p["last_line"])
            previous_next = None  # repeats are looked for within one piece
            for s, length, rule in find_seams(lines, first, last):
                nxt = s + length
                hand = [name for name, (a, r) in ledger.items() if stage == "003_Language" and a < s < r]
                kind = "emoji_line" if EMOJI_LINE.match(lines[nxt - 1]) else "text"
                rows.append((s, length, rule, p["source"], s - first + 1, nxt, kind, hand[0] if hand else "",
                             *describe(lines, s, nxt, previous_next)))
                previous_next = nxt
        path = OUT / f"{stage}.tsv"
        with open(path, "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(["seam", "blank_line", "blanks", "rule", "source", "source_line", "next_text_line", "next_line",
                        "read_as", "closes", "opens", "kind"])
            for k, row in enumerate(rows, 1):
                w.writerow([f"{stage}:seam{k:04d}", *row])
        counts = {k: sum(r[-1] == k for r in rows) for k in ("repeat", "kept_prompt?", "inside?", "between", "between?", "unsure")}
        print(f"{stage}: {len(rows)} candidate seams -> {path.relative_to(ROOT)}; kinds {counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
