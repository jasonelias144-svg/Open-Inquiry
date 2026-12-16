#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root=$(pwd)
tmp=$(mktemp -d);trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/source"
cp source/A_Mathematical_Theory_of_Opposites_Master_15.txt "$tmp/source/"
(cd "$tmp" && patch -s -p1 < "$root/patches/PATCH_16.diff")
cmp "$tmp/source/A_Mathematical_Theory_of_Opposites_Master_15.txt" source/A_Mathematical_Theory_of_Opposites_Master_16.txt
printf '%s  %s\n' '7ec9d6229daeac364e58dbd8f785496a57f060064b259cede76337e037c29ec7' 'source/A_Mathematical_Theory_of_Opposites_Master_16.txt' | sha256sum -c -
