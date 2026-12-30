"""Earlier benchmarks of the same kind, and the basis for "largest". Used by the dataset card, its method page and the site.
Counts were read from each paper or dataset page on 28 and 29 December 2026. Check them again before changing the headline."""
import json
CHECKED = "December 29, 2026"
ROWS = [  # name, link, released size, what it covers
    ("Muhakeme", "https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions", "1,126,177 questions", "Finance: Turkish banking, made for training; 3,642 are test questions"),
    ("Social Routing Bench", "https://huggingface.co/datasets/sonrayll/social-routing-bench", "949,206 evaluation instances", "General: which subreddit a post belongs to"),
    ("OmniDecisionBench", "https://arxiv.org/abs/2611.28924", "192,975 records", "General, with images"),
    ("EnvLoop Financial Decision Bench", "https://huggingface.co/datasets/EnvLoop/financial-decision-bench", "176,400 rows", "Finance: 58,800 cases, each in three languages"),
    ("XDecideBench", "https://arxiv.org/abs/2611.01370", "153,875 questions", "General, 122 languages"),
    ("System1-Arena", "https://arxiv.org/abs/2610.21244", "92,125 questions", "General, 105 tasks; also 138 interactive environments and 30 models"),
    ("JevFinBench", "https://arxiv.org/abs/2612.07148", "47,264 test questions", "Financial risk, 31 tasks"),
    ("MMDM", "https://arxiv.org/abs/2611.14309", "5,448 questions", "General, 16 categories"),
    ("FinDecisionMark", "https://h2o.ai/blog/2026/findecisionmark", "2,605 private questions", "Finance; scores 27 models"),
    ("TypedBench", "https://arxiv.org/abs/2610.11392", "seven generators", "General, templated tasks"),
]
n = lambda x: format(x, ",")
def ours(st, kinds): return ("InstinctBench", "", "%s decisions" % n(st["items"] + st["real_errors"]), "Finance and regulated work, %d kinds" % kinds)
def basis(st):
    """Say what the count includes, so nobody has to guess."""
    return ("This counts released decisions, among the benchmarks for System One models that we could find on %s. InstinctBench has %s, of which %s are for training. The next largest, Muhakeme, has 1,126,177, of which 1,100,127 are for training. Counting test items alone, Social Routing Bench and OmniDecisionBench are larger than our %s. Bigger collections made only for training are left out."
            % (CHECKED, n(st["items"] + st["real_errors"]), n(st["splits"]["train"]), n(st["splits"]["test"] + st["real_errors"])))
ARENA = "System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench goes deep on one field at a time, starting with finance, and states the origin of every answer."
def markdown(st, kinds): return "| Benchmark | Released size | Covers |\n|---|---|---|\n" + "\n".join("| %s | %s | %s |" % ("[%s](%s)" % r[:2] if r[1] else "**%s**" % r[0], r[2], r[3]) for r in [ours(st, kinds)] + ROWS) + "\n\n" + basis(st) + "\n\n" + ARENA + "\n"
