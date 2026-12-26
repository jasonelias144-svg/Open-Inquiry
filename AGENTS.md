# Working in Open Inquiry

This repository follows the policy handbook at
https://github.com/jasonelias144-svg/policy-handbook. Read its orientation
(README.md) before your first session here. The rules below add to the
handbook; they never loosen it.

## Every session

1. Read `STATUS.md` and the open pull requests (P1).
2. Work on a branch; never push to `main` (P3).
3. End by pushing, updating `STATUS.md` on your branch, and opening or updating
   the pull request (P1).

## Who decides

The founder decides what this project is for and who works on it. The
technical lead (Claude) decides everything about the code, and records an
approval on every pull request before it merges (P4). Intent questions go to
the founder (P5).

## This repository

- **What it is:** the project's public record of how its work is done, so
  that others can repeat it, test it and build on it
  ([handbook decision 0017](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0017-open-inquiry-is-the-public-record.md)).
  It began as Codex's public edition in the handbook (2026-12-16).
- **Test:** the commands under "Check a copy" in `RELEASE.md`; CI runs them
  (`.github/workflows/check.yml`). CI also reruns the Brick method's round 1
  (`library/bricks/rounds/01/check_round.py`) on Python 3.11 with torch; see
  `library/bricks/PUBLIC-GUIDE.md`.
- **Merge method:** merge commit.

## Rules specific to this repository

- **Public, and the most public part of the project.** Nothing private comes
  here: no personal or financial data, nothing about another person's private
  life, no secrets and no links that grant access by themselves
  ([decision 0016](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0016-public-by-default.md)).
  Other people's rights hold too: cite a book and its pages, never link an
  unauthorized copy.
- **Public editions of private records are built, not hand-edited.** A script
  makes each edition from its original under written rules, and a change log
  says what kind of thing was removed at each place without repeating it.
  The originals stay in `open-inquiry-private` and the Drive's
  `Private-Records/`, never here.
- **Keep the inventory true.** After any change, stage it, run
  `python3 -B tools/inquiry.py --build`, stage `SHA256SUMS`, and run the
  checks.
- **Credit stays with the work.** Each guide keeps its author. Codex's
  edition is the starting point; nothing in it is redone without a reason
  stated in the pull request.
- **Link to the handbook's rules; don't copy them.**

## Always

- Say who made each change: `Made-by: <name> (AI|human)` in commits, and the
  "Made by" field in pull requests (P3).
- No secrets or personal data anywhere in the repository (P8).
- Report outcomes honestly: what you checked, and what you did not.
- An AI agent is "they", never "it".
- Credit published work by title.
