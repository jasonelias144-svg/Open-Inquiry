#!/usr/bin/env bash
# Claude, Revision 18. Replays patches/PATCH_18.diff on Master 17 and checks the result byte for byte
# against Master 18. Run with bash from the source package root, with Masters 17 and 18 in source/.
set -euo pipefail
cd "$(dirname "$0")"
root=$(pwd)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/source"
cp source/A_Mathematical_Theory_of_Opposites_Master_17.txt "$tmp/source/"
(cd "$tmp" && patch -s -p1 < "$root/patches/PATCH_18.diff")
cmp "$tmp/source/A_Mathematical_Theory_of_Opposites_Master_17.txt" source/A_Mathematical_Theory_of_Opposites_Master_18.txt  # patch rewrites the old file in place
printf '%s  %s\n' '5b98112deb48458d89375e034e98ee1caedf0e0d674cad7666e34bb592123c43' 'source/A_Mathematical_Theory_of_Opposites_Master_18.txt' | sha256sum -c --quiet
echo "PATCH_18.diff replays Master 17 to Master 18 byte for byte"
