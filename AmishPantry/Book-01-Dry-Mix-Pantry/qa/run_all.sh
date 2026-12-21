#!/usr/bin/env bash
# Pre-upload gate: tool tests + QA tests + the full book checks. Non-zero exit on any failure.
set -u
cd "$(dirname "$0")/.."
status=0
python3 -m pytest -q tests qa/tests > output/qa-pytest.log 2>&1 || { echo "PYTEST FAILED (see output/qa-pytest.log)"; status=1; }
tail -1 output/qa-pytest.log
python3 qa/run_all.py || status=1
exit $status
