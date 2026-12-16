#!/usr/bin/env bash
# Source-derived rebuild of all four Revision 15 proof PDFs.
# Requires xelatex, pandoc, Python 3 + pymupdf. Does not edit Master 15.
set -euo pipefail
cd "$(dirname "$0")"
MODE="${1:-prepare}"
[[ "$MODE" == "prepare" || "$MODE" == "all" ]] || { echo "Usage: $0 prepare|all" >&2; exit 2; }
( cd assets
 xelatex -interaction=nonstopmode -halt-on-error TOO_taijitu_upright_11.tex >/dev/null
 xelatex -interaction=nonstopmode -halt-on-error TOO_taijitu_construction_plate_11.tex >/dev/null
)
python build_covers_15.py
python figures/rebuild_all_figures.py --jobs 4
python figures/rebuild_public_08.py
python figures/audit_labels_08.py
python TOO_retypeset_pipeline_15.py
python generate_machine_exports_15.py
mkdir -p build
rm -f build/assets
ln -s ../assets build/assets
if [[ "$MODE" == "prepare" ]]; then exit 0; fi
pandoc_one() {
 local name="$1" md="build/${name}.md" extra=()
 [[ "$name" == "Complete_Master" ]] && { md="build/Complete_Master_math.md"; extra=(--template=too_latex_template.tex); }
 pandoc "$md" -f markdown+raw_tex+tex_math_single_backslash+autolink_bare_uris \
   -t latex -s --number-sections "${extra[@]}" \
   -V documentclass=book -V classoption=twoside,openany -V fontsize=11pt \
   -V geometry:paperwidth=8.5in -V geometry:paperheight=11in \
   -V geometry:inner=1.20in -V geometry:outer=0.88in \
   -V geometry:top=0.95in -V geometry:bottom=0.94in \
   --include-in-header=build/header.tex -o "build/${name}.tex"
 python typeset_adjustments_15.py "build/${name}.tex"
}
latex_three() {
 local name="$1" prefix="$2"
 (cd build && for pass in 1 2 3; do
    xelatex -interaction=nonstopmode -halt-on-error "${name}.tex" >"../typeset_${prefix}_pass${pass}.log" 2>&1
  done)
}
for v in I II III; do pandoc_one "Volume_${v}"; latex_three "Volume_${v}" "Volume_${v}"; done
pandoc_one Complete_Master; latex_three Complete_Master Complete
# Reconcile atlas page locators against the current PDF. This changes only
# generated atlas data and the generated Appendix L in the PDF, not the master.
python synchronize_atlas_pages_15.py
python TOO_retypeset_pipeline_15.py
python generate_machine_exports_15.py
pandoc_one Volume_III; latex_three Volume_III Volume_III
pandoc_one Complete_Master; latex_three Complete_Master Complete
python qc_revision_15.py
