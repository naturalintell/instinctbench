"""Other benchmarks of the same kind, and what our own count includes. Used by the dataset card, its method page and the site.
Counts were read from each paper or dataset page on 28 to 30 December 2026 (docs/research/decision-model-benchmarks.md). Check them again before each release."""
import json
CHECKED = "December 30, 2026"
ROWS = [  # name, link, released size, what it covers
    ("jev-decisions-v1", "https://huggingface.co/datasets/samatv256/jev-decisions-v1", "11,978,080 records", "Steps of AI agents, made for training; 354,635 are test records"),
    ("tasksource-jev-typed-decisions", "https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions", "6.31 million rows", "General: 754 text tasks from public research datasets, also images, made for training; 77,087 are test rows"),
    ("Typed Decisions for Cybersecurity", "https://huggingface.co/datasets/ericlewis/cybersec-typed-decisions", "6,259,789 decisions", "Security, 16 sets, 1,452,257 records; 72,711 are test records"),
    ("Muhakeme", "https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions", "1,126,177 questions", "Finance: Turkish banking, made for training; 3,642 are test questions"),
    ("Social Routing Bench", "https://huggingface.co/datasets/sonrayll/social-routing-bench", "949,206 evaluation instances", "General: which subreddit a post belongs to"),
    ("OmniDecisionBench", "https://arxiv.org/abs/2611.28924", "192,975 records", "General, with images"),
    ("EnvLoop Financial Decision Bench", "https://huggingface.co/datasets/EnvLoop/financial-decision-bench", "176,400 rows", "Finance: 58,800 cases, each in three languages"),
    ("XDecideBench", "https://arxiv.org/abs/2611.01370", "153,875 questions", "General, 122 languages"),
    ("LDM Decision Bench", "https://huggingface.co/datasets/esube-ai/LDM-Bench", "137,294 public rows", "34 job categories, 161 tasks, also images, audio and video; 40 models; 99,087 more rows are private"),
    ("System1-Arena", "https://arxiv.org/abs/2610.21244", "92,125 questions", "General, 105 tasks; also 138 interactive environments and 30 models"),
    ("JevFinBench", "https://arxiv.org/abs/2612.07148", "43,264 questions", "Financial risk, 30 tasks; also 4,000 cases unlike the training data"),
    ("MMDM", "https://arxiv.org/abs/2611.14309", "5,448 questions", "General, 16 categories"),
    ("FinDecisionMark", "https://h2o.ai/blog/2026/findecisionmark", "2,605 private questions", "Finance; scores 27 models"),
    ("TypedBench", "https://arxiv.org/abs/2610.11392", "seven generators", "General, templated tasks"),
]
n = lambda x: format(x, ",")
def ours(st, kinds): k = len(st.get("sectors", [])); return ("InstinctBench", "", "%s decisions" % n(st["items"] + st["real_errors"]), "%s, %d kinds" % ("%d sectors of professional work" % k if k > 1 else "Finance and regulated work", kinds))
def basis(st, kinds):
    """Say what the headline counts and where others are ahead, so nobody has to guess."""
    return ("These are the benchmarks and large collections for System One models that we could find on %s. Collections without a test split are left out. \"Broadest\" counts kinds of decision taken from professional work: %d here, and 161 tasks in the next, LDM Decision Bench, which covers more kinds of media and more models. InstinctBench is not the largest collection: jev-decisions-v1, tasksource-jev-typed-decisions and Typed Decisions for Cybersecurity have more rows, Social Routing Bench has more test instances, and tasksource-jev-typed-decisions has more tasks, taken from general research datasets. Of our %s decisions, %s are for training and %s are for testing."
            % (CHECKED, kinds, n(st["items"] + st["real_errors"]), n(st["splits"]["train"]), n(st["splits"]["test"] + st["real_errors"])))
ARENA = "System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench uses published records from professional work, and states the origin of every answer."
def markdown(st, kinds): return "| Benchmark | Released size | Covers |\n|---|---|---|\n" + "\n".join("| %s | %s | %s |" % ("[%s](%s)" % r[:2] if r[1] else "**%s**" % r[0], r[2], r[3]) for r in [ours(st, kinds)] + ROWS) + "\n\n" + basis(st, kinds) + "\n\n" + ARENA + "\n"
