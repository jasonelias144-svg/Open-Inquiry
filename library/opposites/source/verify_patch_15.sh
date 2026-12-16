#!/usr/bin/env bash
# Revision 18 entry point for the original Revision 15 formula verification.
# Earlier delivered helpers are retained unchanged; all patches live in patches/.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp source/A_Mathematical_Theory_of_Opposites_Master_15.txt "$tmp/base14.txt"
patch -s -R "$tmp/base14.txt" patches/PATCH_15.diff
printf '%s  %s\n' '5cf38a4a71fa6d3d296b7c08290f7b254a93d8f027e33c0aeb810e87acbf9a46' "$tmp/base14.txt" | sha256sum -c -
"${AMTO_PYTHON:-python3}" -I claude_tools_15/fapply15.py "$tmp/base14.txt" "$tmp/regen15.txt" "$tmp/repair-report.json"
cmp source/A_Mathematical_Theory_of_Opposites_Master_15.txt "$tmp/regen15.txt"
"${AMTO_PYTHON:-python3}" -I claude_tools_15/check15.py "$tmp/base14.txt" "$tmp/regen15.txt" "$tmp/repair-report.json"
printf 'PATCH_15.diff and the original formula tools reproduce Master 15 byte for byte\n'
