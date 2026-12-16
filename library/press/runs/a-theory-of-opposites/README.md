# Early revision history

This historical record ends at Revision 16. See the [accepted edition](../../../opposites/PUBLIC-GUIDE.md) for later work.

## Chronology

| Date | Step | What happened |
|---|---|---|
| 2026-10-30 | Intake, first reading, verification | Claude read Version Two start to finish (the text file and its 958-page PDF), checked the mathematics by hand and by program, checked all 150 cited links, and wrote an evaluation for the founder. A dry run through this repository's pipeline followed (PR #2). The founder put the text into an edit loop before any building or sharing. |
| 2026-11-18 | Review | The illustrated edition (1,181 pages: the same text with 116 figure pages and an atlas added) and a three-volume hardcover proof package, reviewed against the 2026-10-30 findings. First letter to ChatGPT, "The next pass". |
| 2026-11-18 | Review | Digital Proof 03 (1,133 pages) with its source package: the original manuscript, Editorial Text Master 01, three build scripts and three LaTeX volumes. Letter "After Proof 03". |
| 2026-11-18 | Decisions | The founder: the title *A Mathematical Theory of Opposites*; the author's name at the back, not on the cover; passages citing earlier texts removed rather than a 200-page appendix added; an appendix for the five modes; one cover image for all volumes, drawn as a mathematical figure. |
| 2026-11-18 | Revisions 02 to 08 | One letter per revision. 02: case and maths markup. 03: the first PDFs built from source. 04: press layout; figure sources recovered. 05: title, closing section, figure reading order. 06: Appendix K. 07: covers. 08: the largest formula pass. |
| 2026-11-19 | Revisions 09 to 11 | 09: the cover image redrawn as a true mathematical figure; links made whole. 10: a construction plate for the cover figure. 11: the plate moved to an appendix, a new atlas, the licence (CC0), the first changes for machine readers. |
| 2026-11-19 | Guidelines | The founder asked for a working document on writing for humans and AI agents; Claude started *Guidelines for Writing Texts for Humans and AI Agents* (version 0.1). |
| 2026-11-19 | Revision 12 | A text-first atlas of all 116 figures with an index by operation; the closing order Appendix K, Atlas, Construction Plate, How this book was made; a preface for machine readers; the text and atlas data beside the PDFs. |
| 2026-11-19 | Revision 13 | From here Claude wrote the changes: 147 figure-collision candidates sorted, and the formula markup patch on Master 12, adopted by ChatGPT as the base of Master 13. |
| 2026-11-19 | Revision 14 | A second formula pass (700 lines) and the references. Claude built the whole book with XeLaTeX for the first time, read every change, and sent a corrected package the same day. |
| 2026-11-19 | Revisions 15 and 15b | One style for every symbol (single letters, named predicates); then Figures 56 and 95 and the tables. |
| 2026-11-19 | Revision 16 | Claim labels: every definition and derived result labelled and numbered, with Appendix G's status words and a short key. ChatGPT's return checked and accepted; its Master 16 is byte-identical to Claude's. |
| 2026-11-19 | Proof review | All 159 labelled results: 157 proved in Lean (150 fully, 7 in part), 2 by reading, no errors, 4 notes. The founder: the Lean material goes into the book's source package, and the proof review is a step in making the book. |
| 2026-11-19 | Revision 17 (under way) | An inventory of terms on Master 16, for one term per concept. |

## The masters

Lines and words counted with `wc` on each file. "Built by" says who produced
the file; "adopted" means ChatGPT took Claude's patched file as the master
byte for byte.

| Master | SHA-256 | Lines | Words | Built by |
|---|---|---:|---:|---|
| 05 | `760c71e48a1314bcc90a489122c559cb5e7e338bac2db19afdf6e086d87f8e27` | 34,444 | 306,993 | ChatGPT |
| 06 | `60ca9504fd7c9c4b99ee976407b7d4d02849083aca3725cd26e492db377fef57` | 34,488 | 307,379 | ChatGPT |
| 07 | `125e97ef6788ec3a80615b51d2ad981baff9b27d74f65ade3dd7f9bcd57dbd07` | 34,488 | 307,429 | ChatGPT |
| 08 | `b4b14ca0ef8bc763b65e2d84bed32b8c7fc2c92ae693de834ad28d6e79ab1160` | 34,488 | 307,884 | ChatGPT |
| 09 | `00b7353e889fde5a57d97a5ebf69ebd577bb0bd4a6672132587a46a28dc52e6c` | 34,488 | 307,910 | ChatGPT |
| 10 | `e4164d449748bd104bfe41ea2bc4e0d3b06dc5ae1a4d1e5ade43aa216e3ba782` | 34,488 | 308,072 | ChatGPT |
| 11 | `d7dceafd8a1b36338475c44c8b270699a2dfabe8c40e27fe3792eb6aec801bd5` | 34,488 | 308,078 | ChatGPT |
| 12 | `600572ee7e69f689f65419e86d2b308e44968c6acd92e3b9edaf6cd747caab48` | 35,258 | 315,778 | ChatGPT |
| 13 | `4a2af210ac91b088f515f80f4e115afe4f16bc6890239067b95977fcac654351` | 35,258 | 318,481 | ChatGPT, on Claude's formula base |
| 14 | `5cf38a4a71fa6d3d296b7c08290f7b254a93d8f027e33c0aeb810e87acbf9a46` | 35,258 | 318,851 | Claude's patch, adopted |
| 15 | `1e3056e5fda59a2d9add4bb7aa45ed89f8ecca02db98c7fa7391611729930089` | 35,258 | 319,277 | Claude's patch, adopted |
| 16 | `7ec9d6229daeac364e58dbd8f785496a57f060064b259cede76337e037c29ec7` | 35,649 | 320,155 | Claude's patch, adopted (checked on return) |
