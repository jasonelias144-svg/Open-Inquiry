#!/usr/bin/env bash
# Full build with companion: pass 1 builds the book, companion files are generated from it, pass 2 rebuilds
# so build.py picks up companion/index.json, companion.md and index-vol-N.typ. Usage (from repo root):
#   bash companion/make.sh source/the-living-codex.txt [--out DIR] [other build.py args]
set -euo pipefail
cd "$(dirname "$0")/.."
SRC="$1"; shift
OUT=out; ARGS=("$@")
HAS_BASE=; for ((i=0;i<${#ARGS[@]};i++)); do [[ "${ARGS[$i]}" == --out ]] && OUT="${ARGS[$((i+1))]}"; [[ "${ARGS[$i]}" == --base-url* ]] && HAS_BASE=1; done
# R2a: an exported BASE_URL becomes --base-url, so build.py writes it into book.json (the one source of truth).
if [[ -n "${BASE_URL:-}" && -z "$HAS_BASE" ]]; then set -- "$@" --base-url "$BASE_URL"; fi
rm -f companion/index-vol-*.typ   # avoid stale volume indexes in pass 1
python3 pipeline/build.py "$SRC" "$@"
BOOK=$(ls -td "$OUT"/*/ | head -1)
python3 companion/build_index.py "$BOOK"
python3 companion/build_companion.py "$BOOK" "$SRC"
python3 pipeline/build.py "$SRC" "$@"
python3 companion/build_companion.py "$BOOK" "$SRC"   # volumes are deterministic; regenerate to be safe
# R2/R2a: guard the SHIPPED companion: every absolute link must use book.json base_url.
python3 - "$BOOK" <<'PY'
import json, re, sys, pathlib, os
b = pathlib.Path(sys.argv[1]); base = (json.loads((b / "book.json").read_text()).get("base_url") or "").rstrip("/")
md = (b / "companion.md").read_text(encoding="utf-8"); links = re.findall(r"\]\((https?://[^)]+)\)", md)
bad = [l for l in links if not base or not l.startswith(base + "/")]
if bad: sys.exit(f"[guard] {len(bad)} of {len(links)} shipped companion links do not use book.json base_url {base!r}, e.g. {bad[0]}")
if ("example.invalid" in base or "reader.invalid" in base) and not os.environ.get("ALLOW_PLACEHOLDER_URL"):
    print(f"[guard] WARNING: base_url is a placeholder ({base}); set BASE_URL or --base-url before deploy", file=sys.stderr)
print(f"[guard] {len(links)} shipped companion links all use {base}")
PY
cp companion/index.html "$BOOK/html/book-index.html"  # build.py does not ship this yet (see README)
cp companion/index-vol-*.typ "$BOOK/"  # N4-2: ship per-volume index files to out/
python3 companion/check_links.py "$BOOK"
