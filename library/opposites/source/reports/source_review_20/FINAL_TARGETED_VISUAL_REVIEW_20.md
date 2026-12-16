# Revision 20 final targeted visual review

**Result: no target rendering defect found on the 30 selected pages.** All 31 planned text anchors were located, and every rendered page was manually inspected as an image.

Final PDF: `BUILD_ROOT/rev20/clean_release/pdf/AMTO_Revision_20_Complete.pdf`

Final PDF SHA-256: `3e5e16f5940a1e92170330934db7e40b75555bc6de6840a436ab14de507b657d`

Pages in complete PDF: **1123**. The PDF hash was unchanged after rendering and after visual review.

Final master SHA-256: `66115988c72586b54615f76f51464cf4d9c09406fa6c599d220c9f2ed0b2db37`.

## Scope and method

The selection concentrates on changed notation, formula punctuation and structure, potentially displaced indices or signs, the natural-log convention, probability tables, Follett attribution, and the Appendix L emphasis/character/Hilbert-space corrections. It includes relevant continuation pages, such as the mutual-information proof on page 298 and Chapter 101 numerical example on page 764.

Pages were rendered with Poppler at 144 dpi. The report records the observed printed page label as well as the PDF page index, screenshot path and SHA-256, source anchor, and individual finding in `final_visual/render_manifest.json`. All 30 visible printed labels agree with their one-based PDF page numbers. Screenshots were then losslessly encoded as grayscale only after verifying that every decoded RGB pixel was identical to the inspected original. They retain the full page at the reviewed resolution.

This is a **targeted visual review** of the listed changes. It is not a full-book visual audit or an independent proof audit of every result. Text extraction was used to locate pages; the findings below come from inspection of their rendered images. The all-URL and note-indent checks have their own report, `K3_FINAL_VALIDATION_20.md`.

## Page-by-page observations

| PDF and printed page | Target IDs | Observed result |
|---|---|---|
| 136 | log_first | The first-use natural-log convention is explicit; log commands render upright and the reciprocal/composition formulas are clear. |
| 162 | split_inline | At 0, q composed with p is admitted: inline math and prose commas are separated naturally and remain legible. |
| 297 | entropy_bits_context | Entropy remains visibly in bits with log base2; the conditional-entropy display is intact before its continuation on page298. |
| 298 | mi_log | Natural-log proof renders the I(X;Y) log 2 factor and both summations clearly; inequality signs and explanation are intact. |
| 319 | exp_error_1 | The error e is visually distinct from upright exp(omega0 tau) and exp(omega0(tau-s)); adjacent inline terms do not collide. |
| 343 | upright_rho | Table labels use upright B and M subscripts for the Bell and mixture preparations; rows and probability values are aligned. |
| 353 | exp_error_2 | Exact sampled recurrence uses upright exp(-lambda Delta) followed by error e_n; both it and the Euler comparison render clearly. |
| 389 | sum_1 | Three-phase squared-magnitude identity now contains a summation operator with i<j; the subsequent Q=(3+\|S\|^2)/2 bound is clear. |
| 391 | sum_2 | Centered-perturbation identity uses real summation signs with j indices; the quadratic form and 3/2 statement are legible. |
| 416 | exp_error_3 | Error solution and integral use upright exp with complete arguments; the displayed line fits and preserves the separate error variable. |
| 486 | bell_table | Probability-table headers use upright Pr; all four probability columns align and signs are clear. |
| 488 | bell_signs | Bell-state sign table uses consistent mathematical minus signs; entries remain aligned. |
| 489 | singlet | Singlet probability uses upright Pr and the intended minus sign; the fraction and correlation expression are readable. |
| 492 | chsh_factors | CHSH local-model integral clearly shows Pr(s\|x,lambda) and Pr(t\|y,lambda), with the intended distinct settings and outcome symbols. |
| 503 | ket_index | Workspace overlap is legible; the prime is on the index x in g_{x-prime}, not on g. No clipping of the target paragraph. |
| 605 | young_modulus | Young modulus E_Y appears in both the plate rigidity formula and its definition; table and long inline formula remain legible. |
| 629 | gain_offset | Gain-plus-offset model shows a full-size plus between gX_pm and delta_pm; quotient and 7/4 example remain clear. |
| 760 | superscript_i | A-hat and K carry superscript i without a stray comma; the two set-difference expressions are legible. |
| 763 | halfwidth | Lowercase r is clear in definition, invariant interval, feedback and hold inequality; displayed formulas fit the text area. |
| 764 | halfwidth_numeric | Continuation example shows r=0.8 and T<=log 2 with the stated numerical bound; no displaced subscripts or clipped symbols. |
| 784 | follett | Mary Parker Follett is explicitly credited in the window-example paragraph; text and its scope qualification are intact. |
| 790 | follett_note | Source note104 includes Follett title, conference date, editors, collection and pages, plus the consulted-excerpt limitation; the note fits cleanly. |
| 1016 | natural_log_key | Notation key explicitly distinguishes Shannon log base2 from natural log; both text and following physical-coordinate log display render correctly. |
| 1025 | f_star | The minimizing function is consistently f_* in its definition and conclusion; the star sits below the baseline and the path-cost proof is legible. |
| 1046 | q_star | q_* is a subscript in both equilibrium definition and exact solution; q_0 remains the initial squared radius. |
| 1049 | interval_K | Appendix F interval K is plain mathematical K in its definition and feedback discussion; formulas fit without clipping. |
| 1050 | interval_K_report, interval_K_hold | The containment glyph followed by K renders properly in F.9; later occurrences of interval K in the handover argument remain intact. |
| 1099 | emphasis_wait | Appendix L preserves the word wait and its italic emphasis in the Figure18 reading paragraph. |
| 1100 | hilbert_H_G1 | Figure37 reading paragraph uses plain Hilbert-space H in both span and join statements; no calligraphic H remains in the inspected passage. |
| 1102 | lukasiewicz | The Ł in Łukasiewicz renders visibly in the Figure33 paragraph; surrounding figure text and formulas remain legible. |

## Evidence and reproduction

`visual_target_anchors.json` records the selection. `run_tools/render_review_pages.py` locates these anchors and regenerates full-page PNGs and the rendering manifest. It marks newly generated images as pending review; rendering alone is not treated as visual inspection. The completed delivered manifest records the actual manual-review receipts separately.

The image files under `final_visual/` total 4.44 MB after lossless compression. The prior RGB encodings totalled 9.22 MB. Both original and delivered screenshot hashes are retained in the manifest.

No master source, figure source, or PDF was changed by this review.
