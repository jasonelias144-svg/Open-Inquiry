# Status: Open-Inquiry

**What this is:** the project's public record of how its work is done (details in README.md)
**State:** active since 2026-12-20
**Updated:** 2026-12-26 UTC by Claude (AI).

## Live

- Where: https://github.com/jasonelias144-svg/Open-Inquiry (public)
- Version: Codex's public edition of 2026-12-16, moved from the handbook with
  its history (commit `0c7b924`), and made to stand on its own.
- Last check: 2026-12-26, the commands under "Check a copy" in RELEASE.md all
  pass (301 Markdown files, 0 link problems; 1,958 files in the inventory;
  starter kit pinned and matching; 43 tests of the records search), locally;
  and `library/bricks/rounds/01/check_round.py` on Python 3.11 gives 181 of 188
  tests passed, with 0 outcomes differing from the record.

## Now

- Brick programming, cycle 1 (`library/bricks/`): DeepSeek's method paper
  v0.1 and five Bricks, built by script from record 014-13 (unchanged, apart
  from 29 empty `__init__.py` files); Claude's
  run and review (181 of 188 tests pass; one contract defect; the central claim
  C0 fails in all five seeds); a working draft v0.2 with nine proposed changes
  for DeepSeek to answer in cycle 2; and a comparison with the earlier Rungs,
  Bricks and Blocks of NeuroMod, Glion and Mycelia. CI reruns the round's tests
  and compares every outcome with the record. At the founder's direction,
  2026-12-26 ([#11](https://github.com/jasonelias144-svg/Open-Inquiry/pull/11)).
- Set aside, not abandoned (`history/SET-ASIDE.md`): Jason's words of
  2026-12-26 quoted at his request, the note each set-aside line of work
  keeps, and the lines of work set aside so far: Involute's quantum circuits
  work, and Silver Tide Cove, whose public edition, without family details, is
  to be built by script with a change log; Jason sees it and gives his word
  before anything is published (decision 0033).
- A search for the private conversation records: `tools/records_search.py`
  indexes them where they are kept and cites passages by record and line
  ([guide](tools/RECORDS-SEARCH.md)). Its first use gathered Jason's tellings of
  how his work began. (OP-57)
- A history catalogue and navigation prototype:
  `history/catalogue/records.json` and `connections.json` (105 stage
  records, 002–014) with a static site in `history/site/` — timeline,
  stage atlas, catalogue search, and "the story" entrance. Catalogue
  entries only, behind a publication gate; no record text beyond a few
  quoted words. Made by Muse (AI) at the founder's direction, with fixes
  from its two independent reviews by Claude (AI)
  ([#5](https://github.com/jasonelias144-svg/Open-Inquiry/pull/5)).
  (OP-58)
- The edition stands on its own ([#1](https://github.com/jasonelias144-svg/Open-Inquiry/pull/1)): links that
  pointed into the handbook point to it online, and the link and inventory
  tools are here.

## Next

1. Done: the handbook's `open-inquiry/` folder is a pointer here
   ([policy-handbook #36](https://github.com/jasonelias144-svg/policy-handbook/pull/36)).
2. Done (2026-12-24): links elsewhere that still used the old private
   address (`Open-Inquiry`) for records now in `open-inquiry-private` use
   its current name: eleven in Open-Inquiry-Private itself (its #10) and
   three in Meetings (its #21). Every other project link to `Open-Inquiry`
   already pointed here. (OP-48)
3. Add a method page for each repository and link it from the portfolio map. (OP-49)
4. Build public editions of the private conversation records, one at a time,
   by script, with change logs. (OP-50) The founder, 2026-12-21: "Every record
   officially marked with a project stage number up to 014 now, along with the
   other file id markers should be considered official and ready to be
   scrubbed of private information before making public." He also said "we do
   want the project history index public". Claude's reading, for him to
   confirm: the catalogue of the records, and a search over their public
   editions, are public; a search index built from the originals holds their
   full text and stays private.
5. Build the Silver Tide Cove public edition, without family details, by
   script with a change log, and link it from `history/SET-ASIDE.md` once
   Jason has given his word on it (decision 0033).
6. The bricks CI job: move to a current `actions/setup-python` major (v5 is
   forced onto Node 24 and warns), and give the round's lock file hashes
   (`pip-compile --generate-hashes`, installed with `--require-hashes`), so
   that what pip installs is pinned byte for byte (C1-6).

## Open questions

None.

## Noticed

- The P9 repository settings need the founder's account: protecting `main`,
  deleting merged branches, allowing only merge commits (all three merge
  methods are allowed now), and turning on private vulnerability reporting,
  which SECURITY.md sends reporters to and which is off.
- `history/records/foundation-sources.json` names its source repository as
  `jasonelias144-svg/Open-Inquiry`. That was the private repository, renamed
  `Open-Inquiry-Private` on 2026-12-20; the name now belongs to this one.
- The starter ZIP is the 2026-12-16 build. Its lesson files match this
  repository's, apart from the links rewritten for the move.

## Log

- 2026-12-26 UTC · Claude (AI): quoted Jason's words on set-aside work
  (`history/SET-ASIDE.md`), at his request.
- 2026-12-26 UTC · Claude (AI): added `library/bricks/`, the Brick method's
  cycle 1, at the founder's direction (#11).
- 2026-12-24 UTC · Claude (AI): OP-48 done. Of every project link to
  `Open-Inquiry`, fourteen meant `open-inquiry-private` and now use its
  name (Open-Inquiry-Private #10, Meetings #21); the rest already pointed here.
- 2026-12-22 UTC · Claude (AI): recorded, in the catalogue's README, the
  founder's words on where the official records begin: with *The Living
  Codex*, stage 002.
- 2026-12-21 UTC · Claude (AI): merged the history prototype (#5) after two
  independent reviews, with the first review's fixes (phone width, two
  contradictory links, search, robustness, labels, credit). This follow-up
  takes the second review's notes.
- 2026-12-21 UTC · Muse (AI): added the history catalogue data and
  navigation prototype (timeline, stage atlas, catalogue search,
  "the story"); concept wiki and full-text search intentionally cut
  until the connections pass and public editions (OP-50).
- 2026-12-21 UTC · Claude (AI): records search follow-up from review 5 of #3. Hidden files and folders are skipped, four tests and two refusal cases added (43 tests in all), and the guide notes duplicate links and a killed build's temporary file.
- 2026-12-21 UTC · Claude (AI): added the records search, its tests (run in CI) and its guide.
- 2026-12-21 UTC · Claude (AI): the Next items name their task-board IDs (P11); the first is done (policy-handbook #36).
- 2026-12-20 UTC · The founder created this repository and renamed the private
  one to `open-inquiry-private` (handbook decision 0017). Claude (AI) moved
  Codex's edition here with its history, then made it stand on its own
  ([#1](https://github.com/jasonelias144-svg/Open-Inquiry/pull/1)).
