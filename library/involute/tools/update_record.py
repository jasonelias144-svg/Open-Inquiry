"""Apply a complete replacement window at the end of a text file.

Claude's suffix update method, adapted for separate input and output files.
The first prompt anchors the update within the last k prompts, where k is
the number of incoming turns. Each prompt occupies one line starting with
two colons. The empty prompt ends the file. Review the diff because a
repeated anchor can match a different question.
"""
import json
from argparse import ArgumentParser
from pathlib import Path

TERMINATOR = "::\n\n"


def norm(s):
    return " ".join(s.split())


def render_turns(turns):
    return "".join("::" + t["user"].strip() + "\n\n\n" + t["response"].strip() + "\n\n\n" for t in turns)


def update(record, turns):
    """Return the new record text."""
    body = record
    if body.endswith(TERMINATOR):
        body = body[: -len(TERMINATOR)]
    elif body.rstrip("\n").endswith("\n::"):
        body = body.rstrip("\n")[:-2]
    if not turns:
        return body + TERMINATOR
    first = norm(turns[0]["user"])
    starts = []
    pos = 0
    for line in body.splitlines(keepends=True):
        if line.startswith("::"):
            starts.append((pos, norm(line[2:])))
        pos += len(line)
    cut = None
    for p, user in starts[-len(turns):]:
        if user == first:
            cut = p
    if cut is not None:
        body = body[:cut]
    elif body and not body.endswith("\n\n\n"):
        body = body.rstrip("\n") + "\n\n\n"
    return body + render_turns(turns) + TERMINATOR


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("window", type=Path)
    parser.add_argument("output", type=Path)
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
    new = update(record, turns)
    with args.output.open("x", encoding="utf-8") as out:
        out.write(new)
    print(f"{len(record)} to {len(new)} characters")


if __name__ == "__main__":
    main()
