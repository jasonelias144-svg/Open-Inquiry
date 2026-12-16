#!/usr/bin/env bash
# Replays patches/PATCH_17.diff on Master 16 and checks the result byte for byte against Master 17.
# Run from the source package root, with Master 16 in source/ and this file's
# A_Mathematical_Theory_of_Opposites_Master_17.txt placed in source/.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/source"
cp source/A_Mathematical_Theory_of_Opposites_Master_16.txt "$tmp/source/"
( cd "$tmp" && patch -s -p0 < "$OLDPWD/patches/PATCH_17.diff" )
cmp "$tmp/source/A_Mathematical_Theory_of_Opposites_Master_16.txt" source/A_Mathematical_Theory_of_Opposites_Master_17.txt  # patch rewrites the --- file in place
printf '%s  %s\n' 'be929bd50e9d857b28a192388916007fcf8e748eed73c1b33555ba4abe165df3' 'source/A_Mathematical_Theory_of_Opposites_Master_17.txt' | sha256sum -c --quiet
echo "PATCH_17.diff replays Master 16 to Master 17 byte for byte"
