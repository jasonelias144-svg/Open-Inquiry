"""Read a local meeting handoff or list open meetings in a specified repository."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote


def api(repo, path, *options):
    return subprocess.check_output(
        ["gh", "api", f"repos/{repo}/{path}", *options], text=True
    )


def rows(repo, path):
    records = api(repo, path, "--paginate", "--jq", ".[] | @json")
    return [json.loads(line) for line in records.split("\n") if line]


def handoff(minutes):
    """Read the top-level metadata bullet and its indented continuation."""
    lines = minutes.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("## "):
            break
        match = re.match(r"^[-*] +\*\*Next handoff:?\*\*(.*)$", line, re.I)
        if match:
            block = [match[1].lstrip(": ").rstrip()]
            for rest in lines[index + 1:]:
                if rest.strip() and not rest.startswith((" ", "\t")):
                    break
                block.append(rest)
            return "\n".join(block).strip("\n ")
    return ""


def meeting_handoff(repo, pr):
    prefix = "minutes/" + pr["head"]["ref"].removeprefix("meeting/") + "-"
    files = rows(repo, f"pulls/{pr['number']}/files?per_page=100")
    paths = [
        f["filename"] for f in files
        if f["filename"].startswith(prefix) and f["filename"].endswith(".md")
        and f["status"] != "removed"
    ]
    if len(paths) != 1:
        return "See thread (could not identify one minutes file)."
    if ".." in paths[0].split("/"):
        return "See thread (unexpected minutes path)."
    path = quote(paths[0])
    minutes = api(repo, f"contents/{path}?ref={pr['head']['sha']}",
                  "-H", "Accept: application/vnd.github.raw+json")
    return handoff(minutes) or "See thread (no handoff recorded at the top of the minutes)."


def remote(repo):
    pulls = rows(repo, "pulls?state=open&per_page=100")
    questions = rows(repo, "issues?state=open&labels=question&per_page=100")
    sections = []
    for pr in pulls:
        if pr["head"]["ref"].startswith("meeting/"):
            sections.append(f"{pr['title']}\n{pr['html_url']}\n{meeting_handoff(repo, pr)}")
    print("\n\n".join(sections) or "No open meeting PRs.")
    print("\nOpen questions")
    links = [f"{q['title']}\n{q['html_url']}" for q in questions if "pull_request" not in q]
    print("\n".join(links) or "None.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--file", type=Path, help="read a local Markdown file offline")
    mode.add_argument("--repo", help="owner/repository for read-only GitHub CLI access")
    args = parser.parse_args()
    if args.file is not None:
        try:
            notes = args.file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            parser.error(str(error))
        print(handoff(notes) or "No handoff recorded at the top of the minutes.")
        return
    if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+", args.repo):
        parser.error("Expected owner/repository")
    if args.repo.split("/")[1] in (".", ".."):
        parser.error("Invalid repository name")
    remote(args.repo)


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError:
        sys.exit("Remote mode needs the GitHub CLI (gh) on PATH.")
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
