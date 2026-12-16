"""Mark and verify turns in a dialogue with sender labels and inline prompts.

Original stage-specific check by Claude. Use demo.py for a synthetic example.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from queries import frozen  # noqa: E402  (the SHA256SUMS check)

ROOT = Path(__file__).resolve().parent.parent
STAGE = "008_Relation"
FIRST_MARKED = 11_629
PROMPT = re.compile(r"^🥷[:;]")
AGENT = re.compile(r"^(ChatGPT|Grok):\s*$")


def turns(lines: list[str]) -> list[dict]:
    starts = []
    for i in range(FIRST_MARKED - 1, len(lines)):
        if PROMPT.match(lines[i]):
            starts.append((i + 1, "founder"))
        elif m := AGENT.match(lines[i]):
            starts.append((i + 1, m.group(1)))
    out = []
    for k, (ln, who) in enumerate(starts):
        end = starts[k + 1][0] - 1 if k + 1 < len(starts) else len(lines)
        if who == "founder":
            # the prompt is its marker line and the lines straight after it,
            # up to the first blank (008:12,473 to 12,474); text after that,
            # before the next label, is a reply the record did not label
            last = ln
            while last < end and lines[last].strip():
                last += 1
            out.append({"speaker": "founder", "first": ln, "last": last})
            body = [j for j in range(last + 1, end + 1) if lines[j - 1].strip()]
            if body:
                out.append({"speaker": "unlabelled", "first": body[0], "last": body[-1]})
        else:
            body = [j for j in range(ln, end + 1) if lines[j - 1].strip()]
            out.append({"speaker": who, "first": body[0], "last": body[-1]})
    for t, row in enumerate(out, 1):
        row["turn"] = t
    return out


def check(lines: list[str], rows: list[dict], data: bytes) -> list[str]:
    problems = []
    text_lines = {i + 1 for i in range(FIRST_MARKED - 1, len(lines)) if lines[i].strip()}
    covered: set[int] = set()
    for r in rows:
        span = {j for j in range(r["first"], r["last"] + 1) if lines[j - 1].strip()}
        if covered & span:
            problems.append(f"turn {r['turn']} overlaps an earlier one")
        covered |= span
    if text_lines - covered:
        problems.append(f"text lines in no turn: {sorted(text_lines - covered)[:5]}")
    marked = {i + 1 for i in range(FIRST_MARKED - 1, len(lines)) if PROMPT.match(lines[i]) or AGENT.match(lines[i])}
    starts = {r["first"] for r in rows if r["speaker"] != "unlabelled"}
    if marked != starts:
        problems.append(f"marker lines and turn starts differ: {sorted(marked ^ starts)[:5]}")
    if any(PROMPT.match(l) for l in lines[:FIRST_MARKED - 1]):
        problems.append("a prompt marker before the first marked line")
    for r in rows:
        if r["speaker"] == "founder" and "\n".join(lines[r["first"] - 1:r["last"]]).encode("utf-8") not in data:
            problems.append(f"turn {r['turn']} not found verbatim")
    return problems


def main(argv: list[str]) -> int:
    data = frozen(STAGE)
    lines = data.decode("utf-8").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    rows = turns(lines)
    problems = check(lines, rows, data)
    counts = {s: sum(r["speaker"] == s for r in rows) for s in ("founder", "ChatGPT", "Grok", "unlabelled")}
    print(f"{STAGE}: {len(rows)} turns from line {FIRST_MARKED:,}: {counts}")
    if problems:
        print("\n".join(problems))
        return 1
    print("check: every marker starts one turn; every text line from the first marker in one turn; prompts verbatim")
    if "--check" in argv:
        return 0
    (ROOT / "index" / "turns").mkdir(parents=True, exist_ok=True)
    with open(ROOT / "index" / "turns" / f"{STAGE}.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["turn", "speaker", "first_line", "last_line"])
        for r in rows:
            w.writerow([f"{STAGE}:t{r['turn']:04d}", r["speaker"], r["first"], r["last"]])
    prompts = [k for k, r in enumerate(rows) if r["speaker"] == "founder"]
    with open(ROOT / "index" / "queries" / f"{STAGE}.tsv", "w", newline="") as f, \
            open(ROOT / "index" / "prompts" / f"{STAGE}.jsonl", "w", encoding="utf-8") as g:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["query", "prompt_first", "prompt_last", "response_first", "response_last", "piece", "flags", "speakers"])
        for q, k in enumerate(prompts, 1):
            nxt = prompts[q] if q < len(prompts) else len(rows)
            resp = rows[k + 1:nxt]
            p = rows[k]
            flags = "" if resp else "no_response"
            w.writerow([f"{STAGE}:q{q:04d}", p["first"], p["last"],
                        resp[0]["first"] if resp else "", resp[-1]["last"] if resp else "", "", flags,
                        ",".join(r["speaker"] for r in resp)])
            g.write(json.dumps({"id": f"{STAGE}:q{q:04d}:founder", "first_line": p["first"], "last_line": p["last"],
                                "text": "\n".join(lines[p["first"] - 1:p["last"]])}, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
