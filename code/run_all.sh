#!/usr/bin/env bash
# Rerun the whole check from the release root:  bash code/run_all.sh
# Needs Python 3 with numpy (tested with numpy 2.5.5, Python 3.14.9). Exits non-zero if the input check or a
# control fails.
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PYTHON:-python3}"
mkdir -p results
"$PY" -I code/check_inputs.py
"$PY" -I code/radar_check.py results
"$PY" -I code/extras.py results
