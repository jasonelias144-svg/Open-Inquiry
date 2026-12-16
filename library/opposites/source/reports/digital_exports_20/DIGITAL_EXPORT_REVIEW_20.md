# Revision 20 digital export review and independent handoff checklist

## Final digital result

The complete HTML and EPUB reader editions passed the independent source, text,
formula, illustration, metadata, navigation, and package-structure audit against
`A_Mathematical_Theory_of_Opposites_Master_20_final.txt`.

Final master SHA-256:
`66115988c72586b54615f76f51464cf4d9c09406fa6c599d220c9f2ed0b2db37`

The immutable supplied Master 20 remains:
`afddc1c48f5ec8697e9535eee39527d2dc36128489921966effb5fedf2f6dbce`

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `digital/A_Mathematical_Theory_of_Opposites_20.html` | 46,784,678 | `9362ea01d62bafb17379a0751753d6a1f323bd5d8eeee5e802dc576d4bbf1bda` |
| `digital/A_Mathematical_Theory_of_Opposites_20.epub` | 7,588,393 | `f06c20db6e0e3ea777c22b5df95e89f75560539e59e8214aa0fdf8677f827936` |
| `text/A_Mathematical_Theory_of_Opposites_20.md` | 2,368,175 | `c0c2fb9ff3c9977532eb07407b7200fd240e2308f6013c394ade98c5feaf72ed` |

The HTML embeds its styles and all SVG images. The EPUB bundles its styles and
all SVG images. Neither reader edition needs an external image directory or a
network request to display its book content. The large HTML file reflects the
complete book, embedded formula markup, and vector plates; a separate Digital
ZIP is appropriate for delivery. The actual archive size belongs to the final
packaging check.

## What the audit establishes

The reversible Markdown is the source-preserving artifact. Removing its machine
note and 116 inserted figure-description blocks recovers the final master byte
for byte. The digital heading transformation combines two-line chapter headings
without changing their words. It adds navigable chapter, appendix, and figure
identifiers.

The independent audit reads the original machine Markdown and the navigation
intermediate separately, then reads the actual HTML and every EPUB spine item.
It compares ordered prose/code tokens with explicit formula-position markers;
it separately compares each complete TeX formula annotation, in order. Unicode
compatibility normalization accommodates ordinary presentation forms. This is an
all-token and formula-source comparison, not a claim that every punctuation mark
or every rendered formula was visually inspected.

| Check | Final result |
|---|---:|
| Selected master recovered byte for byte | Pass |
| Figure titles, openings, readings, and scopes matched to synchronized records | 116 of 116 |
| Distinct glossary headwords | 119 |
| Prose/code and formula-position tokens preserved in each reader edition | 323,422 |
| Original TeX formula annotations preserved in each reader edition | 13,904 |
| Unhandled raw-TeX nodes | 0 |
| Chapter / appendix / figure destinations | 132 / 13 / 116 |
| Internal HTML links resolved | 161 |
| Internal EPUB links resolved | 325 |
| EPUB spine documents parsed and compared | 162 |
| Numbered vector plate images | 116 |
| Inline vector diagrams | 4 |
| Appendix M construction plate | 1 |
| Embedded/bundled SVG images with matching source hashes and alt text | 121 in each format |

The output metadata identifies **A Mathematical Theory of Opposites**, Revision
20, dated 2026-11-20, dedicated under CC0. No author metadata was added. The HTML
and EPUB both identify the exact final master; the EPUB identifier contains its
SHA-256. ZIP integrity, XML parsing, manifest resources, unique identifiers, image
resources, fragment targets, and the required first uncompressed EPUB `mimetype`
entry all passed.

The 116 numbered plate SVGs come from the existing public vector PDFs. Their
stable source IDs are matched to the current reading-number concordance before
conversion. All glyphs become vector outlines, avoiding dependence on a reader's
installed fonts for the plate images. The four inline drawings are compiled from
the unchanged `diagrams/inline_*_19.tex` drawing sources using the current diagram
styles. They are placed at the four original Mermaid blocks. The original
Mermaid source remains available in optional disclosures, so it is retained
alongside the rendered drawings. The Appendix M construction plate preserves its
complete caption, geometry, equations, and explanatory text.

