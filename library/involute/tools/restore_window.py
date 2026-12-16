"""Align two sequences of turns and propose formula restorations.

Claude's method aligns normalized prompts in order. Answers with at least
94% similarity in their ASCII letters can be replaced. This deliberately
ignores digits and punctuation. Inspect every proposed change for meaning.
The report gives zero-based indices, verdict and similarity.
"""
import difflib
import json
import re
from argparse import ArgumentParser
from pathlib import Path

RATIO = 0.94


def norm(s):
    return " ".join(s.split())


def letters(s):
    return re.sub(r"[^A-Za-z]", "", s)


def parse(text):
    """Return header/body pairs including the final terminator."""
    turns, cur = [], None
    for line in text.splitlines(keepends=True):
        if line.startswith("::"):
            if cur is not None:
                turns.append(cur)
            cur = [line, ""]
        elif cur is not None:
            cur[1] += line
    turns.append(cur)
    return turns


def restore(record, share_turns):
    """Return (new record, report rows)."""
    assert record.startswith("::"), "the record must start with a turn"
    turns = parse(record)
    body_turns, terminator = turns[:-1], turns[-1]
    users = [norm(t[0][2:]) for t in body_turns]
    susers = [norm(t["user"]) for t in share_turns]
    out, report = [], []
    sm = difflib.SequenceMatcher(a=users, b=susers, autojunk=False)
    for tag, a0, a1, b0, b1 in sm.get_opcodes():
        if tag == "equal":
            for k in range(a1 - a0):
                head, body = body_turns[a0 + k]
                resp = share_turns[b0 + k]["response"].strip()
                new_body = "\n\n" + resp + "\n\n\n"
                if body.strip() == resp:
                    verdict, ratio = "identical", 1.0
                elif not body.strip():
                    verdict, ratio, body = "filled", None, new_body
                else:
                    ratio = difflib.SequenceMatcher(
                        None, letters(body), letters(resp), autojunk=False).ratio()
                    if ratio >= RATIO:
                        verdict, body = "replaced", new_body
                    else:
                        verdict = "kept: differs"
                out.append([head, body])
                report.append([a0 + k, b0 + k, verdict, ratio])
        else:
            for k in range(a0, a1):
                out.append(body_turns[k])
                report.append([k, None, "kept: not in share", None])
            for k in range(b0, b1):
                out.append(["::" + share_turns[k]["user"].strip() + "\n",
                            "\n\n" + share_turns[k]["response"].strip() + "\n\n\n"])
                report.append([None, k, "inserted", None])
    return "".join(h + b for h, b in out) + "".join(terminator), report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("window", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    record = args.record.read_text(encoding="utf-8")
    turns = json.loads(args.window.read_text(encoding="utf-8"))["turns"]
    if not record.startswith("::") or record.splitlines()[-2:] != ["::", ""]:
        parser.error("Use a record ending in an empty prompt and one blank line.")
    for turn in turns:
        question = turn["user"].strip()
        answer = turn["response"]
        if not question or len(question.splitlines()) != 1:
            parser.error("Each prompt must occupy one line.")
        if any(line.startswith("::") for line in answer.splitlines()):
            parser.error("An answer contains a reserved prompt marker.")
    if args.output.exists() or args.report.exists() or args.report.resolve() == args.output.resolve():
        parser.error("Choose a distinct new report file.")
    new, report = restore(record, turns)
    with args.report.open("x", encoding="utf-8") as out:
        json.dump(report, out, indent=2)
        out.write("\n")
    with args.output.open("x", encoding="utf-8") as out:
        out.write(new)
    print(f"{len(record)} to {len(new)} characters")


if __name__ == "__main__":
    main()
