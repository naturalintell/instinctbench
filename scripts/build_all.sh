#!/bin/bash
# Source rows -> items -> release -> baselines -> dataset card.
set -e
python -m firstpass.fetch
python -m firstpass.build
python -m firstpass.finalize
python -m firstpass.baselines
python -m firstpass.datacard
