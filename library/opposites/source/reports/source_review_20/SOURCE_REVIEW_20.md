# Revision 20 independent source review

Review date: 20 November 2026. Reviewer: ChatGPT source-review agent.

## Decision

**No source blocker was found in the reviewed Revision 20 changes.** The incoming master and both change ledgers regenerate byte for byte from the accepted Revision 19 final master. Every supplied checksum passes. The independent checker passes all ten checks, its Revision 19 negative control fails the expected eight checks, and all 23 planted faults are caught by their intended checks.

This is an independent review of the supplied source changes, patch reproducibility, and selected mathematically or editorially sensitive passages. It is **not a new complete proof audit, complete book reading, or certification of the rebuilt PDFs**. The output pipeline, figure contracts, measured Appendix L page writeback, and rendered editions have separate review gates.

The incoming Master 20 must remain byte-exact. The production `Master_20_final` may differ only through the authorized Appendix L page-locator writeback. No incoming master, accepted prior source, or parent-agent package file was altered by this review.

## Sources and immutable identities

Incoming package:

`BUILD_ROOT/rev20/incoming/2026-11-20-4-revision-20`

Accepted base:

`BUILD_ROOT/rev19/clean_release/source/A_Mathematical_Theory_of_Opposites_Master_19_final.txt`

All review outputs are isolated under:

`BUILD_ROOT/rev20/review_source`

| Artifact | SHA-256 |
|---|---|
| Accepted Master 19 final | `04c02870bc4dd8671e6c6a8d2ca13792166c4d9a734dcae607dffb52ca47a6a8` |
| Incoming and regenerated Master 20 | `afddc1c48f5ec8697e9535eee39527d2dc36128489921966effb5fedf2f6dbce` |
| Incoming and regenerated CHANGES_20.tsv | `864223ff19b0a9af577c80c7f0f926ada9ef5877f86dc8309982589aeb497636` |
| Incoming and regenerated EDIT_LOG_20.tsv | `26ddfe8cf83a5ef1b7882dcaffe15e0ca7c3bf871d9cb134069bdf67f7b4cb48` |

The supplied manifest has 39 entries; all 39 match. The sole unlisted file is the checksum manifest itself. The accepted base has 2,255,085 bytes and the incoming master 2,255,295 bytes. Both have 35,648 lines and a trailing newline.

## Reading and execution scope

Before executing the patch, checker, or mutation tests, I read the complete handoff (`2026-11-20-4-for-chatgpt.txt`), all 53 rows of `READ_LOG_20.tsv`, the complete `READ_19_REPORT.txt`, and the complete contents of these scripts:

- `claude_tools_20/patch/make20.py`;
- `claude_tools_20/patch/edits_a.py` through `edits_d.py`;
- `claude_tools_20/check20.py`;
- `claude_tools_20/planted20.py`.

These scripts use the explicitly supplied source and output paths; no network access or arbitrary shell invocation was found in the inspected patch/check scripts. Execution used isolated copies under `review_source/run_tools` and `-I -B`. Regenerated files and mutant copies were written only under `review_source`.

The explicit edits were read in their scripts. All 221 changed source lines were independently compared with the old/new cells in the supplied change ledger, including checking that the ledger has no duplicate or missing changed lines. Selected higher-risk passages were then read in their surrounding definitions, examples, proofs, and source notes. The saved context excerpts record the exact source neighborhoods. This distinction matters: byte-level accounting covers every changed line; contextual mathematical review concentrates on the risk-bearing passages rather than claiming a fresh read of the entire 35,648-line book.

## Executed gates

| Gate | Observed result |
|---|---|
| Package SHA-256 manifest | 39 of 39 entries match |
| Source line accounting | Exactly 221 changed lines; none added or removed |
| Edit accounting | 238 operations: 179 explicit and 59 rule operations |
| Read-log coverage | All 53 rows read; IDs 1–53 present |
| Patch regeneration | Master 20, CHANGES_20.tsv, and EDIT_LOG_20.tsv each byte-identical to incoming |
| Independent checker on Master 20 | D1–D10 pass; exit 0 |
| Negative control using Master 19 | D1, D4, D5, D6, D7, D8, D9, D10 fail; D2 and D3 pass; exit 1 |
| Planted faults | 23 of 23 caught by their intended checks; exit 0 |

