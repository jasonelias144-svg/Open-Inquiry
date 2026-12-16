#!/usr/bin/env bash
# Revision20: source verification and local rebuild with installed dependencies.
set -euo pipefail
cd "$(dirname "$0")"
mode="${1:-all}"
case "$mode" in all|prepare|typeset) ;; *) printf 'Usage: %s [all|prepare|typeset]\n' "$0" >&2; exit 2;; esac
mkdir -p logs reports build text pdf covers
if [[ "$mode" == all ]]; then
  console=logs/full_build_20_console.log
else
  console="logs/${mode}_build_20_console.log"
fi
exec > >(tee "$console") 2>&1
finish() {
  status=$?
  if (( status == 0 )); then
    printf 'REVISION20 %s BUILD COMPLETED SUCCESSFULLY\n' "$mode"
  else
    printf 'REVISION20 %s BUILD FAILED (exit %s)\n' "$mode" "$status"
  fi
}
trap finish EXIT
printf 'REVISION20 %s BUILD STARTED\n' "$mode"
for revision in 15 16 17 18 19 20; do
  bash "verify_patch_${revision}.sh"
done
"${AMTO_PYTHON:-python3}" -I -B claude_tools_20/check20.py \
  source/A_Mathematical_Theory_of_Opposites_Master_19_final.txt \
  source/A_Mathematical_Theory_of_Opposites_Master_20.txt \
  CHANGES_20.tsv READ_LOG_20.tsv \
  | tee reports/CHECK_CLAUDE_20.txt
export AMTO_REVISION=20
"${AMTO_PYTHON:-python3}" run_revision20_build.py "$mode"
