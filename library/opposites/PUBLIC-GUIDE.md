# Reproduce Revision 20

[Read the book](wiki/README.md) · [Find a concept](wiki/concepts.md) · [Open the proof register](lean/PROOF_REGISTER.tsv)

The [final master](source/source/A_Mathematical_Theory_of_Opposites_Master_20_final.txt) is the reference text. The [editorial master](source/source/A_Mathematical_Theory_of_Opposites_Master_20.txt) precedes the last page-number update. They differ on 148 lines in Appendix L. Each of 74 changed figure locations appears in two lists.

## Follow one result

Start with [the four cases in §14.1](wiki/text/chapter-14.md#section-14-1). Take a set of two elements and put just the first element in both subsets. The first element witnesses overlap. The second witnesses a gap. Now remove the second element from the underlying set. Overlap survives, and the gap disappears.

Read [Result 14.2.1](wiki/text/chapter-14.md#section-14-2) and find `result_14_2_1` and `result_14_2_1_one_case` in [Ch14.lean](lean/AMTO/Ch14.lean). Which statement rules out an overlapping pair with a gap on a one-element set?

## Check a fresh copy

From this directory, run the first two checks with Bash, GNU Coreutils and Python 3.10 or later.

```sh
bash tools/verify.sh
python3 -B tools/check_wiki.py
```

The first command checks the [public inventory](MANIFEST.tsv) and files against [RECORD.sha256](RECORD.sha256), including the nested checksum lists. The second checks 3,462 internal links, 119 glossary entries and 121 illustrations against the EPUB. The illustrated reader spans 132 chapters and 13 appendices.

For the next two checks, install Pandoc 3.1.11.1, PyMuPDF and lxml. The [production environment](source/reports/BUILD_ENVIRONMENT_20.json) records the original versions and font hashes.

```sh
python3 -B tools/build_wiki.py --check
python3 -B tools/check_digital.py
```

The first rebuilds the reading edition in a temporary directory. The second checks both Appendix L locator lists, matches the four book PDFs against production hashes, reconstructs the final master from Markdown, then compares the HTML and EPUB with the text and 13,904 formula annotations. Both checks passed on this export. They do not establish rendering quality in every reader or the continued availability of external sources.

## Replay the edits

Use Bash, GNU patch, Python and Pandoc. These commands run in a temporary copy so that generated files stay separate from the record.

```sh
work=$(mktemp -d)
cp -R source/. "$work/"
(
  set -e
  cd "$work"
  for n in 15 16 17 18 19 20
  do
    bash "verify_patch_${n}.sh"
  done
  python3 -I -B claude_tools_20/check20.py \
    source/A_Mathematical_Theory_of_Opposites_Master_19_final.txt \
    source/A_Mathematical_Theory_of_Opposites_Master_20.txt \
    CHANGES_20.tsv READ_LOG_20.tsv
)
```

The six patch checks passed. The final replay reproduced the editorial master and both edit ledgers byte for byte. Its 238 edits changed 221 lines. All ten independent source checks passed. Compare [the edit log](source/EDIT_LOG_20.tsv) with [the changed lines](source/CHANGES_20.tsv) to see why their counts differ.

## Rebuild the book and proofs

For print layout, use a copy of `source/` as above. Follow [the build notes](source/README_REVISION_20.md) and run `bash build_from_source_20.sh all` inside that copy with TeX Live 2025, the recorded fonts and the other listed dependencies. The [earlier comparison](reviews/claude/2026-11-20-5-revision-20-review/REVIEW_20_RETURN.txt) observed that TeX Live 2023 placed Figures 107–116 one page later. Keep the page-number check enabled. The published PDFs are the reference layout. For digital output, see [the export script](source/tools/generate_digital_exports_20.py) and [the production review](source/PRODUCTION_REVIEW_20.md).

The [Lean companion](lean/README.md) pins Lean and Mathlib at v4.36.0. The recorded audit covers 159 labelled results. It reports 150 fully formalized, seven partially formalized and two checked by reading. The register uses Master 18 line numbers. See [the earlier audit](../press/runs/a-theory-of-opposites/proof-audit.md) for the Master 16 record. This export check did not recompile Lean or retypeset the print edition.

## Scope and attribution

[Masters 05–20](masters/), [technical review packages](reviews/claude/), [the source tree](source/) and [the reader](wiki/README.md) are included. Early drafts tied to unpublished manuscripts, private correspondence, transfer archives and internal delivery records are excluded. The release preserves the book's [authorship statement](wiki/text/how-this-book-was-made.md), [CC0 dedication](LICENSE) and the separate terms on outside quotations.

The public manifests were rebuilt for this tree. Some build and review paths were normalized to remove machine-specific details. Historical reports describe the original production process and can refer to omitted inputs or prior hashes. Use the current manifest when checking this copy. [The archived workflow](recipes/verify.yml.txt) is provided as text.