The 238 count describes edit operations, not distinct lines. Several operations affect a shared line. `READ_LOG_DISPOSITION_20.tsv` makes each original read-log row's relationship to the changed-line and edit ledgers explicit. Row 1 is a production-pipeline change and therefore has no source edit. Rows 52 and 53 also require downstream rendering or figure-metadata validation. The separate G1 Appendix L correction is included in the disposition table after the 53 original rows.

The checker is usefully independent of the patch scripts, and the mutation suite tests the named intended checks rather than accepting any failure as sufficient. Its scope remains finite: D3 inspects changed-line formula/emphasis syntax; D5 tests listed internal-reference patterns; D9 checks the textual Appendix L register relationships. These tests do not prove all book mathematics, all citations, all rendered glyphs, final pagination, or the complete figure/artifact contract. D2 confirms that change rows name recognized read-log IDs; it does not itself prove that every editorial rationale has been interpreted correctly.

Exact commands, return codes, captured output, and regeneration comparisons are preserved in `executed_checks.json`. Independent manifest and line-accounting evidence is in `source_audit.json`.

## Contextual review of sensitive changes

The source ranges below refer to the incoming Master 20. Both source versions retain the same line count; these numbers identify the reviewed neighborhoods, not newly asserted proof coverage for all intervening chapters.

| Change or risk | Context reviewed | Finding |
|---|---|---|
| Natural-log convention and mutual-information proof | Lines 13350–13585; notation key 32540–32627; row 44 edits | The proof already includes the factor `I(X;Y) log 2 = sum r log(r/s)`. Entropy and mutual information remain in bits; the convexity inequality uses the natural logarithm. Converting `ln` to the stated `log` convention therefore retains the necessary base conversion. Explicit base-two subscripts remain distinct. |
| Three-phase squared-sum identity and local expansion | 15990–16055 and 16077–16117 | The replacement of capital Sigma text with a summation command expresses the intended sum. The identity `Q=(3+|S|^2)/2`, minimum 3/2, and the centered local quadratic coefficient are consistent with the displayed derivation. |
| Partial trace and conjugation | 19448–19506 | The corrected environment overlap uses the state indexed by the second system index, `g_{x'}`, rather than a prime applied to `g_x`. The overlap order agrees with the coefficient `alpha_x alpha_{x'}^*`. |
| Gain and additive offsets | 23284–23335 | The corrected plus signs agree with the subsequent quotient formula and the worked 7/4 example. This repairs the local transcription without changing the intended model. |
| Young's modulus symbol | 22530–22553 | `E_Y` is introduced and used consistently; the physical expression is unchanged. |
| Probabilities, Bell-state labels, and CHSH notation | 18890–18941, 18950–19006, 19040–19122 | `Pr` clearly separates probabilities from projectors and other `P` uses. Local response factors retain their different setting/outcome arguments. The singlet probabilities, marginals, and correlation sign agree. The table minus-sign changes are typographic; they do not change values. |
| Chapter 101 controlled interval and hold bound | 26382–26510 | Renaming the interval half-width to `r` avoids collision with the resource variable `R`. Its definition, feedback law, boundary condition, and hold inequality agree. The example gives `r=0.8` and the stated natural-log time bound. The text retains its explicit limits on transferring the mechanism to claims about persons. |
| Map inversion, typed relations, functionals, and candidate carriers | 9224–9282, 11168–11214, 21909–21934, 21988–22026, 24544–24572 | The calligraphic symbols follow their local definitions. The binary slices `R_k` remain distinct from the typed relation; the dissipation and cost functionals remain distinct from other `D` and `J` roles. The musical candidate carrier declaration matches its later use. |
| Minimizing-function notation | 32862–32897 | `f_*` consistently denotes the minimizing path `f_*(t)=t`, not its cost. The endpoint constraints and the proof of the unique minimizer are retained. |
| Amplitude equilibrium notation | 33607–33640 | `q_*` denotes the fixed point of `q'=2 mu q-2 g q^2`, while the solution continues to carry the initial value `q_0`. No initial condition was silently replaced. |
| Appendix F interval notation | 33718–33800 | Plain `K` consistently names the interval. The required separator after `subseteq` prevents a command from running into the following letter. The feedback, disturbance, and hold-gap reasoning remain intact. |
| Appendix L Hilbert-space notation | 34890–34915 | The G1 correction to `H` matches the existing intended Figure 37 notation. It is a letter-style correction, not a change of space or construction. |
| Internal-source references and scope statements | Saved `risk_references.txt`, particularly 26905–26950, 27128–27145, 27657–27680, 27769–27791, 27963–27988, 28119–28140, 31300–31356, 31915–31930, 32050–32065 | Removed internal-project pointers leave the relevant definitions or adopted practical commitments in the book's own voice. Nearby limits on guarantees, empirical claims, and model transfer remain. No newly unqualified empirical or causal guarantee was found in these reviewed passages. |
| Follett attribution | 27080–27095 and the revised source note [104] | The window example and bibliographic attribution agree with a retrieved primary-text excerpt. See the separate source verification below. |

