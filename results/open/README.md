# Open models

Open-weight decision models on the same 19,783 test items as every other model. They are part of [the ranking](https://natural.inc/instinctbench/leaderboard/). We ran each one ourselves with llama.cpp 1.2.0 at full BF16 precision, in one pass without reasoning. An item a model could not answer counts as wrong.

| Model | Right | 95% interval | Calibration error | Failed items | Every answer |
|---|---|---|---|---|---|
| [Nemotron 3.5 Decision 8B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16) | 75.1% | 74.5% to 75.7% | 0.121 | 0 | [nemotron-3.5-decision-8b.jsonl](nemotron-3.5-decision-8b.jsonl) |
| [d3-flash](https://huggingface.co/vllm-sr/d3-flash) | 72.0% | 71.4% to 72.6% | 0.059 | 0 | [d3-flash.jsonl](d3-flash.jsonl) |
| [Kev 4B](https://huggingface.co/jaredpalmer/kev-4b) | 63.7% | 63.0% to 64.4% | 0.021 | 0 | [kev-4b.jsonl](kev-4b.jsonl) |
| [Laya](https://huggingface.co/convaiinnovations/laya) | 43.4% | 42.7% to 44.1% | 0.201 | 1 | [laya.jsonl](laya.jsonl) |

The files run are the conversions llama.cpp's maintainers publish: `ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF:BF16`, `ggml-org/vllm-d3-flash-GGUF:BF16`, `ggml-org/Kev-4B-GGUF:BF16`, `ggml-org/Laya-GGUF:BF16`. Response times are left out: these ran on a laptop.

Most finance answers come from a first run on December 27, 2026. The other sectors, and the finance items whose text changed since, were answered on December 30 and 31. Before that second run, each model was asked at least 100 finance items again, to check that it still gave the same answers.

No expert in any of these fields has read the items.

## Run it yourself

```bash
llama-server -hf ggml-org/Kev-4B-GGUF:BF16 --port 8091 -np 2 -c 32768 -b 16384 -ub 16384 --no-mmproj
python -m instinctbench.run kev-4b --workers 2
PYTHONPATH=. python scripts/open_results.py
```

The batch size matters. With llama.cpp's default, every item over 512 tokens fails. The longest item has about 11,700 tokens. If these settings need more memory than you have, `-np 1 -c 3072 -b 3072 -ub 3072` is enough for all but 6 items, and the command can be run again with a larger size for those.
