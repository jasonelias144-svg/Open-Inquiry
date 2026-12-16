#!/usr/bin/env bash
# Revision 18: one self-contained, logged rebuild from the shipped source.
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
    printf 'REVISION 18 %s BUILD COMPLETED SUCCESSFULLY\n' "$mode"
  else
    printf 'REVISION 18 %s BUILD FAILED (exit %s)\n' "$mode" "$status"
  fi
}
trap finish EXIT
printf 'REVISION 18 %s BUILD STARTED\n' "$mode"
printf 'Verifying the complete supplied patch chain (15, 16, 17, 18).\n'
bash verify_patch_15.sh
bash verify_patch_16.sh
bash verify_patch_17.sh
bash verify_patch_18.sh
"${AMTO_PYTHON:-python3}" run_revision18_build.py "$mode"
