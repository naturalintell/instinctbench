"""The names people read: models, areas, kinds of work and kinds of decision. The site, the figures, the dataset card and the README all use these."""
import re
CLAIM = "The broadest open benchmark of System One models for professional work"      # by kinds of decision; compare.basis() gives the counts
SITE = "https://natural.inc/instinctbench/"; GIT = "https://github.com/naturalintell/instinctbench"; HUB = "https://huggingface.co/datasets/naturalinc/instinctbench"
MODELS = {   # id: (name, how it answers)
    "claude-sonnet-5.6 (thinking)": ("Claude Sonnet 5.6", "thinking"), "claude-haiku-5.5 (thinking)": ("Claude Haiku 5.5", "thinking"), "claude-haiku-5.5 (no thinking)": ("Claude Haiku 5.5", "no thinking"),
    "gpt-6.2-sol (reasoning, high)": ("GPT-6.2 Sol", "high reasoning"), "gpt-6.2-sol (reasoning, medium)": ("GPT-6.2 Sol", "medium reasoning"), "gpt-6-luna (reasoning)": ("GPT-6 Luna", "reasoning"), "gpt-6-luna (no reasoning)": ("GPT-6 Luna", "no reasoning"), "gpt-6-luna (one step)": ("GPT-6 Luna", "one step"),
    "jev-1.16.0": ("Jev 1.16", "one step"), "jev-1.14.0": ("Jev 1.14", "one step"), "jev-1.13.0": ("Jev 1.13", "one step"), "gemini-3.5-flash-lite (minimal)": ("Gemini 3.5 Flash-Lite", "minimal thinking"), "grok-4.3 (no reasoning)": ("Grok 4.3", "no reasoning"),
    "nemotron-3.5-decision-8b": ("Nemotron 3.5 Decision 8B", "open weights"), "d3-flash": ("d3-flash", "open weights"), "kev-4b": ("Kev 4B", "open weights"), "laya": ("Laya", "open weights"),
}
AREAS = {"company-filings": "Company filings & registries", "entities-ownership": "Entities, ownership & governance", "private-markets": "Private markets", "venture-innovation": "Venture, startups & innovation", "public-markets": "Public markets & trading", "funds": "Funds & asset management", "fixed-income": "Fixed income & securitization", "derivatives-commodities": "Derivatives, commodities & energy", "crypto": "Crypto & digital assets", "banking": "Banking", "credit": "Credit & lending", "insurance": "Insurance", "pensions": "Pensions & retirement", "real-estate": "Real estate & housing", "macro": "Macro & national statistics", "central-banks": "Central banks & monetary policy", "public-finance": "Public finance, tax & spending", "trade-supply-chain": "Trade & supply chains", "households-labor": "Households, labor & consumers", "regulation": "Laws, rules & rulemaking", "enforcement-legal": "Enforcement, sanctions & courts", "politics-influence": "Politics, lobbying & public opinion", "esg-climate": "ESG, climate & environment", "research-text": "Research, news & financial text"}
WORK = {   # what a decision takes: (name, one real question of that kind)
    "compute": ("Arithmetic", "Do total assets equal liabilities plus equity?"), "verify": ("Checking a source", "Does the statement agree with the passage?"), "forecast": ("Predicting", "Did this bank fail within two years?"),
    "classify": ("Sorting", "Which product is this consumer complaint about?"), "match": ("Matching names", "Under which tariff heading does this product fall?"), "read": ("Reading a text", "Were any people killed or injured in this event?"),
}
VERDICTS = ("reasoning pays", "fast is enough", "hard for both", "no clear gap", "reasoning hurts")
ORIGINS = {"publisher_field": ("A field the publisher filled in", "A tag on a figure in a filing, a statutory code, a form field."), "injected_error": ("An error put in by code", "Code changed one recorded value in a published text, or left it as it was."), "arithmetic": ("Arithmetic", "Code worked it out from the content shown, under the rule in the question."), "later_record": ("A later record", "A bank closed, a loan was written off, a later filing changed a figure.")}
def model(m, sep=", "): n, how = MODELS[m]; return n + sep + how
CLEARER = {"filing_which_figure_is_wrong": "Which figure in a filing is wrong", "real_nonprofit_return_error": "Real nonprofit return errors", "real_balance_sheet_mismatch": "Real balance sheet mismatches", "real_filing_error_term": "Real filing errors", "real_cfr_amendment_error": "Real rule amendment errors"}
def nice(s):
    """bank_balance_sheet_check -> Bank balance sheet check"""
    if s in CLEARER: return CLEARER[s]
    s = s.replace("_", " "); s = s[0].upper() + s[1:]
    s = re.sub(r"\b(cot|lei|sec|cfr|xbrl|doj|fcm|bdc|sba|mp|api|cvss|cve|cwe|eu|ipc|nih|nserc|nyc|sql|uk|us|fda|fcc|epa|osha|hs|id)\b", lambda m: m.group().upper(), s, flags=re.I); return re.sub(r"\bfed\b", "Fed", s)
