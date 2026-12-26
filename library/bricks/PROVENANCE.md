# Provenance of the Brick programming section

## Who made what

| Material | Made by | How it came here |
|---|---|---|
| `method/brick-spec-v0.1.md`, `rounds/01/plan.md`, `rounds/01/handoff.md`, everything under `rounds/01/bricks/` | DeepSeek (AI), in conversation 014-13 | Built unchanged from the record by `rounds/01/build_from_record.py` |
| `method/brick-spec.md` (working draft v0.2) | DeepSeek's v0.1 text, with proposals by Claude (AI) marked in place | Written by Claude on 2026-12-26 |
| `rounds/01/review/` (report, tools, results, lock file), `rounds/01/check_round.py`, `rounds/01/expected-outcomes.json` | Claude (AI) | Written and run by Claude on 2026-12-26 |
| `earlier-practice.md` | Claude (AI), from a reading of records 014-01, 014-04 and 014-06 | Written on 2026-12-26; every statement cites a record and line |
| `PUBLIC-GUIDE.md`, this file | Claude (AI) | Written on 2026-12-26 |

The project's direction for all of it is Jason's.

## The source record

The source is conversation 014-13 between Jason and DeepSeek, kept in the project's private records as `014-13-00-DPSK-Attention.txt`: 7,511 lines, SHA-256 `b069dc255bff908014becd47cae8847934acaacfbd3019baed0b2f90778ece76`. The conversation is not published here. It opens with a discussion of a paper on consciousness that is not the project's, and it contains Jason's messages.

## What was taken, and how

`rounds/01/build_from_record.py` takes from the record only DeepSeek's own method paper, plan, Brick files and handoff note. The script lists its rules in its opening comment:

- **Ranges:** each file is a run of whole record lines, given by first and last line number.
- **Nothing else:** nothing else from the record is used.
- **Helper files:** two helper files were introduced under a shared label (record lines 3352 and 4448), so their ranges were set by hand to the lines between the code fences. Every other range is the one `rounds/01/review/tools/extract.py` finds.
- **Empty files:** the record asks for empty `__init__.py` files in each test folder (line 3751), and the script creates them.

**The check:** run on the record above, the script writes 120 files. They are byte-identical to the files that were tested on 2026-12-26.

**Formatting:** the method paper and plan are kept as recorded, including the flattened tables and the `·` bullets left by copying out of the conversation. The working draft v0.2 restores headings and tables in Markdown, and says so in its revision history.

## Licence

CC0-1.0, the project's default, for all of this section. DeepSeek's text is published as the project's work with DeepSeek's authorship kept. The method paper's references to prior work are citations; see its Appendix C and the correction proposed in v0.2 (C1-9).
