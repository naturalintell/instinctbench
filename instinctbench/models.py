"""One call = one item -> a probability for every option. Plain HTTPS, no provider SDKs, so latency is measured the same way everywhere."""
import json, os, time
import httpx
PRICES_READ = "2026-12-20"
# id on the leaderboard: provider, model name, mode, settings, USD per million tokens in / out
M = {
    "jev-1.16.0": ("typesafe", "jev-1.16.0", "fast", {}, .021, 0), "jev-1.14.0": ("typesafe", "jev-1.14.0", "fast", {}, .042, 0), "jev-1.13.0": ("typesafe", "jev-1.13.0", "fast", {}, .042, 0),
    "claude-haiku-5.5 (no thinking)": ("anthropic", "claude-haiku-5-5", "fast", {"think": False}, .1, .5), "claude-haiku-5.5 (thinking)": ("anthropic", "claude-haiku-5-5", "slow", {"think": True, "effort": "high"}, .1, .5),
    "gpt-6-luna (no reasoning)": ("openai", "gpt-6-luna", "fast", {"effort": "none"}, .1, .5), "gpt-6-luna (reasoning)": ("openai", "gpt-6-luna", "slow", {"effort": "high"}, .1, .5),
    "gpt-6-luna (one step)": ("openai-decisions", "gpt-6-luna", "fast", {}, .1, 0),   # the Decisions API: no text is written, output is not charged
    "gemini-3.5-flash-lite (minimal)": ("google", "gemini-3.5-flash-lite", "fast", {"level": "minimal"}, .3, 2.5), "grok-4.3 (no reasoning)": ("xai", "grok-4.3", "fast", {"effort": "none"}, 1.25, 2.5),
    "gpt-6.2-sol (reasoning, medium)": ("openai", "gpt-6.2-sol", "slow", {"effort": "medium"}, 2, 10), "gpt-6.2-sol (reasoning, high)": ("openai", "gpt-6.2-sol", "slow", {"effort": "high"}, 2, 10), "claude-sonnet-5.6 (thinking)": ("anthropic", "claude-sonnet-5-6", "slow", {"think": True, "effort": "medium"}, 2, 10),
}
# Open weights, run on our own machine with llama.cpp, which serves the same /v1/systemone interface as TypeSafe. No price, and response times are not comparable, so score.summary() gives neither.
# id: (provider, file, mode, settings, price in, price out). "repo" is the model as its authors publish it; "gguf" is the conversion that was run.
OPEN = {n: ("local", g, "fast", {"repo": r, "gguf": g}, 0, 0) for n, r, g in (
    ("laya", "convaiinnovations/laya", "ggml-org/Laya-GGUF:BF16"), ("kev-4b", "jaredpalmer/kev-4b", "ggml-org/Kev-4B-GGUF:BF16"),
    ("d3-flash", "vllm-sr/d3-flash", "ggml-org/vllm-d3-flash-GGUF:BF16"), ("nemotron-3.5-decision-8b", "nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16", "ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF:BF16"))}
ALL = {**M, **OPEN}
KEYS = {"typesafe": ("TYPESAFE_AI_KEY", "TYPESAFE_API_KEY"), "anthropic": ("ANTHROPIC_API_KEY",), "openai": ("OPENAI_API_KEY",), "openai-decisions": ("OPENAI_API_KEY",), "google": ("GEMINI_API_KEY",), "xai": ("XAI_API_KEY",)}

def key(provider):
    if provider == "local": return ""
    env = {}
    p = os.path.expanduser("~/.env")
    if os.path.exists(p):
        for l in open(p):
            if "=" in l and not l.lstrip().startswith("#"): a, b = l.strip().removeprefix("export ").split("=", 1); env[a.strip()] = b.strip().strip("'\"")
    for k in KEYS[provider]:
        if os.environ.get(k) or env.get(k): return os.environ.get(k) or env[k]
    raise SystemExit("no key for %s: set %s" % (provider, KEYS[provider][0]))

