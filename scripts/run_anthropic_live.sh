#!/bin/bash
# A live sample of the Anthropic models, for response times. The rest of their answers come from the batch API (instinctbench.batch).
for m in "claude-sonnet-5.6 (thinking)" "claude-haiku-5.5 (thinking)" "claude-haiku-5.5 (no thinking)"; do .venv/bin/python -m instinctbench.run "$m" --limit 100 --timed --workers 2 --max-usd 9; done
