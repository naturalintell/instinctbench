"""Private people's names in the text of items.

  python -m instinctbench.private <sector | family ...> [--show N]    how many built items may name a private person, with N places each, surnames masked

named(text) gives the places where a first name stands next to a surname, so a family can leave such a record out. It uses the US Census Bureau's name lists of 1990,
minus firms, streets, schools and ordinary words. It finds likely names, not all names: names that are rare in the United States slip through, and it cannot tell an official from a private person."""
import argparse, os, re
from collections import Counter
from functools import lru_cache
AFTER = set("""street st avenue ave road rd drive dr lane ln boulevard blvd court ct place pl way highway hwy parkway pkwy circle terrace square plaza bridge park trail creek river lake island bay beach hill hills valley county parish city town township village district airport field house building tower center centre hall
junior infant infants nursery school schools academy college university elementary primary secondary high middle hospital clinic infirmary church chapel cathedral library museum theatre theater stadium estate farm farms ranch cemetery memorial foundation trust fund institute society association company co corp corporation inc incorporated llc llp lp ltd limited plc group partners
brothers bros sons son services service supply supplies construction electric industries enterprises international products motors ford toyota honda bank insurance systems associates consulting properties realty homes home hotel inn restaurant cafe grill pub public market store stores shop deere virus disease syndrome test scale act law rule method model bay port fort mill mills works press""".split())
NOT = set("""martin luther|luther king|columbus day|john deere|john hancock|john cunningham|james bay|st john|saint john|virginia beach|charlotte county|santa maria|santa rosa|san jose|san juan|san diego|santa barbara|santa clara|los angeles|las vegas|van buren|jack daniel|jack daniels|johns hopkins|johnson johnson|mary kay|stephen king|jesus christ|king charles|king george|queen elizabeth|prince william|prince george|north carolina|south carolina|west virginia|new jersey|marks spencer|ann arbor|baton rouge|morgan stanley|wells fargo|charles schwab|jp morgan|martin marietta|ernst young|hong kong|vena cava|mia due|eddy current|del rio|san marcos|santo domingo|union jack|monte carlo|sierra leone|diego garcia|fannie mae|freddie mac|kitty hawk|eli lilly|otto bock|santa claus|santa cruz|santa ana|santa monica|santa fe|santa catarina|hilton head|juana diaz|duncan hines|harris teeter|jimmy dean|sara lee|harry potter|mercedes benz|marcus gunn|kirby bauer|louis vuitton|philip morris|merlin arthur""".split("|"))
SURNAME = set("hall hill hills ford field fields house park mill mills church bridge lane law test price".split())      # words of AFTER that are surnames too, counted after a cue
CUE = set("for to by per mr mrs ms miss dr contact contacted owner tenant resident patient employee claimant student named inspector officer manager neighbor neighbour applicant with from and witness driver".split())
WORD = re.compile(r"[A-Za-z][A-Za-z'’\-]*\.?")
@lru_cache(None)
def lists():
    """(first names, surnames, those of both that are also ordinary words)"""
    with open(os.path.join(os.path.dirname(__file__), "census_names.txt"), encoding="utf-8") as h: d = dict(l.rstrip("\n").split("\t", 1) for l in h)
    return tuple(frozenset(d[k].split(" ")) for k in ("first", "last", "words"))

def named(text):
    """[(start, start of the surname, end)] of each likely name in the text."""
    first, last, words = lists(); T = [(m.start(), m.end(), m.group()) for m in WORD.finditer(text or "")]; out = []; low = [t[2].lower().rstrip(".") for t in T]; up = [t[2][0].isupper() for t in T]
    near = lambda i, j: j < len(T) and re.fullmatch(r"[ \t]{1,2}", text[T[i][1]:T[j][0]]) is not None
    i = 0
    while i < len(T) - 1:
        a = low[i]; j = i + 1; i += 1
        if a not in first or not up[i - 1] or len(a) < 3 or not near(i - 1, j): continue
        if len(low[j]) == 1 and up[j] and near(j, j + 1): j += 1      # a middle initial
        b = low[j]; b0 = re.split(r"-|^o['’]|^mc(?=[a-z]{4})", b)[-1]
        cue = i >= 2 and low[i - 2] in CUE; alone = not (near(j, j + 1) and up[j + 1])      # "Joseph Young is": a clear first name, an ordinary word in capitals, and no third word that would make it a building or a product
        if not up[j] or len(b) < 3 or not (b in last or b0 in last) or b in AFTER and not (cue and alone and b in SURNAME) or "%s %s" % (a, b) in NOT: continue
        if near(j, j + 1) and low[j + 1] in AFTER and up[j + 1]: continue      # John Smith Road
        if a in words and b in words: continue
        if (a in words or b in words) and not cue and not (a not in words and alone and not T[j][2].isupper()): continue
        out.append((T[i - 1][0], T[j][0], T[j][1])); i = j + 1
    return out

TITLED = re.compile(r"\b(?:Drs?|Mr|Mrs|Ms|Miss|Prof(?:essors?|s)?|(?:SMS|MS|TS|SS|S)gt|Capt|Lt)\b\.? +(?:(?:van|von|de|del|den|der|di|la|le) +)*([A-Z][A-Za-z\u00c0-\u024f'\u2019\-]+)")
TURNED = re.compile(r"\b([A-Z][a-z]{2,}(?:-[A-Z][a-z]+)?|[A-Z]{3,}), ([A-Z][a-z]{2,}|[A-Z]{3,}) [A-Z]\b(?!['\u2019.]?[A-Za-z\d&])")
NOBODY = set("speaker president chairman chair minister secretary ambassador pepper oetker martens scholl strange the this that these his her he she they it we in on at after before when while and but or no not note report release diagnosed hand found left right".split())
def titled(text):
    """True when a surname follows a title ("Dr. Miller"), or a name is written surname first with an initial ("Smith, Mary J"). named() sees neither. Meant for kinds where a name would stand beside a verdict, a complaint or an accident."""
    first, last, _ = lists(); t = text or ""
    return any(m.group(1).lower() not in NOBODY for m in TITLED.finditer(t)) or any(m.group(2).lower() in first and (m.group(1).lower().split("-")[0] in last or m.group(1).lower() in last) for m in TURNED.finditer(t))

def mask(text, m, before=60, after=40):
    a, b, c = m; return (text[max(0, a - before):b] + text[b] + "***" + text[c:c + after]).replace("\n", " / ")

def main():
    import duckdb
    from .build import pick
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("names", nargs="+"); a.add_argument("--show", type=int, default=0); a = a.parse_args(); total = 0
    for f in pick(a.names):
        p = "data/items/%s.parquet" % f
        if not os.path.exists(p): continue
        R = duckdb.execute("select state,options from '%s' order by md5(id)" % p).fetchall(); opt = Counter(); hits = []
        for s, o in R:
            m = named(s)
            if m: hits.append((s, m[0]))
            elif named(o): opt[o] += 1; hits.append((o, named(o)[0])) if opt[o] == 1 else None
        n = sum(1 for s, _ in hits if s not in opt) + sum(opt.values()); total += n
        if n: print("%-42s %6d items, %5d (%.2f%%) may name a person" % (f, len(R), n, 100 * n / len(R))); [print("     " + mask(s, m)) for s, m in hits[:a.show]]
    print("%d items may name a person. Read them: officials, authors and firms are fine, private people are not." % total)
if __name__ == "__main__": main()
