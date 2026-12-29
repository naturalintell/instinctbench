"""Earlier benchmarks of the same kind, and the basis for "largest". Used by the dataset card, its method page and the site.
Counts were read from each paper or dataset page on 28 December 2026. Check them again before changing the headline."""
import json
CHECKED = "28 December 2026"
ROWS = [  # name, link, released size, what it covers
    ("Muhakeme", "https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions", "1,126,177 questions", "finance: Turkish banking, made for training; 3,642 are test questions"),
    ("EnvLoop Financial Decision Bench", "https://huggingface.co/datasets/EnvLoop/financial-decision-bench", "176,400 rows", "finance: 58,800 cases, each in three languages"),
    ("JevFinBench", "https://arxiv.org/abs/2612.07148", "47,264 test questions", "financial risk, 31 tasks"),
    ("FinDecisionMark", "https://h2o.ai/blog/2026/findecisionmark", "2,605 private questions", "finance; scores 27 models"),
    ("OmniDecisionBench", "https://arxiv.org/abs/2611.28924", "192,975 records", "general, with images"),
    ("XDecideBench", "https://arxiv.org/abs/2611.01370", "153,875 questions", "general, 122 languages"),
    ("System1-Arena", "https://arxiv.org/abs/2610.21244", "92,125 questions", "general, 105 tasks; also 138 interactive environments and 30 models"),
    ("MMDM", "https://arxiv.org/abs/2611.14309", "5,448 questions", "general, 16 categories"),
    ("TypedBench", "https://arxiv.org/abs/2610.11392", "seven generators", "general, templated tasks"),
]
n = lambda x: format(x, ",")
def ours(st, kinds): return ("InstinctBench", "", "%s decisions" % n(st["items"] + st["real_errors"]), "finance and regulated work, %d kinds" % kinds)
def basis(st):
    """Say what the count includes, so nobody has to guess."""
    test = st["splits"]["test"] + st["real_errors"]
    return ("“Largest” counts released decisions, among the benchmarks for System One models in finance that we could find on %s. Ours has %s, of which %s are for training. The next largest, Muhakeme, has 1,126,177, of which 1,100,127 are for training. Counting test items alone it is still the largest: %s, against 47,264 in JevFinBench. JevFinBench also describes a training pool of 4.4 million cases, which is not part of its release."
            % (CHECKED, n(st["items"] + st["real_errors"]), n(st["splits"]["train"]), n(test)))
ARENA = "System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench goes deep on one field: public financial and regulatory records, with the origin of every answer stated."
def markdown(st, kinds): return "| Benchmark | Released size | Covers |\n|---|---|---|\n" + "\n".join("| %s | %s | %s |" % ("[%s](%s)" % r[:2] if r[1] else "**%s**" % r[0], r[2], r[3]) for r in [ours(st, kinds)] + ROWS) + "\n\n" + basis(st) + "\n\n" + ARENA + "\n"
