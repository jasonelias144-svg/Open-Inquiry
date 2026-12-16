#!/usr/bin/env bash
# Revision 19: logged source verification and rebuild; requires installed dependencies.
set -euo pipefail
cd "$(dirname "$0")"
mode="${1:-all}"
case "$mode" in all|prepare|typeset) ;; *) printf 'Usage: %s [all|prepare|typeset]\n' "$0" >&2; exit 2;; esac
mkdir -p logs reports build text pdf covers
if [[ "$mode" == all ]]; then
  console=logs/full_build_console.log
else
  console="logs/${mode}_build_console.log"
fi
exec > >(tee "$console") 2>&1
finish() {
  status=$?
  if (( status == 0 )); then
    printf 'REVISION 19 %s BUILD COMPLETED SUCCESSFULLY\n' "$mode"
  else
    printf 'REVISION 19 %s BUILD FAILED (exit %s)\n' "$mode" "$status"
  fi
}
trap finish EXIT
printf 'REVISION 19 %s BUILD STARTED\n' "$mode"
printf 'Verifying the supplied patch chain (15, 16, 17, 18, 19).\n'
bash verify_patch_15.sh
bash verify_patch_16.sh
bash verify_patch_17.sh
bash verify_patch_18.sh
bash verify_patch_19.sh
printf 'Checking the locked Master 19 against its supplied read log and Revision 18 atlas locators.\n'
"${AMTO_PYTHON:-python3}" -I tools/check19.py \
  source/A_Mathematical_Theory_of_Opposites_Master_18.txt \
  source/A_Mathematical_Theory_of_Opposites_Master_19.txt \
  CHANGES_19.tsv READ_LOG_19.tsv reports/FIGURE_PAGE_LOCATORS_18.json \
  | tee reports/CHECK_CLAUDE_19.txt
export AMTO_REVISION=19
"${AMTO_PYTHON:-python3}" run_revision19_build.py "$mode"
