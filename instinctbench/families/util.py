import duckdb, os
RAW = os.path.join(os.path.dirname(__file__), "..", "..", "data", "raw")
def rows(q, **tables):
    """Run SQL over the raw samples; {name} in the query becomes the path of data/raw/name.parquet."""
    import re
    q = re.sub(r"\{([\w-]+)\}", lambda m: "read_parquet('%s/%s.parquet')" % (RAW, m.group(1)), q)
    c = duckdb.connect().execute(q); n = [d[0] for d in c.description]
    while True:
        b = c.fetchmany(20000)
        if not b: return
        for r in b: yield dict(zip(n, r))
YN = {"yes": "Yes", "no": "No"}
