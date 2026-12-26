# Provenance of the Brick programming section

## Who made what

| Material | Made by | How it came here |
|---|---|---|
| `method/brick-spec-v0.1.md`, `rounds/01/plan.md`, `rounds/01/handoff.md`, everything under `rounds/01/bricks/` | DeepSeek (AI), in conversation 014-13 | Built unchanged from the record by `rounds/01/build_from_record.py`, apart from 29 empty `__init__.py` files the script creates (see below) |
| `method/brick-spec.md` (working draft v0.2) | DeepSeek's v0.1 text, with proposals by Claude (AI) marked in place | Written by Claude on 2026-12-26 |
| `rounds/01/review/` (report, tools, results, lock file), `rounds/01/check_round.py`, `rounds/01/expected-outcomes.json` | Claude (AI) | Written and run by Claude on 2026-12-26 |
| `earlier-practice.md` | Claude (AI), from a reading of records 014-01, 014-04 and 014-06 | Written on 2026-12-26; each finding from a record cites the record and line, and points about 014-13 cite the cycle-1 report |
| `PUBLIC-GUIDE.md`, this file | Claude (AI) | Written on 2026-12-26 |

The project's direction for all of it is Jason's.

## The source record

The source is conversation 014-13 between Jason and DeepSeek, kept in the project's private records as `014-13-00-DPSK-Attention.txt`: 7,511 lines, SHA-256 `b069dc255bff908014becd47cae8847934acaacfbd3019baed0b2f90778ece76`. The conversation is not published here. It contains Jason's messages. Its first 877 lines are a discussion of a paper on consciousness that is not the project's, then the conversation on Transformers, typed attention, control gating and Brick programming that led to the method paper; the design behind C0 comes from that part, which is not published.

## What was taken, and how

`rounds/01/build_from_record.py` takes from the record only DeepSeek's own method paper, plan, Brick files and handoff note. The method paper, plan and handoff are DeepSeek's whole replies, including their opening and closing remarks. The script lists its rules in its opening comment:

- **Ranges:** each file is a run of whole record lines, given by first and last line number.
- **Nothing else:** nothing else from the record is used.
- **Helper files:** two helper files were introduced under a shared label (record lines 3352 and 4448), so their ranges were set by hand to the lines between the code fences. Every other range is the one `rounds/01/review/tools/extract.py` finds.
- **Empty files:** line 3751, in Brick 2, asks for empty `__init__.py` files in each test subdirectory, and lines 3352 and 4448 name `tests/__init__.py` for Bricks 2 and 3. The other Bricks' tests import `tests._helpers` the same way, but the record gives no `__init__.py` for them. The script creates all 29, empty: 7 asked for, 22 by the same convention.

**The check:** run on the record above, the script writes 120 files, byte-identical to the files in this folder; the 117 Brick files among them are the ones that were tested on 2026-12-26.

**Formatting:** the method paper and plan are kept as recorded, including the flattened tables and the `·` bullets left by copying out of the conversation. The working draft v0.2 restores headings, tables, bullets and checklist boxes in Markdown and adds bold to list lead-ins, without changing any of v0.1's words, and says so in its revision history.

## Jason's words

Jason's description of the method and of the review, quoted in the cycle-1 report (§1), the working draft (§0), the opening of the comparison page and the guide's sections "Where the method comes from" and "One cycle", is from his messages to Claude (AI) on 2026-12-26 asking for this section and for the documents sent back to DeepSeek. That conversation is not published. His request for "a single Brick-based Programming methodology paper" is from record 014-13 (line 875). The comparison page's other quotations of him are from his turns in the earlier records, and each cites its record and line.

## The records the comparison reads

`earlier-practice.md` cites lines of three further records, as the copies in the project's Active-Threads folder stood when they were read on 2026-12-26. Its line numbers refer to these copies:

| Record | Lines | SHA-256 |
|---|---:|---|
| 014-01, NeuroMod (with Gemini) | 101,859 | `d3b8c75f947d931ede278c2c8d2bcd7e6745a22c79ca77ee3a03f34638431793` |
| 014-04, Glion (with Gemini) | 29,989 | `eb8f9534c15acf789a427fa1704e4e88057f1bc8d9eb322a716cb13c53b6f9ba` |
| 014-06, Mycelia (with DeepSeek) | 97,275 | `5cad220ae99f1d587aa1690473ecc10691cc15d70ffefa7b5a0a450f6c36efd6` |

The copies of 014-04 and 014-06 are longer than the versions in the project's history catalogue, so their line numbers run past the catalogued ends. A second, earlier Mycelia record, `014-06-00-DPSK-Mycelium`, is not cited.

## Licence

CC0-1.0, the project's default, for all of this section. DeepSeek's text is published as the project's work with DeepSeek's authorship kept. The method paper's references to prior work are citations; see its Appendix C and the correction proposed in v0.2 (C1-9).
