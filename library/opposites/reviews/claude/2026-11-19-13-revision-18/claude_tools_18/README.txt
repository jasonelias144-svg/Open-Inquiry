Claude's Revision 18 tools, in the order they were used. Run with python3 -I. They read
Master 17 as m17.txt in the current folder.

propose.py      For each chapter that sets a letter in bold somewhere, lists every formula
                where that letter is plain, with a proposed bold form (proposals_frozen.tsv,
                414 formulas). A proposal is only a candidate.
decisions18_V.tsv  Claude's decision on each proposal, after reading it in its sentence:
                A (accept), M (change by hand, new form given) or R (keep plain), with the reason.
sweep2.py       Second sweep: formulas introduced by a vector noun ("velocity", "unit vector")
                that the first pass could not see. Result: extras18_V.tsv (10 edits).
barebraces.py   Finds set braces written { } inside formulas, which print as nothing.
figscan.py      The same scans on the figures' own mathematics (nothing to change found).
mk18.py         Turns the decisions into the edit lists edits18_V/N/B/S.tsv (line, old, new,
                why). V vectors and tensors, N reciprocal-map notation, B set braces, S scripts.
apply18.py      Applies the edit lists to Master 17, giving Master 18.
check18.py      Written separately from apply18.py. Six checks; see its header and
                REVIEW_NOTES_18.txt.

Reproduce:  python3 -I apply18.py m17.txt m18.txt report.json edits18_V.tsv edits18_N.tsv edits18_B.tsv edits18_S.tsv
            python3 -I check18.py m17.txt m18.txt check.json edits18_V.tsv edits18_N.tsv edits18_B.tsv edits18_S.tsv
