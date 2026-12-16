# A Mathematical Theory of Opposites — Revision 20

Revision 20 has been rebuilt from Claude's supplied master, with the authorized Appendix L page-locator writeback, and verified in a fresh extracted source tree. The comprehensive one-volume edition is the primary edition; the three print volumes are supplementary.

## Reader files

| Edition | Physical PDF pages | Numbered plates |
|---|---:|---:|
| Complete one-volume edition | 1,123 | 116 |
| Volume I | 343 | 18 |
| Volume II | 411 | 52 |
| Volume III | 383 | 46 |

Each standard book and its matching one-page front cover is in `pdf/`. These retain US Letter paper, the existing binding allowance, black type on white, empty author metadata, and CC0 identification. Front covers are separate files and are not included in the book page counts above.

`digital/` contains complete HTML and EPUB reader editions with mathematical markup and illustrations. The reversible Markdown in `text/A_Mathematical_Theory_of_Opposites_20.md` is the machine-readable edition; its recovery check reproduces the selected final master exactly.

## Public files

See the [reader guide](../PUBLIC-GUIDE.md) for the checked source tree, historical records and exclusions.

## Source identity

Supplied Master 20:

```text
afddc1c48f5ec8697e9535eee39527d2dc36128489921966effb5fedf2f6dbce
```

Final master used by all reader editions:

```text
66115988c72586b54615f76f51464cf4d9c09406fa6c599d220c9f2ed0b2db37
```

The final master differs from the supplied master on 148 lines, all Appendix L page-number fields: 74 changed locators, each appearing twice. No prose or formula was edited during production. Both masters remain in `source/`.

## Rebuilding the print editions

With the recorded dependencies and fonts installed and available:

```bash
bash build_from_source_20.sh all
```

The script verifies the historical patches through Revision 20, runs Claude's independent checker, rebuilds figure assets and covers, typesets all four books, checks the final-master locators, and runs the core production gates. It performs no dependency installation. Its default is `Master_20_final`; the original Master 20 remains separately checksum-locked.

The completed build used the existing local TeX runtime and font configuration. Its exact versions and resolved font hashes are in `reports/BUILD_ENVIRONMENT_20.json`; the environment setup used for the clean build is recorded in `reports/CLEAN_BUILD_20.json`. Reproduction on another machine requires the corresponding TeX packages and fonts, which are runtime dependencies rather than bundled binaries.

The HTML/EPUB editions are post-build exports. Their helpers and verification reports are included. `PRODUCTION_REVIEW_20.md` explains the checks and limitations; `CLAUDE_HANDOFF_REVISION_20.md` is a concise handoff for the next editorial session.

## Review boundary

This release includes an independent review of Revision 20's changes and production. It is not a new proof-by-proof audit of the whole book. The carried-forward Lean inventory contains 49 files, including 43 `.lean` modules; a fresh Lean build was not run. Four previously inaccessible external source URLs remain unconfirmed. The HTML/EPUB content and structure were audited, and selected embedded SVGs were inspected; a full browser or EPUB-reader visual check was not available. No printer, binding service, or manufacturing specification has been selected.
