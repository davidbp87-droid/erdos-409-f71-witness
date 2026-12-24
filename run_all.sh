#!/bin/sh
set -e
cd "$(dirname "$0")"
mkdir -p data logs
python3 src/inverse_bfs.py 6148888817 data/levels.json
python3 src/make_certificate.py
python3 src/verify.py
python3 src/negative_controls.py
python3 src/crosscheck.py
echo "RUN_ALL OK"
