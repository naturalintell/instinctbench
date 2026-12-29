#!/bin/bash
# usage: paper/run.sh analysis/make_paper.py
cd "$(dirname "$0")" && mkdir -p tex/tables tex/figures && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=analysis exec "${PYTHON:-python}" "$@"
