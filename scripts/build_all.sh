#!/bin/bash
# Source rows -> items -> release -> baselines -> dataset card.
set -e
python -m instinctbench.fetch
python -m instinctbench.build
python -m instinctbench.finalize
python -m instinctbench.baselines
python -m instinctbench.datacard
