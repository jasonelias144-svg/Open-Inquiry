#!/usr/bin/env bash
# Recover Claude's exact Master 14 base from the uploaded Revision 15 diff,
# replay the patch from the source, and run Claude's original whole-book checks.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
cp source/A_Mathematical_Theory_of_Opposites_Master_15.txt "$tmp/base14.txt"
patch -s -R "$tmp/base14.txt" reports/PATCH_15.diff
printf '%s  %s\n' '5cf38a4a71fa6d3d296b7c08290f7b254a93d8f027e33c0aeb810e87acbf9a46' "$tmp/base14.txt" | sha256sum -c -
python3 -I claude_tools_15/fapply15.py "$tmp/base14.txt" "$tmp/regen15.txt" "$tmp/repair-report.json"
cmp source/A_Mathematical_Theory_of_Opposites_Master_15.txt "$tmp/regen15.txt"
python3 -I claude_tools_15/check15.py "$tmp/base14.txt" "$tmp/regen15.txt" "$tmp/repair-report.json"
