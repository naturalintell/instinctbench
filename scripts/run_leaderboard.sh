#!/bin/bash
# Runs every leaderboard model on the evaluation set. Safe to stop and start again: answered items are skipped.
R(){ .venv/bin/python -m instinctbench.run "$@"; }
for m in jev-1.16.0 jev-1.14.0 jev-1.13.0 "gpt-6-luna (no reasoning)" "gpt-6-luna (reasoning)" "gpt-6-luna (one step)" "gpt-6.2-sol (reasoning, medium)" "gpt-6.2-sol (reasoning, high)" "gemini-3.5-flash-lite (minimal)" "grok-4.3 (no reasoning)"; do R "$m" --workers 8 --max-usd 12 & done
R jev-1.16.0 --wide --n 250 --workers 12 --max-usd 1.5 &
R "gpt-6-luna (one step)" --wide --n 150 --workers 12 --max-usd 2 &
wait