class Fail(Exception):
    def __init__(s, msg, retry=False, wait=None): super().__init__(msg); s.retry, s.wait = retry, wait

def prompt(it):
    o = json.loads(it["options"])
    return ("Answer one question about the content.\n\nCONTENT\n%s\n\nQUESTION\n%s\n\nANSWERS\n%s\n\nReturn the answer id and the probability, between 0 and 1, that this answer is right. Be honest about doubt: over many answers given with probability 0.7, seven in ten should be right."
            % (it["state"], it["question"], "\n".join("%s: %s" % (k, v) for k, v in o.items())))
def schema(o): return {"type": "object", "properties": {"answer": {"type": "string", "enum": list(o)}, "probability": {"type": "number"}}, "required": ["answer", "probability"], "additionalProperties": False}

def spread(o, a, p):
    if a not in o: raise Fail("answer not among the options")
    p = min(max(float(p), 0.0), 1.0); n = len(o)
    return {k: p if k == a else (1 - p) / (n - 1) for k in o}

def levels(pr, o):
    """Probabilities for the steps of a scale, given as a list or by position ("0", "1", ...), under the names of the options."""
    if isinstance(pr, dict): pr = [pr[str(i)] for i in range(len(pr))]
    if len(pr) != len(o): raise Fail("%d answers for %d options" % (len(pr), len(o)))
    return dict(zip(o, pr))

def decision(it, o):
    """One item as a question for OpenAI's Decisions API."""
    q = {"name": "q", "instructions": it["question"]}
    if it["type"] == "noul": return {**q, "type": "predicate", "instructions": "%s\nTrue: %s\nFalse: %s" % (it["question"], o["yes"], o["no"])}
    if it["type"] == "score": return {**q, "type": "score", "levels": [{"label": x, "description": o[x]} for x in o]}
    return {**q, "type": "choice", "choices": [{"value": x, "description": v} for x, v in o.items()]}

