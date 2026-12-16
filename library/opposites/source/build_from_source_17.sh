#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash verify_formula_patch_15.sh
bash verify_patch_16.sh
bash verify_patch_17.sh
bash build_from_source_15.sh prepare
python run_revision17_build.py
python qc_revision_15.py
