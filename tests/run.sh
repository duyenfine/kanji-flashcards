#!/bin/sh
# Runs the question checks on the built app.
cd "$(dirname "$0")/.." || exit 1
python3 tests/extract.py && node --check build/app.js || exit 1
for n in 2 4 5 9 10 11; do echo "== harness$n"; node tests/harness$n.js 2>&1 | tail -c 500; echo; done