def call(cl, name, it, k):
    """-> dict(probs, answer, tin, tout, ms, served). Raises Fail."""
    prov, model, _, cfg, _, _ = ALL[name]; o = json.loads(it["options"]); t = time.perf_counter()
    if prov in ("typesafe", "local"):
        q = {"type": it["type"], "instructions": it["question"], "criteria": o}
        if it["type"] == "noul": q["criteria"] = {"true": o["yes"], "false": o["no"]}
        if it["type"] == "score": q["criteria"] = list(o.values())      # the options of a scale are written from one end to the other; their names need not sort that way
        r = cl.post((os.environ.get("INSTINCTBENCH_URL", "http://127.0.0.1:8091") if prov == "local" else "https://api.typesafe.ai") + "/v1/systemone", headers={"Authorization": "Bearer " + k} if k else {}, json={"model": model, "state": it["state"], "questions": {"q": q}})
    elif prov == "anthropic":
        b = {"model": model, "max_tokens": 8000 if cfg["think"] else 200, "messages": [{"role": "user", "content": prompt(it)}], "output_config": {"format": {"type": "json_schema", "schema": schema(o)}}}
        if cfg["think"]: b["thinking"] = {"type": "adaptive"}; b["output_config"]["effort"] = cfg["effort"]
        else: b["thinking"] = {"type": "disabled"}
        r = cl.post("https://api.anthropic.com/v1/messages", headers={"x-api-key": k, "anthropic-version": "2026-10-21"}, json=b)
    elif prov == "openai":
        r = cl.post("https://api.openai.com/v1/responses", headers={"Authorization": "Bearer " + k}, json={"model": model, "input": prompt(it), "store": False, "max_output_tokens": 8000, "reasoning": {"effort": cfg["effort"]}, "text": {"format": {"type": "json_schema", "name": "answer", "strict": True, "schema": schema(o)}}})
    elif prov == "openai-decisions":
        r = cl.post("https://api.openai.com/v1/decisions", headers={"Authorization": "Bearer " + k}, json={"model": model, "input": it["state"], "questions": [decision(it, o)]})
    elif prov == "google":
        r = cl.post("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % model, headers={"x-goog-api-key": k}, json={"contents": [{"role": "user", "parts": [{"text": prompt(it)}]}], "generationConfig": {"maxOutputTokens": 1024, "thinkingConfig": {"thinkingLevel": cfg["level"]}, "responseMimeType": "application/json", "responseJsonSchema": schema(o)}})
    else:
        r = cl.post("https://api.x.ai/v1/chat/completions", headers={"Authorization": "Bearer " + k}, json={"model": model, "reasoning_effort": cfg["effort"], "messages": [{"role": "user", "content": prompt(it)}], "response_format": {"type": "json_schema", "json_schema": {"name": "answer", "strict": True, "schema": schema(o)}}})
    ms = (time.perf_counter() - t) * 1000
    if r.status_code != 200:
        w = r.headers.get("retry-after"); raise Fail("HTTP %d %s" % (r.status_code, r.text[:300]), r.status_code in (408, 409, 429, 500, 502, 503, 504, 529), float(w) if w and w.replace(".", "").isdigit() else None)
    d = r.json()
    if prov in ("typesafe", "local"):
        a = d["answers"]["q"]; pr = {"yes": a["noul"], "no": 1 - a["noul"]} if it["type"] == "noul" else a["probabilities"]
        if it["type"] == "score": pr = levels(pr, o)
        if set(pr) != set(o): raise Fail("unexpected answer keys %s" % list(pr)[:6])
        tin, tout, served = d["usage"]["input_tokens"], 0, d.get("model", model)
    elif prov == "openai-decisions":
        a = d["answers"][0]; ks = list(o)
        if a["type"] == "refusal": raise Fail("refused")
        pr = {"yes": a["probability"], "no": 1 - a["probability"]} if a["type"] == "predicate" else {ks[z["value"]] if a["type"] == "score" else z["value"]: z["probability"] for z in a["probabilities"]}
        if set(pr) != set(o): raise Fail("unexpected answer keys %s" % list(pr)[:6])
        tin, tout, served = d["usage"]["input_tokens"], 0, d.get("model", model)
    else:
        if prov == "anthropic":
            if d["stop_reason"] != "end_turn": raise Fail("stopped: " + d["stop_reason"])
            x = next(b["text"] for b in d["content"] if b["type"] == "text"); tin, tout, served = d["usage"]["input_tokens"], d["usage"]["output_tokens"], d["model"]
        elif prov == "openai":
            if d.get("status") != "completed": raise Fail("stopped: %s" % (d.get("incomplete_details") or d.get("status")))
            x = next((c["text"] for b in d["output"] if b["type"] == "message" for c in b["content"] if c["type"] == "output_text"), None); tin, tout, served = d["usage"]["input_tokens"], d["usage"]["output_tokens"], d["model"]
            if x is None: raise Fail("refused")
        elif prov == "google":
            c = (d.get("candidates") or [{}])[0]; x = "".join(p.get("text", "") for p in c.get("content", {}).get("parts", []) if not p.get("thought")); u = d["usageMetadata"]; tin, tout, served = u["promptTokenCount"], u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0), d.get("modelVersion", model)
            if c.get("finishReason") != "STOP": raise Fail("stopped: %s" % c.get("finishReason"))
        else:
            x = d["choices"][0]["message"]["content"]; u = d["usage"]; tin, tout, served = u["prompt_tokens"], u["completion_tokens"] + (u.get("completion_tokens_details") or {}).get("reasoning_tokens", 0), d["model"]
        try: j = json.loads(x); pr = spread(o, j["answer"], j["probability"])
        except (ValueError, KeyError, TypeError): raise Fail("unreadable answer")
        return dict(probs=pr, answer=j["answer"], tin=tin, tout=tout, ms=ms, served=served)
    return dict(probs=pr, answer=max(pr, key=pr.get), tin=tin, tout=tout, ms=ms, served=served)
