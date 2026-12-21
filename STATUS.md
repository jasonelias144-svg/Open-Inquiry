# Status: Open-Inquiry

**What this is:** the project's public record of how its work is done (details in README.md)
**State:** active since 2026-12-20
**Updated:** 2026-12-20 UTC by Claude (AI).

## Live

- Where: https://github.com/jasonelias144-svg/Open-Inquiry (public)
- Version: Codex's public edition of 2026-12-16, moved from the handbook with
  its history (commit `0c7b924`), and made to stand on its own.
- Last check: 2026-12-20, the commands under "Check a copy" in RELEASE.md all
  pass (275 Markdown files, 0 link problems; 1,814 files in the inventory;
  starter kit pinned and matching), locally and in CI.

## Now

- The edition stands on its own ([#1](https://github.com/jasonelias144-svg/Open-Inquiry/pull/1)): links that
  pointed into the handbook point to it online, and the link and inventory
  tools are here.

## Next

1. Done: the handbook's `open-inquiry/` folder is a pointer here
   ([policy-handbook #36](https://github.com/jasonelias144-svg/policy-handbook/pull/36)).
2. Update links elsewhere that still use the old private address
   (`Open-Inquiry`); those records are now in `open-inquiry-private`. (OP-48)
3. Add a method page for each repository and link it from the portfolio map. (OP-49)
4. Build public editions of the private conversation records, one at a time,
   by script, with change logs. (OP-50)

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

- 2026-12-21 UTC · Claude (AI): the Next items name their task-board IDs (P11); the first is done (policy-handbook #36).
- 2026-12-20 UTC · The founder created this repository and renamed the private
  one to `open-inquiry-private` (handbook decision 0017). Claude (AI) moved
  Codex's edition here with its history, then made it stand on its own
  ([#1](https://github.com/jasonelias144-svg/Open-Inquiry/pull/1)).
