# Revision 20 production review

## Outcome and scope

The supplied Revision 20 text has been integrated and rebuilt as a complete edition plus three supplementary volumes. The print layout retains the accepted US Letter format and margins. The fresh final-master build passes the core production checks and reproduces all measured Appendix L page locators without adjustment.

This review covers the incoming package, the changes from the accepted Master 19 final, the affected figure and export code, fresh typesetting, machine checks, and explicitly recorded rendered-page samples. It does not claim that every argument in the 1,123-page book has received a new independent mathematical proof audit, nor that every final page was inspected manually.

## Incoming source and change review

All 39 entries in Claude's supplied checksum manifest match. The Revision 20 patch regenerates the new master and both change ledgers byte for byte from Master 19 final. Both masters have 35,648 lines. The verified change count is **221 lines and 238 edit operations**: 179 explicit edits and 59 rule-based edits. A later sentence of the handoff says 219 changed lines; the actual source diff and ledgers establish 221.

The source review read the complete handoff, reading report, all 53 READ_LOG rows, and the requested patch/check programs. Claude's independent checker passes 10/10 checks. Its negative control on the preceding master produces the expected eight failures, and all 23 planted faults are caught by their intended checks. These tests validate the specified contracts; they are not an automatic proof of the whole manuscript.

The contextual review found no blocking error in the changed mathematical passages. It checked the natural-log convention and the existing base-conversion factor in the mutual-information proof, the partial-trace prime index, the gain-plus-offset expression, probability notation, Bell-case labels, the Chapter 101 half-width variable, and the starred quantities in the appendices. The Follett attribution was checked against the cited primary-text excerpt, not against an unseen complete printed collection. Full findings and exact changed-line accounting are in `reports/source_review_20/`.

## K1–K6 handover contracts

| Contract | Completed work | Evidence |
|---|---|---|
| K1 — supplied master | Original Master 20 preserved with its supplied SHA-256; production makes only the authorized final locator copy | Source audit; patch replay; final writeback report |
| K2 — figure ordering | Printed pairs 4/5, 14/15, and 33/34 swapped while stable identities, titles, and intended references remain associated | Figure metadata and final PDF audits |
| K3 — URLs and notes | URL-bearing notes retain paragraph indentation with a ragged-right wrapper; URL spacing is unstretched | Final occurrence/gap and indentation checks |
| K4 — figure prose | Synchronization reads the selected master; emphasis and Ł render as reader text; Figure 37 uses the corrected H notation | Selected-master figure sync, records, and rendered review |
| K5 — final locators | Measured pages written into the two Appendix L registers; fresh final-mode build verifies zero locator changes | Writeback, overlay, and clean-build reports |
| K6 — delivery | Four books and covers, illustrated digital editions, source package, manifest, and explicit review limits | Release files and archive verification |

## Figure consistency

There are 116 numbered plates. All printed numbers rise in physical page order. Each plate remains tied to its stable figure identity; the three number swaps do not exchange mathematical content. Titles are checked against Appendix L. Section assignments and compiled anchors are checked for all 116 plates.

One additional stale field was found during integration: operation records also carried lists of figure numbers. Those lists now refresh from the same stable-identity mapping. The public and source atlases, the section table, the printed headings, and the operation indexes agree. The optional display chapter labels for Figures 3 and 22 have been normalized to their actual chapters, 25 and 53; their explicit section anchors remain 25.4 and 53.7.

All 257 live figure-reference mentions retain their intended stable targets. The legacy name scanner reports 256 named entries because its pattern is narrower; this is a scanner coverage difference, not a missing reference. Detailed independent records and the fresh rendered plate review are retained under `reports/figure_review_20/`.

## URL and paragraph behavior

The complete PDF contains **157 nonoverlapping printed URL occurrences representing 146 distinct addresses**. Claude's supplied occurrence checker reports 159 matches because it also counts one Mutopia directory address inside each of two longer file addresses. An independent overlap-aware check establishes the literal total of 157. The source has 156 occurrences; the added copyright-page CC0 link accounts for the one additional printed occurrence. Both checks find no missing address and no inserted extraction gap. The comparison covers **119 source notes** and finds **zero indentation changes**. Fifty of the 119 compared notes are classified as indented in both the Revision 19 and Revision 20 Complete PDFs; 119 is the comparison count, not the number of indented paragraphs. This comparison does not claim to check indentation independently in every supplementary volume.

The layout uses a scoped `rightskip` setting for URL-bearing source-note paragraphs and `Urlmuskip=0mu`. The final complete PDF, rather than only generated TeX, is the checked artifact. Retrieval status and printed URL integrity are separate questions: four external addresses remain unconfirmed because the retrieval service returned 403 or 503 responses.

## Final master and clean build

Supplied Master 20 SHA-256: `afddc1c48f5ec8697e9535eee39527d2dc36128489921966effb5fedf2f6dbce`.

Final master SHA-256: `66115988c72586b54615f76f51464cf4d9c09406fa6c599d220c9f2ed0b2db37`.

The authorized writeback changes **148 lines**, all Appendix L page fields. It updates 74 figure locations in both registers. The source verifier checks all 116 figures in each register against the measured locator map.

