# Open models

Open-weight decision models on the 3,663 finance items of version 0.2.0. The items of the other sectors have not been run on them, and names in 107 of these items were replaced by letters since. We ran each one ourselves with llama.cpp 1.2.0 at full BF16 precision, in one pass without reasoning. An item a model could not answer counts as wrong.

| Model | Accuracy | 95% interval | Calibration error | Failed items | Every answer |
|---|---|---|---|---|---|
| [nemotron-3.5-decision-8b](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16) | 84.3% | 83.1% to 85.5% | 0.073 | 0 | [nemotron-3.5-decision-8b.jsonl](nemotron-3.5-decision-8b.jsonl) |
| [d3-flash](https://huggingface.co/vllm-sr/d3-flash) | 80.6% | 79.3% to 81.9% | 0.031 | 0 | [d3-flash.jsonl](d3-flash.jsonl) |
| [kev-4b](https://huggingface.co/jaredpalmer/kev-4b) | 71.4% | 69.9% to 72.8% | 0.028 | 0 | [kev-4b.jsonl](kev-4b.jsonl) |
| [laya](https://huggingface.co/convaiinnovations/laya) | 49.5% | 47.8% to 51.1% | 0.182 | 1 | [laya.jsonl](laya.jsonl) |

The files run are the conversions llama.cpp's maintainers publish: `ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF:BF16`, `ggml-org/vllm-d3-flash-GGUF:BF16`, `ggml-org/Kev-4B-GGUF:BF16`, `ggml-org/Laya-GGUF:BF16`. Response times are left out: these ran on a laptop.

No finance or legal expert has read the items built from real errors.

## Run it yourself

```bash
llama-server -hf ggml-org/Kev-4B-GGUF:BF16 --port 8091 -np 2 -c 32768 -b 16384 -ub 16384 --no-mmproj
python -m instinctbench.run kev-4b --workers 2
python scripts/open_results.py
```

The batch size matters. With llama.cpp's default, every item over 512 tokens fails.