The logarithm point deserves particular attention because a silent base change would affect the proof. Here the necessary `log 2` multiplier is already present in the displayed information identity. The revised explanatory sentence and notation key make its use of natural logarithms explicit; the information units remain bits. This is a confirmed consistency point, not an unresolved reservation.

## Primary-source attribution and the four outstanding URLs

The newly attributed Follett example was checked against the three-page primary-text excerpt at:

[Mary Parker Follett, “Constructive Conflict” — primary-text excerpt](https://psychsafety.com/wp-content/uploads/2025/11/FollettConstructiveConflict.pdf).

The excerpt's heading identifies the January 1925 conference paper and the 1973 Fox/Urwick collection, pages 1–20. Its library-window example describes satisfying the desire for fresh air while avoiding a direct draft by opening a window in the adjoining room. That supports the book's attribution and broad paraphrase. The book explicitly says it consulted an excerpt. This review does not claim inspection of the entire printed 1973 volume or independent confirmation of its complete pagination. Retrieval reference: `turn155514907view0`.

The earlier Revision 19 recheck report—not the older raw URLCHECK table—identifies the four remaining inaccessible addresses. A new direct web retrieval of each exact address gave:

| Exact address | Revision 20 retrieval result |
|---|---|
| `https://viva.pressbooks.pub/openmusictheory/chapter/species-counterpoint/` | HTTP 403; not confirmed |
| `https://www.gutenberg.org/files/216/216-h/216-h.htm` | HTTP 503; not confirmed |
| `https://www.gutenberg.org/files/55108/55108-h/55108-h.htm` | HTTP 503; not confirmed |
| `https://www.sciencedirect.com/science/article/pii/S001999586590241X` | HTTP 403; not confirmed |

These retrieval failures do not establish that the URLs are broken. No signed-in session or access-control workaround was used. Exact retrieval receipts are recorded in `URL_FOLLOWUP_20.json`; this was a recheck of the four known exceptions, not a fresh audit of every book URL.

## Handoff reconciliation and production obligations

Historical descriptions must not be carried into the final report as independently established counts. The handoff's opening correctly says 221 changed lines, but its later visual-spot-check sentence says 219. The executable ledgers and independent comparison establish 221. Likewise, READ_LOG row 1 retains an earlier 32-of-157 URL description, while the later handoff gives different URL accounting. Subsequent K3 inspection found that the supplied occurrence tool double-counts a directory URL inside two longer URLs: on the draft its 159 matches correspond to 157 nonoverlapping printed occurrences, all whole, across 146 distinct addresses. The same result is confirmed on the final PDF; see `K3_FINAL_VALIDATION_20.md` and `K3_FINAL_URL_OVERLAP_AUDIT_20.json` for the exact distinction. None of these accounting descriptions indicates a source-regeneration failure.

The original row 1 proposal uses `\raggedright`; the final handoff supersedes that implementation with a fil-based right skip that preserves the established indentation, together with zero URL muskip. This source review does not substitute the older proposal for the final pipeline instruction.

The three Appendix L figure-number swaps are source changes with downstream consequences: 4/5, 14/15, and 33/34. Stable figure IDs, placement anchors, titles, and operation memberships must remain the basis of the figure comparison. The production review must verify the metadata and visible placement, including the operation cross-reference updates named in the handoff. The source checker alone cannot certify those artifacts.

The new source still carries prior page locators. The production build must measure the rebuilt complete edition, write back only authorized Appendix L page fields, rebuild, and verify that a further measurement yields no locator changes. The protected incoming Master 20 and the page-updated final master should be delivered as distinct artifacts with their hashes.

Prose emphasis converted to Markdown and the literal Ł correction require the planned HTML/EPUB and PDF inspection. A source delimiter check does not demonstrate that every output format renders those changes correctly.

## Limits to retain in the final handoff

- This review did not read the entire new book again or re-prove every result. Claude's stated complete read of Revision 19 is a supplied claim with its own recorded scope; it is not presented as a new ChatGPT whole-book audit.
- The supplied checker and 23 mutations are finite regression gates, not formal verification of the mathematics.
- No fresh Lean execution was performed by this source-review agent.
- Final PDF pagination, all page visuals, font/glyph rendering, complete figure contracts, and final Appendix L writeback belong to the separate production review.
- The Legge, Hegel, and Kybalion quotations were not independently rechecked against their complete source works here.
- The Follett verification used the identified primary-text excerpt; it was not a full bibliographic audit of the original printed collection.
- The four URLs above remain unconfirmed after exact-address retries. No assertion that all book URLs are live is supported by this work.

These limits do not block the authorized rebuild. They define what this source review can support and what the final production report must attribute to its own evidence.

## Reproducible patch command

Use a dedicated output directory, not the protected incoming package:

```bash
python3 -I -B \
  BUILD_ROOT/rev20/incoming/2026-11-20-4-revision-20/claude_tools_20/patch/make20.py \
  BUILD_ROOT/rev19/clean_release/source/A_Mathematical_Theory_of_Opposites_Master_19_final.txt \
  OUTPUT_DIR
```

The positional arguments are the accepted base master followed by the output directory. The patch writes Master 20, CHANGES_20.tsv, and EDIT_LOG_20.tsv there. The checked base hash is enforced by the script. `-B` prevents creation of bytecode files beside the inspected imports.

## Evidence files

- `source_audit.json`: manifest entries and hashes, master identities, exact changed-line accounting, pre-execution script-reading record.
- `executed_checks.json`: full commands and output, checker/control/mutation results, three regeneration comparisons.
- `READ_LOG_DISPOSITION_20.tsv`: all 53 source read-log rows plus G1, with edit and changed-line counts and production dependencies.
- `URL_FOLLOWUP_20.json`: the four exact-address retrieval results and the Follett source pointer.
- `check_master20.log`, `negative_control_master19.log`, `planted_faults.log`: concise executable gate logs.
- `contexts/risk_math_1.txt`, `risk_math_2.txt`, `risk_notation.txt`, `risk_references.txt`, `risk_appendices.txt`: source neighborhoods reviewed in full for the contextual findings above.

The regenerated master/ledgers, copied inspected scripts, and all 23 mutation copies remain under the review directory for reproduction. The mutation copies need not be included in a normal reader-facing release; the preserved scripts, commands, and result logs describe how to reproduce them.

## Final-release companion evidence

The subsequent final complete PDF has SHA-256 `3e5e16f5940a1e92170330934db7e40b75555bc6de6840a436ab14de507b657d` and 1123 pages. Its final master has SHA-256 `66115988c72586b54615f76f51464cf4d9c09406fa6c599d220c9f2ed0b2db37`. Final K3 execution confirms 157 nonoverlapping printed URL occurrences across 146 distinct addresses, no gaps or missing source addresses, and no changed indentation classifications among 119 compared notes. The supplied occurrence tool reports 159 overlapping matches; the independent audit documents the two-prefix overcount. Thirty selected final-PDF pages were manually inspected for 31 mathematical/citation anchors with no target rendering defect found. See `K3_FINAL_VALIDATION_20.md` and `FINAL_TARGETED_VISUAL_REVIEW_20.md` for exact scope, commands and image evidence. These later checks supplement the source gate above; they do not expand it into a full new proof or whole-book visual audit.
