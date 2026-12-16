# Revision 20 final K3 validation

**PASS:** all recognized source URLs are present and printed whole, and the prior source-note indentation pattern is preserved.

Final complete PDF: `BUILD_ROOT/rev20/clean_release/pdf/AMTO_Revision_20_Complete.pdf`

Final PDF SHA-256: `3e5e16f5940a1e92170330934db7e40b75555bc6de6840a436ab14de507b657d` (1123 pages).

Final master SHA-256: `66115988c72586b54615f76f51464cf4d9c09406fa6c599d220c9f2ed0b2db37`.

| Measurement | Final result |
|---|---|
| Source URL occurrences | 156 |
| Distinct recognized URLs | 146; all present and whole |
| Actual printed nonoverlapping occurrences | **157**, all whole |
| Gapped occurrences / missing distinct URLs | **0 / 0** |
| Supplied `urlocc.py` output | 159 whole matches; 0 gapped matches |
| Source notes compared with Revision 19 | **119** |
| Notes classified as indented (>6 pt heuristic) | Previous **50**; final **50** |
| Changed indentation classifications | **0** |

## Counting distinction

The supplied occurrence script comments that it avoids counting a shorter address inside a longer one, but its code does not suppress such overlaps. The Mutopia directory URL occurs as a prefix of both `alto.ily` and `soprano.ily` addresses. The supplied total therefore includes two overlapping prefix matches. The independent implementation uses one longest-first alternation whose matches do not overlap, giving **157 actual recognized printed occurrences**.

The source contains 156 occurrences. The additional genuine PDF occurrence is the CC0 URL on the production copyright page 2; the same URL also appears on the book's final page 1123. The per-URL comparison finds no other count differences. The count correction does not indicate a missing, broken, or duplicated source paragraph.

## Execution and scope

`urlocc.py`, `urlgaps.py`, and `noteindent2.py` were read fully before execution. Isolated copies were run using `python3 -I -B`. The independent overlap-aware implementation is retained as `run_tools/audit_url_occurrences.py`. Exact commands and stdout are in `K3_FINAL_VALIDATION_20.json`, with detailed per-occurrence evidence in `K3_FINAL_URL_OVERLAP_AUDIT_20.json` and individual logs alongside them.

The number 119 denotes compared note IDs, not 119 indented notes. Fifty notes satisfy the supplied >6 pt first-line geometry test in each edition; all 119 classifications agree.

The URL tests compare recognized source addresses with extracted page text, preserving the supplied page-start/continuation convention. They concern what is printed, not whether external websites are currently reachable. The separate URL follow-up retains four unconfirmed external addresses. Selected-page visual evidence is recorded separately; neither the text/geometry checks nor those selected images constitute a complete visual or proof audit of the book.
