#!/usr/bin/env bash
# Integrity check adapted from the book's original source-package verifier.
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum -c --strict --quiet RECORD.sha256
echo "Checked the release hashes."
python3 -B - <<'PY'
from pathlib import Path
import csv
root = Path(".")
with Path("MANIFEST.tsv").open(encoding="utf-8", newline="") as f:
    files = list(csv.DictReader(f, delimiter="\t"))
inventory = {row["path"]: row for row in files}
sums = {}
for line in Path("RECORD.sha256").read_text().splitlines():
    digest, name = line.split("  ", 1)
    if name in sums:
        raise SystemExit("Duplicate checksum entry " + name)
    sums[name] = digest
if len(files) != len(inventory) or set(inventory) | {"MANIFEST.tsv"} != set(sums):
    raise SystemExit("Checksum list and inventory disagree")
for name, row in inventory.items():
    path = root / name
    if path.is_symlink() or path.stat().st_size != int(row["bytes"]) or sums[name] != row["sha256"]:
        raise SystemExit("Inventory mismatch for " + name)
found = {p.as_posix() for p in root.rglob("*") if p.is_file()
         and not {".git", ".lake", "__pycache__"}.intersection(p.parts)}
extra = found - set(sums) - {"RECORD.sha256"}
if extra:
    raise SystemExit("Unlisted files, check a fresh copy\n" + "\n".join(sorted(extra)))
print(f"Checked {len(files)} public inventory entries.")
PY
(
  cd masters
  sha256sum -c --strict --quiet SHA256SUMS
)
(
  cd source
  sha256sum -c --strict --quiet SHA256SUMS_REVISION_20.txt
)
for list in reviews/claude/*/SHA256SUMS_CLAUDE_*.txt
do
  (cd "$(dirname "$list")" && sha256sum -c --strict --quiet "$(basename "$list")")
done
echo "Checked the source, master and review checksum lists."