The count is **116 numbered plates plus five other illustrations**, not 121
numbered figures. Meaningful alternative text accompanies every image, and the
full figure-description prose remains available as ordinary reading text.

## Explicit rendering conversions

The audit found two legacy math font declarations that Pandoc could not convert
to MathML, and two prose font wrappers that Pandoc would otherwise omit. The
following four conversions occur only in the digital rendering intermediate:

| Original source | Render input / output | Effect |
|---|---|---|
| `P_{\rm net}` | `P_{\mathrm{net}}` | Equivalent roman font syntax accepted by the MathML writer |
| `Q_{\rm total}` | `Q_{\mathrm{total}}` | Equivalent roman font syntax accepted by the MathML writer |
| `\textrm{Outcome}` in Figure 86 | `Outcome` | Retains the prose word while removing only its font wrapper |
| `\textrm{Stock}` in Figure 86 | `Stock` | Retains the prose word while removing only its font wrapper |

The original TeX strings are restored in the MathML annotations after rendering.
The master, figure records, and reversible Markdown are unchanged by these
conversions. The independent audit checks the exact two math replacements and
the exact two retained prose words. No other raw-TeX content was silently dropped.
Original raw HTML in the machine input was also inspected: it consists only of
comments, including the machine-note and figure insertion markers.

## Rendering evidence and limits

Fifteen samples were rendered from SVG bytes extracted from the actual final
HTML: Figures 4, 5, 14, 15, 33, 34, 37, 86, 96, and 116; all four inline diagrams;
and the Appendix M construction plate. The retained contact sheets were
inspected. No missing drawing, clipped overall image, displaced label, or missing
construction-plate caption/equation was observed. The four standalone inline
PDF diagrams were also inspected at a larger scale during the preliminary proof.

This is SVG asset inspection. It does **not** certify HTML page layout, browser
MathML rendering, or a particular EPUB reading application.

An attempted Chromium HTML visual check failed at browser startup, before the
book was loaded. Chromium reported `socket() failed: Operation not permitted (1)`
and aborted. The exact observed failure messages are retained in
`reports/digital_exports_20/browser_review/BROWSER_RENDER_ATTEMPT_20.json`.
No browser screenshots or browser layout validation were obtained. No further
Chromium attempts were made. No separate EPUB-reader test or formal EPUBCheck
validation was performed. Formula display, SVG support, and optional disclosure
behavior remain dependent on the reading application. The primary PDFs have a
separate visual review and remain the fixed-layout reference editions.

This digital audit preserves external URLs but does not test their availability.
The source review's URL checks and the PDF's printed-URL geometry checks are
separate evidence.

## Independent handoff acceptance checklist

This checklist was derived from the complete Revision 20 handoff,
`READ_19_REPORT.txt`, and the preceding README, handoff, and production review.
The following saved final-build reports were checked for their explicit results;
their specialist tests are not represented as having been rerun by the digital
reviewer.

