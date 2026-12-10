#!/bin/bash
# pieces → caps → final buat semua klip (atau yang disebut). Log ke work/run.log
cd "$(dirname "$0")/.."
set -e
.venv/bin/python tools/pieces.py "$@"
.venv/bin/python tools/caps.py "$@" > work/caps.log
.venv/bin/python tools/final.py "$@"
echo SELESAI