A source-candidate ZIP was extracted into a fresh directory. The full build ran there, regenerating the figures, covers, exports, and books. All **350 snapshotted input files remained unchanged during the clean PDF build**; the clean-build report records their before/after hashes. Three standalone digital-export helpers captured in preliminary form were finalized afterward, with their exact old/new hashes recorded in the post-build digital delta. The other 347 baseline files, including the PDF generation inputs, remain unchanged at packaging. Newly added export and review helpers are identified separately. The final-mode gate verifies that the initial fresh PDF, both master registers, and all input atlases agree; synchronization and the subsequent rebuild make **zero locator changes**. No stale overlay is used to repair the final source silently.

## Printed editions and machine checks

| Edition | Physical PDF pages | Numbered plates |
|---|---:|---:|
| Complete one-volume edition | 1,123 | 116 |
| Volume I | 343 | 18 |
| Volume II | 411 | 52 |
| Volume III | 383 | 46 |

All four book PDFs and four covers use US Letter pages. Author metadata is empty, CC0 identification is retained, and all inspected PDF font resources are embedded. The final engine logs contain no missing characters, overfull boxes, font-substitution warnings, undefined references, or rerun-required warnings. The known `tocloft` warning about an already redefined table-of-contents hook remains; the rendered contents were checked, so this report does not claim zero warnings.

The minimum measured non-whitespace visible-character inset is approximately 37.828 points, rounded to three decimals; no measured character falls inside the 36-point exclusion boundary. This is a glyph-box measurement, complemented by rendered page inspection. It does not by itself certify printer or binder requirements.

All **301 short tables** in the complete edition remain unsplit, with corresponding volume checks of 98, 96, and 107. Source-layout checks pass **43/43**. All four inline diagrams have compiled boundaries and remain whole; their source is not printed as code. All 116 plates follow their anchors. The atlas has 116 correct entries in each of its two master registers. The glossary exports contain 119 entries, and recovery of the reversible Markdown reproduces the selected master byte for byte.

## Scanner findings and rendered review

Raw measurements are retained. A scanner's zero process exit means it ran; it does not mean every candidate is a defect or that every page is perfect.

- Running-head and folio collision scan: zero candidates.
- Widow/orphan scan: one of each. The apparent widow is the complete Boolean truth-table header. The apparent orphan is a complete paragraph ending at the page foot. Rendered pages confirm that neither is a stranded paragraph line.
- Broken word across a page boundary: zero candidates.
- Lead-in scan: four candidates, all continuation rows or repeated long-table headers, not detached prose introductions.
- Split-table scan: 25 heuristic candidates across 351 source tables. Rendered review classifies 18 as permitted long-table continuations and seven as false positives caused by repeated table-heading words, prose/title text, or running heads. The compiled boundary check independently verifies all 301 short tables.
- Monospaced spans: the intentional machine-note checksum and Figure 65's binary labels.

The final visual review records exact PDF hashes, physical page numbers, the pages actually inspected, and observations. It includes the changed mathematical passages, relevant source notes and appendix entries, figure candidates, contents/front matter, scanner candidates, covers, and supplementary-volume samples. The retained page extract and images make this scope reviewable. Figure-scanner candidate counts and individual dispositions are in the figure review reports, rather than being reduced to an unsupported blanket claim.

## Digital editions

The HTML/EPUB editions are generated from the selected final master with mathematical markup and all 116 numbered plates, four inline diagrams, and the Appendix M construction plate. Their rendering intermediate may normalize legacy TeX syntax where required by the converter; the reversible Markdown and master are unchanged. Conversion counts, image inventory, and verification details are in `reports/digital_exports_20/`. The independent audit verifies all prose/code/formula-position tokens and all original formula annotations, both reader files' image inventories and internal links, and the title/author/CC0/source-identity metadata. Selected actual embedded SVGs were rendered and inspected. A full browser or EPUB-reader layout inspection was not completed: Chromium could not launch because the environment blocked its local socket call. The HTML/EPUB editions are therefore structurally and textually checked, not certified across reader applications.

## Environment

- **xelatex:** XeTeX 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian)
- **pdflatex:** pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian)
- **pandoc:** pandoc 3.1.11.1
- **pdffonts:** pdffonts version 25.03.0
- **Python:** 3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]
- **PyMuPDF:** 1.26.6; **MuPDF:** 1.26.11
- **Book fonts:** DejaVu Serif 2.37 and STIX Two Math 2.12 build 168, with resolved files and hashes recorded in the environment report.

Claude's TeX Live 2023 smoke results were treated as comparison evidence. The actual delivered PDFs were built and checked in the environment above. The existing runtime's TeX formats and font configuration were activated; no dependency was installed for this release. An initial attempt without the correct runtime setup could not find the XeLaTeX format and is recorded separately from the successful build.

## Explicit limits and remaining work

This turn did not rerun the Lean proofs. The 49-file inventory, including 43 Lean modules, is preserved. The source review and production checks do not establish every mathematical assertion independently.

These exact previously inaccessible source URLs remain unconfirmed:

- `https://viva.pressbooks.pub/openmusictheory/chapter/species-counterpoint/` — HTTP 403.
- `https://www.gutenberg.org/files/216/216-h/216-h.htm` — HTTP 503.
- `https://www.gutenberg.org/files/55108/55108-h/55108-h.htm` — HTTP 503.
- `https://www.sciencedirect.com/science/article/pii/S001999586590241X` — HTTP 403.

Those responses do not prove the links are broken. All four addresses remain in the supplied text. Printer and binder selection remains the final separate step; the current format and binding allowance are preserved.
