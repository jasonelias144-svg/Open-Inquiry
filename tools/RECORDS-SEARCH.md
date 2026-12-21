# Searching the conversation records

The project's history is in its conversation records: one plain-text file per
conversation, more than a hundred of them, from stage 002 to stage 014. Every
record marked with a stage number is official, and each is meant to become
public once a public edition has been cleaned of private information (Jason,
2026-12-21: "That is and was always the goal"). Until then the originals stay
where they are kept (the Drive's project history folder and
`open-inquiry-private`). [`records_search.py`](records_search.py) lets anyone
who holds a copy search them and cite exactly where a passage is. It can be
run on public editions too, if they keep the plain-text `::` format.

Written by Claude (AI), 2026-12-21. It needs Python 3.9 or later, with
SQLite's full-text search (FTS5), and nothing else.

## Build an index, then search it

```sh
python3 -B tools/records_search.py build --db ~/records-index.sqlite path/to/records
python3 -B tools/records_search.py search --db ~/records-index.sqlite Odyssey --who jason
```

A result names the record and its lines. With the small record the tests
write:

```
011-04-Test_Dialogue 1 (jason): ::First question about the [Odyssey] and HAL?
```

These are the line numbers `grep -n` and `sed -n` use, so
`sed -n 1p 011-04-Test_Dialogue.txt` shows the whole turn.
Add `--full` to print each passage, `--record '014-*'` to search some records
only, and `--limit 0` to print every result. The `files` command lists each
indexed file with its SHA-256, so a citation can name the exact bytes it came
from.

**The index holds the full text of every record it was built from.** Keep it
next to the records folder, not inside it, and never in a repository or a
shared folder the records are not in. `build` refuses an index path inside a
Git checkout or inside an indexed folder, a `.txt` path, a folder that does
not exist, and an existing file that is not an index. It builds into a new
temporary file, replaces the old index only when it has finished, and makes
the index readable by its owner only. This repository's `.gitignore` also
ignores `*.sqlite` files and their temporary files. If a build is killed
outright (not stopped with Ctrl-C), its temporary file, named after the
index and ending in `.tmp` (perhaps with a `-journal` file too), can stay
beside it, holding part of the full text; delete it by hand.

A symbolic link to a record is indexed under its own name unless the record
it points to is also in the indexed folders. When two links point to the same
file outside the folders, only the first is indexed. Links to folders are not
followed, and hidden files and folders (names starting with `.`) are skipped,
so check the file count `build` prints.

## What a passage is

In most records a line beginning with `::` opens one of Jason's turns. The
turn runs to the first blank line after it, and the collaborator's reply runs
from there to the next `::` line. Passages are labelled `jason`, `reply`, or
`unmarked`, for text before the first mark and for records with no marks at
all. A long turn is split into passages of at most 60 lines, each cut at
the last blank line in its second half, or at line 60 itself if there is
none. A result then points to a few dozen lines,
not a whole reply. With `--full`, each passage shows its part number: the
record's turns counted in order, Jason's, replies and unmarked text alike.

The labels follow the marks and nothing else. A pasted passage inside one of
Jason's turns is still labelled `jason`. In an unmarked record, nobody can
tell from the label who wrote what; read the passage. In a record with only a
few marks, everything after a mark is labelled `reply`, Jason's unmarked
turns included. The `files` command shows how many of Jason's turns each
record marks.

## Queries

Queries use SQLite's [FTS5 syntax](https://www.sqlite.org/fts5.html#full_text_query_syntax):
words joined by AND, `"a phrase"`, `OR`, `NOT`, `NEAR(Plato lecture, 10)` and
`prefix*`. Matching ignores case and accents and works on whole words, so
`hal` finds "HAL" and "Hal" but not "half". `--grep` keeps only the passages
that also match a Python regular expression, for a case-sensitive or more
exact match: `--grep '\bHAL\b'`. Put anything with punctuation in double
quotes inside the query: `'"2001: A Space Odyssey"'`, `'"self-reference"'`.

AND, NEAR and phrases match within one passage only. Two words that sit in a
turn and its reply, or on either side of a 60-line cut, do not match
together; search for each word alone before saying they never meet.

A search finds words, not ideas. Before saying something is not in the
records, try the other words it could be written in, and say which terms
were searched and which records the index covered.

## First use

The first index, on 2026-12-21, covered 113 files: the records of stages 002
to 014, seven early writings and two conversations from an earlier phase. Its
test was Jason's request to gather every time he told how his work began,
"look for 'HAL' or 'Odyssey' in the records".

- *2001: A Space Odyssey* is in two of his marked turns, one of which the
  Drive's own search had not found.
- *HAL* is in none of his marked turns. But 40 of the 113 files have no `::`
  marks: 31 stage records (all of stages 003 and 010, four of the seven in
  004, six in 011, three in 009, and 002 and 008), the seven early writings
  and the two earlier-phase conversations. *HAL* is in 182 passages of 7 of
  them, where the index cannot say who wrote what. One reply there refers to
  a concern about HAL that he had raised. Jason's explanation: "much of the
  HAL discussions may have taken place before I recorded my prompts."

The gathered tellings are in the Theory of Opposites repository, which is
private, as `origins/the-story-in-the-records.md` (added by its pull request
#17).

## Tests

```sh
python3 -B tools/test_records_search.py
```

The tests build an index from small records written for them and check the
turn boundaries, line numbers, filters and rebuilds. CI runs them.
