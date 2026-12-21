# What the Open Inquiry public edition contains

**16 December 2026** · Prepared by Codex (AI) at Jason’s request.
[Start here](README.md) · [Choose an experiment](library/README.md) ·
[Try the short exercise](relay/README.md)

Jason asked for the work in the private repositories to be available for
others to learn from, repeat and develop, with private information protected.
This edition began in the public policy handbook on 16 December and has had
its own repository since 20 December ([handbook decision 0017](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0017-open-inquiry-is-the-public-record.md)).
It preserves the original
repositories, their permissions and their history. A repository can contain
a publishable experiment and a private conversation in the same file.
Where possible, this edition separates them.

## Where the material went

Each tracked file on the six default branches at review time counts once.
These are source paths, so two copies of the same document count twice.
A ZIP here counts as one path even when many of its contents were recovered.

| Source | Paths | Exact copies | Adapted | Public elsewhere | Withheld |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Open Inquiry](history/README.md) | 73 | 1 | 45 | 22 | 5 |
| [A Mathematical Theory of Opposites](library/opposites/README.md) | 1,506 | 1,404 | 59 | 4 | 39 |
| [Ebook Press](library/press/PUBLIC-GUIDE.md) | 70 | 13 | 11 | 7 | 39 |
| [Involute records](library/involute/PUBLIC-GUIDE.md) | 52 | 1 | 14 | 4 | 33 |
| [Meetings](library/meetings/PUBLIC-GUIDE.md) | 33 | 0 | 22 | 0 | 11 |
| [Open Worlds working archive](library/worlds/PUBLIC-GUIDE.md) | 874 | 48 | 72 | 20 | 734 |
| **Total** | **2,608** | **1,467** | **223** | **57** | **861** |

- **Exact copies** matched the Git blob of the corresponding source file.
- **Adapted** includes edited readings, extracts, summaries, exercises
  using synthetic examples, and working instructions replaced by their
  current handbook counterparts. An adaptation can preserve only part of
  a source. Read the particular guide before drawing conclusions.
- **Public elsewhere** includes content already available in a public
  project and equivalent public versions. For example, the
  [model guide](library/models/PUBLIC-GUIDE.md) lets a reader restore the
  program files and weights without the private material in the old bundles.
- **Withheld** covers private or inseparable material. That includes
  correspondence, restricted studies, resident writing and profiles,
  credentials and service records, reserved designs, unpublished manuscripts
  and dependent copies. Many files can come from one study. Even filenames
  can identify a person or reveal an experiment, so the source ledger
  remains private.

Two additional checks illustrate why the file count differs from the public
library. The publishing branches contributed 10 exact and 13 adapted files
from 25 reviewed differences. Two stayed out. Inside the selected Wayfarer
archives, 68 of 687 members were copied unchanged, 26 adapted and one
partly extracted. Ten already matched public files. The rest include
historical versions and restricted material. The
[atlas](library/atlas/PUBLIC-GUIDE.md) uses the Wooley Creek preview. The
subsequent election chose Kern River with a different orientation.

The table covers the reviewed snapshots. It does not count the entire Git
history, issue threads, attachments to pull requests, or external storage.
The public [inventory](SHA256SUMS) records the released files, including new
guides and tests. It omits itself. Readers can check this edition on their
own. Verifying the private-to-public correspondence requires source access.

## Check a copy

From the root of a clean Git checkout on Linux, run

```sh
git rev-parse HEAD
python3 -B tools/check_links.py
python3 -B tools/test_check_links.py
python3 -B tools/test_records_search.py
sha256sum --quiet -c SHA256SUMS
python3 -B relay/replay.py
python3 -B relay/cue.py
```

The first check tests local Markdown links, the starter ZIP contents and
the public inventory. The checksum command also works in a downloaded
source tree without Git. Compare the commit and inventory against a trusted
copy. Matching bytes alone do not establish a scientific claim.

## What was tested

| Material | Evidence for this edition | Limits |
| --- | --- | --- |
| [Founding record](history/records/2026-11-28-portfolio-open-inquiry/README.md) | 25 source checks passed before editing. The reader marks gaps and omissions. | Partial record, edited for release |
| [Opposites](library/opposites/PUBLIC-GUIDE.md) | Replayed six revisions through 20, ran ten independent source checks, checked the reader and digital editions | No new Lean compilation or print typesetting |
| [Publishing](library/press/PUBLIC-GUIDE.md) | 53 tests and a sample book build | Outside readers and platforms can render differently |
| [Meetings](library/meetings/PUBLIC-GUIDE.md) | 14 checks on the workshop and tools | Synthetic examples and simulated inbox responses |
| [Involute](library/involute/PUBLIC-GUIDE.md) | Nine tests and 32,768 input assignments for the local sign check | No competition score or complete circuit result |
| [NeuroMod and Judan](library/models/PUBLIC-GUIDE.md) | Matched 5,923 file occurrences across eight public reconstructions to source members, including the restored weights | Repeated files count in each edition. No retraining |
| [Open Worlds](library/worlds/PUBLIC-GUIDE.md) | 49 laboratory tests, six music tests and fresh local examples | New runs cannot recover private participant choices |
| [Wayfarer preview](library/atlas/PUBLIC-GUIDE.md) | 32 offline tests including 24 image hashes and 3,804 terrain samples | No fresh GIS collection or WebGL check for the preview |

## Extend the collection

Start with the [question](relay/question.md) and save a prediction before
reading the check. For a new example, include the inputs, a command or
paper procedure, an expected result, the observed result, a limit and a
[question for the next reader](relay/transfer.md). Keep a failed attempt if
it exposes an assumption. Report a replay, a new application and a
correction separately. A useful result can be that the analogy broke.

For a contribution follow [the handbook](CONTRIBUTING.md). Review
changes in a clean copy. Check embedded files and metadata as well as text.
Keep private inputs outside the public checkout. Stage only reviewed paths.
Rebuild the inventory with `python3 -B tools/inquiry.py --build`, stage it
and run the checks again. The starter ZIP is the 16 December build;
`tools/inquiry.py` says how to rebuild it. Use the
[private reporting route](SECURITY.md) for sensitive issues.

The [handbook dedication](LICENSE) applies to its original work.
Follow the individual guides and notices for other material. In particular
the [adapted HYG star data](library/atlas/sky/provenance.md) retain
CC BY-SA 4.0. Third-party quotations, dependencies and linked models retain
their own terms.