| Requirement | Final evidence / disposition |
|---|---|
| K1 supplied source and authorized patch | `reports/CHECK_CLAUDE_20.txt` passes D1-D10; the supplied-source SHA remains locked |
| Final source immutability | `FINAL_MASTER_WRITEBACK_20.json` records only 148 Appendix L page-number lines changed, with line count unchanged; these are 74 figure locators appearing twice |
| K2 ordering and identity | Current stable-ID mappings and all 116 image headers agree; separate figure-owner evidence covers titles, chapter labels, operation indexes, all live reference targets, and the six renumbered plates |
| K3 printed addresses | Source reviewer reports 157 actual nonoverlapping printed occurrences, 146 distinct, and zero internal gaps in the final Complete PDF; the old tool's 159 matches double-count two Mutopia directory prefixes |
| K3 paragraph indentation | Source reviewer reports 119 notes compared between the Revision 19 and Revision 20 Complete PDFs, 50 classified as indented in both, zero changed; 119 is not the number of indented notes |
| K4 selected source and text safety | Final filename/hash in machine note and digital metadata; reversible Markdown and complete digital preservation audit pass |
| K5 locator writeback and fixed point | `BUILD_RESULT_20.json` and `ATLAS_OVERLAY_CHECK_20.json`: final-master mode, initial measured values match final master and atlas, zero locator changes |
| K6 print architecture | QC reports Complete 1,123 pages; Volumes I/II/III 343/411/383 pages; four front covers; US Letter retained |
| Character inset and metadata | Final QC reports minimum visible-character inset 37.828 pt, zero characters outside 36 pt; current machine-note identity, empty author, and CC0 checks pass |
| Section placement | Identity-based anchor report passes; every required plate occurs after its own source anchor |
| Source/layout checks | All 43 saved source/layout checks pass |
| Short tables | All 301 short tables pass compiled boundary checks; 50 longer tables remain a separate class |
| Inline diagrams in PDFs | All four protected introductory paragraph/drawing blocks pass compiled page-boundary and provenance checks |
| Clean rebuild | `CLEAN_BUILD_20.json`: 350 of 350 inputs unchanged during the clean final-mode build; QC passes. A later documented digital-only update changes three of those files; the other 347 still match |
| Production scanners and targeted visuals | Specialist reports retain actual findings and adjudications; scanner success is not substituted for visual review |
| Lean companion | Preserve the existing 49 files; no fresh Lean execution or broader proof claim is made by this export work |
| Final package sizes/manifests | Release owner completes the separate archive and combined-manifest checks after all reports are collected |

K3 final detail was read in the source reviewer’s retained `K3_FINAL_VALIDATION_20`
and `K3_FINAL_URL_OVERLAP_AUDIT_20` reports under
`reports/source_review_20/`. The corrected occurrence and indentation counts above
supersede trial or overlapping-match counts.

## Rebuild and retained evidence

After the final PDF build has generated the final machine Markdown, run from the
release root in the established TeX environment:

```sh
python tools/generate_digital_exports_20.py \
  --master source/A_Mathematical_Theory_of_Opposites_Master_20_final.txt
```

The renderer defaults to `digital/` and `reports/digital_exports_20/`. It uses
Pandoc 3.1.11.1, Python with PyMuPDF/lxml, and the existing XeLaTeX/font runtime for
the four inline diagrams. The retained environment report identifies the actual
versions. It does not install dependencies or contact the network.

The digital-only support files are `tools/generate_digital_exports_20.py`,
`tools/generate_vector_assets_20.py`, `tools/verify_digital_exports_20.py`, and
`tools/digital_export_20.css`. Three preliminary digital helper versions were present in the clean-build
candidate: the digital renderer, digital verifier, and CSS. These three files
were updated after the successful PDF build; the vector-asset helper is newly
added. `POST_BUILD_DIGITAL_DELTA_20.json` records their exact before/after hashes,
the unchanged PDF-core files, and the final output-audit binding. All other 347
inputs in the historical 350-file inventory remain byte-identical. The original
350-unchanged-during-build report is retained as historical evidence, not as a
claim that the three later digital updates never occurred.

Principal evidence is retained under `reports/digital_exports_20/`:

- `DIGITAL_EXPORT_AUDIT_20.json`: complete preservation, metadata, navigation,
  image, and EPUB structure results, bound to final output hashes.
- `VECTOR_ASSETS_20.json`: source hashes, stable IDs, image hashes, dimensions,
  vector-path inventory, alt text, and renderer environment.
- `POST_BUILD_DIGITAL_DELTA_20.json`: exact three digital-only updates, the
  newly added helper, unchanged PDF-core hashes, and final output-audit binding.
- `MATH_RENDER_NORMALIZATION_20.json` and `PROSE_RENDER_NORMALIZATION_20.json`:
  exact rendering-only transformations.
- `inline_diagrams_20.tex`, `.pdf`, and compilation logs: independent standalone
  drawings made from the unchanged inline sources and current styles.
- `svg_review/`: actual embedded-SVG sample PNGs, contact sheets, and hash-bound
  inspection receipt.
- `browser_review/BROWSER_RENDER_ATTEMPT_20.json`: the unsuccessful browser-start
  receipt and its explicit scope.

The printer/binder decision remains after this text round. Separate front covers
are not a finished spine or wraparound design. This export does not establish a
provider-specific print specification or place any printing order.
