#!/usr/bin/env bash
# Claude, Revision 19. Replays patches/PATCH_19.diff on Master 18 and checks the result byte for byte
# against Master 19. Run with bash from the source package root, with Masters 18 and 19 in source/.
set -euo pipefail
cd "$(dirname "$0")"
root=$(pwd)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/source"
cp source/A_Mathematical_Theory_of_Opposites_Master_18.txt "$tmp/source/"
(cd "$tmp" && patch -s -p1 < "$root/patches/PATCH_19.diff")
cmp "$tmp/source/A_Mathematical_Theory_of_Opposites_Master_18.txt" source/A_Mathematical_Theory_of_Opposites_Master_19.txt  # patch rewrites the old file in place
printf '%s  %s\n' '0c539eae3052ee44ea653a42a5fee99e454c2c96c8cfcf0b15af96123da8b53c' 'source/A_Mathematical_Theory_of_Opposites_Master_19.txt' | sha256sum -c --quiet
echo "PATCH_19.diff replays Master 18 to Master 19 byte for byte"
