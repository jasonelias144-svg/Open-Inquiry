"""Number the queries of the stages that keep the founder's prompts.

In stages 005, 006, 007, 009 and 011 the founder's prompts are the lines
that begin with "::" (process/conversation-records.md). A query is a prompt
and the response that follows it, up to the next prompt. This script gives
each query an identifier, `<stage>:q<nnnn>`, and writes:

- index/queries/<stage>.tsv: one row per query, with the lines of its
  prompt and of its response, the piece it is in (from the stage's
  .sources.tsv, where there is one), and flags for a second look;
- index/prompts/<stage>.jsonl: the founder's prompts, exact, in order, one
  JSON object per prompt: {"id", "first_line", "last_line", "text"}.

    python3 index/queries.py           # check, then write
    python3 index/queries.py --check   # check only

What makes a prompt, the technical lead's rules (the founder may overturn
any of them; each case they touch is flagged):
- A prompt starts at a "::" line that is not inside another prompt.
- It is the run of "::" lines that starts there, with at most one blank
  line between them: a quotation pasted line by line, or a prompt and a
  link, is one prompt. The first line that does not begin with "::" is not
  part of it.
- The response runs from the next text line to the line before the next
  prompt, or to the end of the piece.
Flags (a second look, not a decision):
- `blanks_before:<n>`: not the usual two blank lines before the prompt;
- `blanks_after:<n>`: not the usual two blank lines between the prompt and
  the response (with one, the next paragraph may be the founder's own,
  left unmarked);
- `no_response`: the next prompt follows with no text between.

Corrections (index/corrections.tsv): a "::" line read as a response marked
by mistake is not a prompt; the file gives each such reading, its reason,
and who decided it.

A line is a line as `sed`, `rg` and `wc -l` count it: text between newline
characters. (Python's splitlines() would also break at U+2028 and form
feeds, which 001, 006 and 008 contain.)

The check: every "::" line belongs to exactly one prompt, unless a
correction reads it otherwise; the prompts' text is the stage's lines byte
for byte; and the texts are the frozen versions (history/SHA256SUMS).
Written by Claude for the records index.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HIST = ROOT / "history"
STAGES = ("005_Method", "006_Analysis", "007_Inquiry", "009_Strategy", "011_Opposites")


def frozen(stage: str) -> bytes:
    data = (HIST / f"{stage}.txt").read_bytes()
    sums = dict(reversed(l.split(maxsplit=1)) for l in (HIST / "SHA256SUMS").read_text().splitlines())
    if sums.get(f"{stage}.txt") != hashlib.sha256(data).hexdigest():
        sys.exit(f"{stage}.txt does not match history/SHA256SUMS")
    return data


def pieces(stage: str) -> list[tuple[int, int, str]]:
    path = HIST / f"{stage}.sources.tsv"
    if not path.exists():
        return []
    with open(path, newline="") as f:
        return [(int(r["first_line"]), int(r["last_line"]), r["source"]) for r in csv.DictReader(f, delimiter="\t")]


def piece_of(ps: list[tuple[int, int, str]], line: int) -> tuple[str, int]:
    for a, b, name in ps:
        if a <= line <= b:
            return name, b
    return "", 0


def corrections(stage: str) -> set[int]:
    """Lines of `stage` that a correction reads as a response, not a prompt."""
    path = ROOT / "index" / "corrections.tsv"
    with open(path, newline="") as f:
        return {int(r["line"]) for r in csv.DictReader(f, delimiter="\t")
                if r["stage"] == stage and r["reading"] == "response"}


def queries(lines: list[str], ps: list[tuple[int, int, str]], not_prompts: set[int] = frozenset()) -> list[dict]:
    lines = [("\0" + l if k + 1 in not_prompts else l) for k, l in enumerate(lines)]  # a corrected line no longer starts with "::"
    blank = [not l.strip() for l in lines]
    n = len(lines)
    found = []
    i = 0
    while i < n:
        if not lines[i].startswith("::"):
            i += 1
            continue
        last = i
        j = i + 1
        while j < n:
            if lines[j].startswith("::"):
                last = j
                j += 1
            elif blank[j] and j + 1 < n and lines[j + 1].startswith("::"):
                j += 1
            else:
                break
        after = 0
        j = last + 1
        while j < n and blank[j]:
            after += 1
            j += 1
        k = i - 1
        before = 0
        while k >= 0 and blank[k]:
            before += 1
            k -= 1
        found.append({"first": i + 1, "last": last + 1, "before": before, "after": after if j < n else 2})
        i = last + 1
    rows = []
    for q, p in enumerate(found):
        nxt = found[q + 1]["first"] if q + 1 < len(found) else n + 1
        piece, piece_end = piece_of(ps, p["first"])
        end = min(nxt - 1, piece_end) if piece_end else nxt - 1
        r0 = p["last"] + 1
        while r0 <= end and blank[r0 - 1]:
            r0 += 1
        r1 = end
        while r1 >= r0 and blank[r1 - 1]:
            r1 -= 1
        flags = []
        if p["before"] != 2 and p["first"] > 1:
            flags.append(f"blanks_before:{p['before']}")
        if p["after"] != 2 and not (q + 1 < len(found) and found[q + 1]["first"] == p["last"] + p["after"] + 1):
            flags.append(f"blanks_after:{p['after']}")
        if r0 > r1:
            flags.append("no_response")
        rows.append({**p, "q": q + 1, "piece": piece, "r0": r0 if r0 <= r1 else "", "r1": r1 if r0 <= r1 else "",
                     "flags": ",".join(flags)})
    return rows


def check(stage: str, lines: list[str], rows: list[dict], not_prompts: set[int]) -> list[str]:
    problems = []
    covered = set()
    for r in rows:
        span = set(range(r["first"], r["last"] + 1))
        if covered & span:
            problems.append(f"{stage}: prompts overlap at q{r['q']}")
        covered |= span
    marked = {i + 1 for i, l in enumerate(lines) if l.startswith("::")} - not_prompts
    if marked - covered:
        problems.append(f"{stage}: '::' lines in no prompt: {sorted(marked - covered)[:5]}")
    return problems


def main(argv: list[str]) -> int:
    problems = []
    out = {}
    for stage in STAGES:
        data = frozen(stage)
        lines = data.decode("utf-8").split("\n")
        if lines and lines[-1] == "":
            lines.pop()
        fixed = corrections(stage)
        rows = queries(lines, pieces(stage), fixed)
        problems += check(stage, lines, rows, fixed)
        # Exactness: the extracted text is the stage's own lines.
        for r in rows:
            text = "\n".join(lines[r["first"] - 1:r["last"]])
            if text.encode("utf-8") not in data:
                problems.append(f"{stage}: q{r['q']} text not found verbatim")
        out[stage] = (lines, rows)
        flagged = sum(1 for r in rows if r["flags"])
        print(f"{stage}: {len(rows)} queries, {sum(1 for l in lines if l.startswith('::'))} '::' lines"
              f" ({len(fixed)} read as a response), {flagged} flagged")
    if problems:
        print("\n".join(problems))
        return 1
    print("check: every '::' line in exactly one prompt; every prompt verbatim")
    if "--check" in argv:
        return 0
    (ROOT / "index" / "queries").mkdir(parents=True, exist_ok=True)
    (ROOT / "index" / "prompts").mkdir(parents=True, exist_ok=True)
    for stage, (lines, rows) in out.items():
        with open(ROOT / "index" / "queries" / f"{stage}.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(["query", "prompt_first", "prompt_last", "response_first", "response_last", "piece", "flags"])
            for r in rows:
                w.writerow([f"{stage}:q{r['q']:04d}", r["first"], r["last"], r["r0"], r["r1"], r["piece"], r["flags"]])
        with open(ROOT / "index" / "prompts" / f"{stage}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                text = "\n".join(lines[r["first"] - 1:r["last"]])
                f.write(json.dumps({"id": f"{stage}:q{r['q']:04d}:founder", "first_line": r["first"],
                                    "last_line": r["last"], "text": text}, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
