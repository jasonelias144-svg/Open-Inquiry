#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
./verify_formula_patch_15.sh
./verify_patch_16.sh
./build_from_source_15.sh prepare
python run_revision16_build.py
python qc_revision_15.py
