# Revision 20 figure integration

## Changes completed

- Created `FIGURE_SECTIONS_20.tsv` and `atlas/Atlas_of_Figures_20.json` / `.tsv` from the preserved Revision 19 records.
- Applied the six exact number changes by stable source identity: 25→Figure 4, 29→Figure 5, 42→Figure 14, 43→Figure 15, 55→Figure 33, and 56→Figure 34.
- Kept all 116 stable IDs, titles, operation attachments and placement sections. The three ordering repairs pair §§28.4/28.6, §§47.5/47.8 and §§65.3/65.7.
- Updated the shared reading-order concordance, current source figure records and operation mapping. Updated the public atlas's separate operation index as well; the supplied renumbering script did not cover that duplicate index.
- Exactly seven operation indexes changed: 8, 9, 14, 29, 38, 54 and 63. All 70 indexes now agree with their stable IDs and each figure's operation attachments.
- Aligned Figure 3 and Figure 22 display chapters to 25 and 53, retaining placement sections 25.4 and 53.7.
- Added `tools/renumber_figures_20.py`, adapting the supplied tool to the new 20-labelled records. The original supplied `claude_tools_20/patch/renumber_figures_20.py` remains unchanged as historical input; it targets 19-labelled files and should not be used to mutate their retained historical copies.
- Added `tools/synchronize_figure_records_20.py`. It reads `AMTO_MASTER`, defaults to the supplied Master 20, joins its preserved Revision 19 snapshot by `stable_id`, and preserves measured public-atlas pages. It removes the Figure 37 exception/disagreement and converts balanced prose emphasis to Markdown and prose `\L{}` to Ł while preserving mathematical TeX.
- Added `figures/rebuild_public_20.py` and `figures/reference_titles_20.py`; they use the existing stable sources and current concordance to regenerate every public heading and cross-reference. Existing stable asset filenames remain compatible with the main pipeline.

No master was edited. All 36 checked historical files and stable plate sources remain byte-identical to Revision 19, including the 19-labelled section map, public atlas, historical scripts, placement notes, all 29 source TeX groups/pilot and the Revision 18 snapshot. `atlas/source_figures_19_snapshot.json` additionally preserves the previous current records byte for byte.

## Verification completed

`K2_K4_metadata_audit.json` records the independent identity/anchor/operation checks. The new renumber tool's `--check` passes for all six target files. The record sync reports 50 field changes against Revision 19: two display chapters, 13 key points, 13 readings, six scopes and 16 openings. Figure 37 generates no disagreement. No raw `\emph{...}` or `\L{}` remains in the four prose fields.

`ASSET_FIGURE_AUDIT_20.json` records independent checks against the fresh public assets. All 116 original/generated/compiled titles and chapter labels match Appendix L, all 257 live figure-reference mentions retain their stable targets, and all 256 rendered figure cross-reference title lines match their target titles. The audit imports no production relabeling, record-sync or page-locator code.

`ASSET_VISUAL_REVIEW_20.json` records visual inspection of the six renumbered public plate pages, rendered with Poppler at 125 dpi. Their numbers, chapters, titles, diagrams, formulas, reading/scope text and cross-references were inspected. No new clipping or missing glyph was observed. The rendered PNGs are under `rendered_assets/`.

The root build performs the existing fresh source compilation, public compilation and label audit. `rebuild_all_figures.py` and `audit_labels_08.py` have no fixed Revision 19 metadata dependencies and remain compatible with the new records.

## Final Complete PDF gate

The independent reader `audit_figures_20.py` ran against the final selected master and final Complete PDF with `--build-dir` and `--require-locators`. It verified 116 unique complete-edition plates, strictly increasing page positions, exact heading titles, reference inventories, all explicit TeX/AUX section anchors and actual PDF destinations, and all five locator maps: Appendix L.2, L.4, source JSON, public JSON and public TSV. The main build separately verifies the authorized master-only page-number difference.

The final Complete PDF has 1,123 pages and SHA256 `3e5e16f5940a1e92170330934db7e40b75555bc6de6840a436ab14de507b657d`. The final master SHA256 is `66115988c72586b54615f76f51464cf4d9c09406fa6c599d220c9f2ed0b2db37`. All 116 page locators match. The corrected pairs fall on pages 203/205, 325/328 and 461/465. Every plate follows its own anchor: 110 gaps of one page, four of two pages and two of three pages.

`All_116_Plates_20.pdf` contains the actual final Complete PDF pages in Figure 1–116 order. Its SHA256 is `7157d94e5a184b2926bc1bc86d4a12fe9ce4d784b8fa6f67d37a6d7f3c89c726`.

The four supplied figure scanners ran on this proof or its corresponding generated source. Every proof page's header is inside the scanners' 115-point detection region, so all 116 pages were eligible for scanning:

| Check | Final result |
|---|---|
| `inkhits`, 300 dpi, level 20 | 0 words touched by detected drawn lines |
| `hiddenlines` | 0 text-bearing white fills hiding earlier dark line art |
| `textclash` | 29 bounding-box candidates across 11 figures |
| `xrefnames` | 256 entries, 89 target figures, 0 inconsistent names, 256 exact title matches |

All 29 textclash candidates were inspected in freshly rendered enlarged crops from this final proof. They are ordinary mathematical superscripts, subscripts or operator limits: M₂², F₂ⁿ, the phase-square term, Ω² with a peak subscript, max and its lower domain, a summation's limits, rotated G with scripts, v with scripts, seven A-script pairs, twelve iterated-limit box contacts, and the iterated-map exponent. No independent diagram labels collide. The complete candidate list remains in `textclash.tsv`; each row's assessment and image reference is preserved in `textclash_adjudication_20.tsv`. All 29 match the prior Revision 19 candidate geometry after joining by stable ID, but the final review used fresh images rather than relying only on the old disposition.

The 30 stable source/style TeX files are byte-identical to Revision 19. The only new public plate text is its documented printed numbering and corresponding cross-reference renumbering. The evidence folder is approximately 7.65 MB, mainly the 7.36 MB 116-page proof; the 11 candidate crops and JSON/text reports are compact.

**Review scope:** all 116 plate identities, titles, chapter labels, reading order, anchors, locators and cross-reference inventories were checked by code. Six renumbered public assets were reviewed as full rendered pages, and every final scanner candidate was reviewed in one of 11 enlarged regions. This is not a claim that all 116 final assembled figure pages were freshly proofread in full. No unresolved figure defect was identified within this scope.
