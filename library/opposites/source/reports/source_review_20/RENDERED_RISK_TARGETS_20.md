# Revision 20: targets for rendered-page inspection

These are selected changed passages with elevated risk of a visually misleading formula or lost text. Final page numbers must be located in the rebuilt PDF. Source lines refer to the byte-locked incoming Master 20. This list defines a targeted visual review; it does not claim a complete visual or mathematical audit of the book.

| Priority | Exact source section and line anchor | What to inspect in the final render |
|---|---|---|
| A | §43.4, lines 13419–13454; convention first introduced in §18.2, line 7693; Appendix B.6 | Natural `log` convention; visible `I(X;Y) log 2` multiplier; base-two entropy remains `log_2`; no clipping or wrong subscript after replacement. |
| A | §70.3, line 19478 | Environment overlap reads `⟨g_{x′}\|g_x⟩`: the prime belongs to the index `x′`, not to the symbol `g`. |
| A | §85.8, line 23307 | Measured gain-plus-offset model renders `y_± = g X_± + δ_±`; the plus must be a full-size addition sign between terms, not part of the subscript. |
| A | §101.4, line 26401 | Thin space before superscript `i` in both `Â_H` and `K_H`; no stray superscript comma. |
| A | §68.5 probability table, line 18917; §68.7, lines 18963–18966; §68.8, line 18990 | Upright `Pr`; correctly aligned joint-probability table; uniform mathematical minus signs; singlet factor and its minus sign remain clear. |
| A | §68.12, lines 19073–19079 | The local-model integral uses `Pr(s\|x,λ) Pr(t\|y,λ)` with the two different setting/outcome pairs legible; inspect the line break and integral expression together. |
| A | §82.9, line 22547 | Plate modulus consistently has subscript `Y` in `E_Y`; the fractions and exponents remain legible in the long sentence. |
| A | §101.7–101.8, lines 26459–26495 | Half-width `r` in definition, interval, feedback, boundary and hold inequality; resource ceiling `R` in §101.5 remains visually distinct; `r=0.8` and `log 2` example retained. |
| A | §104.2, line 26930, and source note [104], line 27092 | Follett's name and credit visible; source note retains the excerpt limitation and full bibliographic wording; line wrapping and indentation clear. |
| B | §22.5, line 8905, plus representative row-23 prose such as lines 11463 and 23715 | Split inline formulas keep prose commas outside math; `At 0, q∘p` reads naturally; inline formula/condition boundaries do not create detached punctuation or poor wrapping. |
| B | §46.7, line 14146; §50.9, line 14977; §59.3, lines 16837–16849 | Error variable `e` remains distinct from upright `exp(...)`; exponent arguments and adjacent products are not conflated by line breaking. |
| B | §49.8, line 14746 | Bell and mixture state labels have upright B/M subscripts in the table, matching their definitions and distinct from subsystem notation. |
| B | §55.8, line 16042, and §55.11, line 16101 | Actual summation operators with the intended limits; no residual capital-letter Sigma standing for a sum. |
| B | Appendix F.5, line 33624; Appendix C.11, lines 32878 and 32888; Appendix F.8–F.10, lines 33718–33800 | `q_*` and `f_*` use subscript stars consistently; plain interval `K`; no fused `subseteqK` command, missing containment glyph, or displaced symbol. |
| B | Appendix L reading paragraphs, particularly lines 34895, 34986 and the Figure 37 G1 passage | Emphasized words remain present and italic; the Ł in Łukasiewicz renders; Hilbert space `H` agrees with Figure 37. HTML/EPUB require separate inspection because a correct PDF does not establish their text survived conversion. |

The current source headings above take precedence over imprecise historical read-log labels. In particular, the CHSH local-model passage is §68.12 (not Chapter 69), and the local three-phase stability passage at line 16101 is §55.11 (not §55.10). No master heading was changed to achieve these corrections; these are the headings actually present at the source locations.

For the final pass, record the exact PDF filename, file hash, PDF page index, visible printed page label, screenshot path, and observed result for each inspected target. The separate production reviewer should cover all three swapped figure pairs and measured Appendix L locators.
