"""Retail, wholesale and e-commerce: product data, packs and labels, prices and offers, deliveries and stock, customers and returns."""
import csv, datetime as dt, gzip, io, json, re, urllib.parse, zipfile
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..sources import sector, source

S = "retail-wholesale"
sector(S, "Retail, wholesale & e-commerce", ["42", "44", "45"], "Product data, packs and labels, prices and offers, deliveries and stock, customers and returns.", {
    "product-listings": "Product listings & catalogues",
    "packs-labels": "Packs, barcodes & labels",
    "prices-offers": "Prices & offers",
    "orders-stock": "Deliveries & stock",
    "customers-returns": "Customers, credit & returns",
})

# ------------------------------------------------------------------ sources
def day(s): return dt.date.fromisoformat(str(s)[:10])
def socrata(get, host, id, select, where=None, order=":id", page=50000):
    """Every row of a Socrata dataset, only the columns asked for."""
    n = 0
    while True:
        q = {"$select": select, "$order": order, "$limit": page, "$offset": n, **({"$where": where} if where else {})}
        r = list(csv.DictReader(io.StringIO(get.text("https://%s/resource/%s.csv?%s" % (host, id, urllib.parse.urlencode(q))))))
        yield from r
        n += len(r)
        if len(r) < page: return

@source("amazon-berkeley-objects", S, "Amazon (Amazon Berkeley Objects)", "CC BY 4.0", "https://amazon-berkeley-objects.s3.amazonaws.com/index.html", "https://amazon-berkeley-objects.s3.amazonaws.com/index.html", "English listings; phone cases, half of the file, are cut to a sample.")
def _(get):
    import tarfile
    en = lambda v: [y["value"] for y in v or [] if str(y.get("language_tag", "en")).startswith("en") and y.get("value")]
    def dim(v):
        v = (v or {}).get("normalized_value") or {}; return "%g %s" % (round(v["value"], 2), v["unit"]) if v.get("value") else ""
    with tarfile.open(get.file("https://amazon-berkeley-objects.s3.amazonaws.com/archives/abo-listings.tar")) as t:
        for m in t:
            if not m.name.endswith(".json.gz"): continue
            for l in gzip.open(t.extractfile(m)):
                x = json.loads(l); name = en(x.get("item_name")); ty = (x.get("product_type") or [{}])[0].get("value")
                if not name or not ty or (ty == "CELLULAR_PHONE_CASE" and h("abo", x["item_id"]) % 20): continue
                d = x.get("item_dimensions") or {}; f = lambda k: (en(x.get(k)) or [""])[0]
                yield {"id": x["item_id"], "domain": x.get("domain_name"), "type": ty, "name": name[0], "brand": f("brand"), "bullets": en(x.get("bullet_point"))[:8], "color": f("color"), "material": f("material"), "fabric": f("fabric_type"), "style": f("style"), "shape": f("item_shape"),
                       "pattern": f("pattern"), "finish": f("finish_type"), "weight": dim((x.get("item_weight") or [None])[0]), "height": dim(d.get("height")), "width": dim(d.get("width")), "length": dim(d.get("length"))}

@source("bestbuy-open-data-set", S, "Best Buy (developer open data set)", "CC0 1.0", "https://github.com/BestBuyAPIs/open-data-set/blob/master/LICENSE", "https://github.com/BestBuyAPIs/open-data-set")
def _(get):
    for x in json.load(gzip.open(get.file("https://raw.githubusercontent.com/BestBuyAPIs/open-data-set/master/products.json.gz"))):
        yield {"sku": x["sku"], "name": x["name"], "kind": x["type"], "price": x["price"], "upc": x.get("upc"), "path": [c["name"] for c in x["category"]], "description": x.get("description"), "maker": x.get("manufacturer"), "model": x.get("model")}

@source("usda-branded-foods", S, "US Department of Agriculture, FoodData Central (data supplied by the brand owners)", "CC0 1.0", "https://fdc.nal.usda.gov/api-guide/", "https://fdc.nal.usda.gov/download-datasets/", "One row per barcode: the newest record, and the oldest one beside it.")
def _(get):
    p = get.file("https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_branded_food_csv_2026-10-29.zip"); out = {}
    with zipfile.ZipFile(p) as z:
        for n in z.namelist():
            b = n.split("/")[-1]
            if b in ("branded_food.csv", "food.csv"):
                out[b] = "%s/%s" % (get.dir, b)
                with z.open(n) as f, open(out[b], "wb") as o:
                    while x := f.read(1 << 22): o.write(x)
    R = lambda b: "read_csv('%s', all_varchar=true, header=true, delim=',', quote='\"', escape='\"')" % out[b]
    return """with t as (select b.gtin_upc gtin, b.fdc_id, trim(b.brand_owner) owner, trim(b.brand_name) brand, trim(f.description) name, trim(b.ingredients) ing, b.branded_food_category cat, b.data_source src, trim(b.package_weight) pack, f.publication_date pub, b.modified_date mod
          from %s b join %s f using(fdc_id) where b.market_country in ('United States','US') and length(b.gtin_upc) between 8 and 14),
        a as (select gtin, count(*) n, arg_max(fdc_id,pub) fdc_id, arg_max(src,pub) src, arg_max(owner,pub) owner, arg_max(brand,pub) brand, arg_max(name,pub) as name, arg_max(ing,pub) ing, arg_max(cat,pub) cat, arg_max(pack,pub) pack, max(pub) pub, arg_max(mod,pub) mod,
          arg_min(fdc_id,pub) fdc_id0, arg_min(name,pub) name0, arg_min(owner,pub) owner0, arg_min(brand,pub) brand0, arg_min(ing,pub) ing0, arg_min(pack,pub) pack0, min(pub) pub0 from t group by gtin)
        select * exclude(ing,ing0), case when ing ilike '%%contains:%%' then left(ing,2500) else left(ing,420) end ing, case when name0<>name then left(ing0,420) end ing0 from a""" % (R("branded_food.csv"), R("food.csv"))

HKU = "https://online-price-watch.consumer.org.hk/opw/opendata/pricewatch_en.csv"
@source("hk-online-price-watch", S, "Consumer Council, Hong Kong", "Free reuse with attribution, commercial use included (DATA.GOV.HK terms)", "https://data.gov.hk/en/terms-and-conditions", "https://data.gov.hk/en-data/dataset/cc-pricewatch-pricewatch", "The first published file of each month, from the archive on data.gov.hk.")
def _(get):
    A = "https://api.data.gov.hk/v1/historical-archive/"; u = urllib.parse.quote(HKU, safe=""); T = []
    for a, b in (("20250101", "20251231"), ("20260101", "20261229")): T += get.json(A + "list-file-versions?url=%s&start=%s&end=%s" % (u, a, b))["timestamps"]
    first = {}
    for t in sorted(T): first.setdefault(t[:6], t)
    for t in first.values():
        for x in csv.DictReader(io.StringIO(get.text(A + "get-file?url=%s&time=%s" % (u, t)).lstrip("\ufeff"))):
            yield {"date": "%s-%s-%s" % (t[:4], t[4:6], t[6:8]), "cat1": x["Category 1"], "cat2": x["Category 2"], "cat3": x["Category 3"], "code": x["Product Code"], "brand": x["Brand"], "name": x["Product Name"], "shop": x["Supermarket Code"], "price": x["Price"], "offer": x["Offers"]}

@source("malaysia-pricecatcher", S, "Ministry of Domestic Trade and Cost of Living and Department of Statistics, Malaysia", "CC BY 4.0", "https://data.gov.my/data-catalogue/pricecatcher", "https://data.gov.my/data-catalogue/pricecatcher", "Shop names and addresses are not kept.")
def _(get):
    B = "https://storage.data.gov.my/pricecatcher/"; P = [get.file(B + "pricecatcher_%s.parquet" % m) for m in ("2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11")]; i = get.file(B + "lookup_item.parquet"); s = get.file(B + "lookup_premise.parquet")
    return "select p.date, p.premise_code shop, p.item_code item, p.price, i.item as name, i.unit, i.item_category cat, trim(s.premise_type) kind, s.state from read_parquet(%r) p join '%s' i using(item_code) join '%s' s using(premise_code) where p.price>0 and p.item_code>0 and hash(p.premise_code,p.item_code)%%3=0" % (P, i, s)

ONS = "https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceindicescpiandretailpricesindexrpiitemindicesandpricequotes"
@source("ons-price-quotes", S, "UK Office for National Statistics", "Open Government Licence v3.0", "https://www.ons.gov.uk/help/termsandconditions", ONS)
def _(get):
    L = sorted(set(re.findall(r'href="(/file\?uri=[^"]+/upload-pricequotes2026\d\d\.csv)"', get.text(ONS)))); P = [get.file("https://www.ons.gov.uk" + u, u.split("/")[-1]) for u in L]
    return "select QUOTE_DATE m, CS_ID item, CS_DESC name, VALIDITY ok, SHOP_CODE shop, cast(PRICE as double) price, INDICATOR_BOX flag, REGION region, SHOP_TYPE kind, STRATUM_CELL cell, cast(BASE_PRICE_CPI as double) base from read_csv(%r, all_varchar=true, header=true, delim=',', quote='\"', escape='\"')" % P

@source("french-fuel-prices", S, "French Ministry for the Economy (prix-carburants.gouv.fr)", "Licence Ouverte / Open Licence 2.0", "https://www.prix-carburants.gouv.fr/rubrique/opendata/", "https://www.prix-carburants.gouv.fr/rubrique/opendata/", "Street addresses are not kept.")
def _(get):
    for y in ("2025", "2026"):
        with zipfile.ZipFile(get.file("https://donnees.roulez-eco.fr/opendata/annee/" + y, y + ".zip")) as z, z.open(z.namelist()[0]) as f:
            s = None
            for l in f:
                l = l.decode("latin-1").strip()
                if l.startswith("<pdv "): a = dict(re.findall(r'(\w+)="([^"]*)"', l)); s = {"station": a["id"], "dept": a["cp"][:2], "road": a.get("pop"), "town": "", "auto": None}; P = defaultdict(lambda: defaultdict(list)); O = defaultdict(list)
                elif l.startswith("<ville>"): s["town"] = html.unescape(re.sub("<[^>]+>", "", l))
                elif l.startswith("<horaires"): s["auto"] = 'automate-24-24="1"' in l
                elif l.startswith("<prix "):
                    a = dict(re.findall(r'(\w+)="([^"]*)"', l))
                    if a.get("valeur") and a.get("maj"): P[a["nom"]][a["maj"][:7]].append(float(a["valeur"]))
                elif l.startswith("<rupture "):
                    a = dict(re.findall(r'(\w+)="([^"]*)"', l))
                    if a.get("nom") and a.get("debut"): O[a["nom"]].append([a["debut"], a.get("fin", ""), a.get("type", "")])
                elif l.startswith("</pdv>"):
                    for k in P: yield {**s, "year": y, "fuel": k, "prices": json.dumps({m: round(sum(v) / len(v), 3) for m, v in sorted(P[k].items())}), "outages": json.dumps(sorted(O.get(k, [])))}

FRN = "https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K"
@source("dingdong-fresh-stock", S, "Dingdong (FreshRetailNet-50K)", "CC BY 4.0", FRN, FRN, "One in six of the 50,000 shop-product pairs. Shops, cities and products are numbers in the source, and sales are scaled by a factor that is not given.")
def _(get):
    p = [get.file(FRN + "/resolve/c374e85975c82816c495acfa904cc55ab14a47d3/data/%s.parquet" % n) for n in ("train", "eval")]
    return """select city_id city, store_id store, product_id product, third_category_id cat, dt, round(sale_amount,3) sold, stock_hour6_22_cnt out_hours, list_position(list_slice(hours_stock_status,7,22),1) first_out, round(discount,3) discount, holiday_flag holiday, activity_flag activity
          from read_parquet([%s]) where (store_id*1000+product_id)%%6=0 order by store,product,dt""" % ",".join("'%s'" % x for x in p)

@source("uci-online-retail", S, "UCI Machine Learning Repository (Online Retail II, donated by Daqing Chen)", "CC BY 4.0", "https://archive.ics.uci.edu/dataset/502/online+retail+ii", "https://archive.ics.uci.edu/dataset/502/online+retail+ii", "Customers are numbers in the source.")
def _(get):
    z = zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(get.file("https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip")).read("online_retail_II.xlsx")))
    SS = [html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", x, re.S))) for x in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode(), re.S)]; C = "ABCDEFGH"; seen = set()
    for n in sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet")):
        for i, r in enumerate(re.finditer(r"<row [^>]*>(.*?)</row>", z.read(n).decode(), re.S)):
            if not i: continue
            v = {}
            for c, a, x in re.findall(r'<c r="([A-Z]+)\d+"([^>]*)>(?:<f>.*?</f>)?<v>(.*?)</v>', r.group(1)): v[c] = SS[int(x)] if 't="s"' in a else html.unescape(x)
            if not all(c in v for c in "ABDEF"): continue
            t = dt.datetime(1899, 12, 30) + dt.timedelta(minutes=round(float(v["E"]) * 1440)); k = tuple(v.get(c) for c in C)
            if n.endswith("2.xml") and t < dt.datetime(2010, 12, 10) and k in seen: continue        # the two sheets overlap in December 2010
            if t >= dt.datetime(2010, 12, 1): seen.add(k)
            yield {"invoice": v["A"], "code": v["B"], "name": re.sub(r"\s+", " ", v.get("C", "")).strip(), "qty": int(float(v["D"])), "time": t.isoformat(" ")[:16], "price": float(v["F"]), "customer": v.get("G", "").split(".")[0], "country": v.get("H", "")}

@source("fns-snap-retailers", S, "US Department of Agriculture, Food and Nutrition Service", "US government work, public domain (17 U.S.C. 105)", "https://www.usa.gov/government-copyright", "https://www.fns.usda.gov/snap/retailer/historical-data", "Street addresses are replaced by a hash, which only tells whether two shops stood at one address.")
def _(get):
    with zipfile.ZipFile(get.file("https://www.fns.usda.gov/sites/default/files/resource-files/snap-retailer-locator-data2005-2025.zip")) as z:
        for x in csv.DictReader(io.TextIOWrapper(z.open(next(i for i in z.namelist() if i.lower().endswith(".csv"))), "utf-8-sig", errors="replace")):
            c = {a.strip(): re.sub(r"\s+", " ", b or "").strip() for a, b in x.items() if a}; d = lambda s: "%s-%02d-%02d" % (s.split("/")[2], int(s.split("/")[0]), int(s.split("/")[1])) if s.count("/") == 2 else ""
            yield {"id": c["Record ID"], "name": c["Store Name"], "type": c["Store Type"], "city": c["City"], "state": c["State"], "zip": c["Zip Code"], "place": "%x" % (h("snap", c["Street Number"].upper(), c["Street Name"].upper(), c["Zip Code"]) % 16 ** 10), "start": d(c["Authorization Date"]), "end": d(c["End Date"])}


# ------------------------------------------------------------------ product listings and catalogues
ABOU = "https://amazon-berkeley-objects.s3.amazonaws.com/index.html"; FDCU = "https://fdc.nal.usda.gov/food-details/%s/nutrients"
words = lambda s: set(re.findall(r"[a-z0-9]{2,}", str(s or "").lower()))
def jac(a, b): a, b = words(a), words(b); return len(a & b) / (len(a | b) or 1)
def pairs(x): return "\n".join("%s: %s" % (k, v) for k, v in x if v)

slug = lambda s: re.sub(r"\W+", "_", s.lower()).strip("_")
SPEC = {"color": ("Colour", ["What colour is it?", "Which colour will I get?"]), "material": ("Material", ["What is it made of?", "What is it made from?"]), "weight": ("Item weight", ["How heavy is it?", "What does it weigh?"]), "height": ("Height", ["How tall is it?", "How high is it?"]), "width": ("Width", ["How wide is it?", "What is its width?"]), "length": ("Length", ["How long is it?", "What is its length?"])}
COLW = re.compile(r"(?i)\b(black|white|grey|gray|red|blue|green|yellow|orange|purple|pink|brown|beige|tan|navy|teal|silver|gold|golden|bronze|copper|ivory|cream|multi\w*|colou?r\w*|espresso|walnut|oak|charcoal|charm|rose|khaki|maroon|turquoise|natural|clear|nickel|chrome|brass|dark|light|shade|hue|finish)\b")
MATW = re.compile(r"(?i)\b(\w*wood\w*|oak|walnut|pine|birch|bamboo|metal|steel|iron|alumini?um|brass|zinc|alloy|nickel|bronze|copper|silver|gold|platinum|leather\w*|suede|cotton|polyester|nylon|linen|wool|silk|velvet|jute|canvas|rubber|silicone|plastic\w*|polypropylene|acrylic|resin|vinyl|foam|glass|ceramic|stoneware|porcelain|marble|stone|concrete|paper|fabric|microfib\w*|synthetic|textile|mesh|made (?:of|from)|material\w*|upholster\w*|polyurethane|pu|tpu|pvc|abs)\b")
WEIW = re.compile(r"(?i)(?:\b|(?<=\d))(?:lbs?|gms?|pounds?|ounces?|oz|kg|kilo\w*|grams?|g|weigh\w*|lightweight|heavy|light)\b"); DIMW = re.compile(r"""(?i)\d\s*(?:-|–)?\s*(?:"|''|”|inch\w*|in\b|cm\b|mm\b|feet|foot|ft\b|metres?|meters?|m\b|x\b|×|[LWHD]\b)|\b(?:tall|wide|width|height|length|dimension\w*|measur\w*|size)\b""")
@family("listing_answers_question", "product-listings", "choice", "injected_error", "read", "A customer asks about a product, and a shop assistant wants to give the reply shown. Is the reply right, going only by the listing?",
        {"right": "Yes: the listing says so.", "wrong": "No: the listing says something else.", "not_stated": "The listing does not say."},
        "Amazon's own listings with their specification fields. The reply is the value of a field, or code puts in the value of another product of the same type, or code removes the line that would settle the question. A line is only removed where the rest of the listing has no word or number of that kind, and sizes and weights are only asked about where the text above gives none. In all items code also leaves out other lines at random, so a missing line tells nothing.", ["amazon-berkeley-objects"], decision="Answer a customer's question from the listing, or say that it is not stated")
def _():
    R = [x for x in rows("select distinct on (id) * from {amazon-berkeley-objects} where type<>'CELLULAR_PHONE_CASE' order by id,domain")]; pool = defaultdict(list)
    for x in R:
        for k in SPEC:
            if x[k] and len(x[k]) < 40: pool[(x["type"], k)].append(x[k])
    pool = {k: sorted(set(v), key=lambda y: h("pool", y)) for k, v in pool.items()}
    for x in R:
        r = rng("ask", x["id"]); text = clean(x["name"]) + "\n" + "\n".join("- " + clean(b, 200) for b in (x["bullets"] or [])[:5]); have = [k for k in SPEC if x[k] and len(x[k]) < 40]; r.shuffle(have)
        if len(have) < 3 or len(text) < 150: continue
        for k in have[:2]:
            W = {"color": COLW, "material": MATW, "weight": WEIW}.get(k, DIMW); v = x[k]; L = pool[(x["type"], k)]; j = r.randrange(len(L)); mine = words(v) - {"pounds", "inches"}; vals = [y for y in (L[j:] + L[:j])[:60] if y != v and not (words(y) & mine) and y.lower() not in text.lower()]; kind = r.choice(["right", "wrong", "not_stated", "not_stated", "not_stated"])
            if k not in ("color", "material"):
                n = float(v.split()[0]); vals = [y for y in vals if y.split()[-1] == v.split()[-1] and 1.15 < max(n, float(y.split()[0])) / max(1e-9, min(n, float(y.split()[0]))) < 4]
                if any(x[o] and o != k and x[o].split()[0] == v.split()[0] for o in ("height", "width", "length")): continue
            elif (COLW if k == "color" else MATW).search(text) and kind != "not_stated" and v.lower() not in text.lower(): continue       # the text may use another word for it
            if not vals or ((kind == "not_stated" or k not in ("color", "material")) and W.search(text)): continue       # the text may give another weight or size than the field
            say = r.choice(vals) if kind == "wrong" or (kind == "not_stated" and r.random() < .5) else v; keep = [o for o in have if o != k]; keep = [o for o in keep if r.random() < .6]; ls = keep + ([] if kind == "not_stated" else [k]); ls.sort(key=list(SPEC).index)
            spec = "\n".join("%s: %s" % (SPEC[o][0], x[o]) for o in ls); q = r.choice(SPEC[k][1])
            yield Cand(x["brand"] + "|" + x["id"][:6], "Listing\n%s%s\n\nCustomer: %s\nReply: %s" % (text, "\nDetails\n" + spec if spec else "", q, say), kind, None, x["id"], ABOU, {"field": k, "value": v, "removed": kind == "not_stated", "reply": say, "item_id": x["id"]})

GROC = """Candy|Chocolate|Popcorn, Peanuts, Seeds & Related Snacks|Chips, Pretzels & Snacks|Cheese|Cookies & Biscuits|Crackers & Biscotti|Ice Cream & Frozen Yogurt|Pickles, Olives, Peppers & Relishes|Breads & Buns|Cakes, Cupcakes, Snack Cakes|Croissants, Sweet Rolls, Muffins & Other Pastries|Fruit & Vegetable Juice, Nectars & Fruit Drinks
Seasoning Mixes, Salts, Marinades & Tenderizers|Snack, Energy & Granola Bars|Cereal|Soda|Water|Ketchup, Mustard, BBQ & Cheese Sauce|Dips & Salsa|Yogurt|Pasta by Shape & Type|Salad Dressing & Mayonnaise|Frozen Dinners & Entrees|Frozen Appetizers & Hors D'oeuvres|Pepperoni, Salami & Cold Cuts|Sausages, Hotdogs & Brats|Milk|Powdered Drinks
Vegetable & Cooking Oils|Canned Vegetables|Frozen Vegetables|Baking Decorations & Dessert Toppings|Pizza|Prepared Pasta & Pizza Sauces|Frozen Fish & Seafood|Cake, Cookie & Cupcake Mixes|Jam, Jelly & Fruit Spreads|Canned & Bottled Beans|Canned Fruit|Tomatoes|Energy, Protein & Muscle Recovery Drinks|Nut & Seed Butters|Canned Soup
Iced & Bottle Tea|Rice|Syrups & Molasses|Butter & Spread|Granulated, Brown & Powdered Sugar|Cream|Honey|Tea Bags|Canned Seafood|Flours & Corn Meal|Chewing Gum & Mints|Puddings & Custards""".replace("\n", "|").split("|")
@family("grocery_shelf_category", "product-listings", "choice", "publisher_field", "classify", "Under which shelf category is this grocery product filed?", {slug(c): c for c in GROC},
        "The category field of the product's record in USDA's branded foods file, which brand owners and a label data company fill in. Categories named 'other' and those that overlap others by their names are left out.", ["usda-branded-foods"], decision="Put a new grocery line on the right shelf")
def _():
    for x in rows("select * from {usda-branded-foods} where src='LI' and cat in (%s) and hash(gtin)%%3=0 order by gtin" % ",".join("'%s'" % c.replace("'", "''") for c in GROC)):
        if len(x["name"] or "") < 6 or not x["ing"]: continue
        yield Cand(x["owner"] or x["gtin"], pairs([("Product", x["name"]), ("Brand", x["brand"]), ("Pack", x["pack"]), ("Ingredients", clean(x["ing"], 260))]), slug(x["cat"]), None, x["gtin"], FDCU % x["fdc_id"], {"category": x["cat"], "barcode": x["gtin"]}, "", x["pub"])

OZ = {"oz": 28.3495, "lb": 453.592, "g": 1.0, "kg": 1000.0, "floz": 29.5735, "ml": 1.0, "l": 1000.0, "qt": 946.353, "pt": 473.176, "gal": 3785.41}; MASS = {"oz", "lb", "g", "kg"}
UNIT = {"oz": "oz", "ounce": "oz", "ounces": "oz", "lb": "lb", "lbs": "lb", "pound": "lb", "pounds": "lb", "g": "g", "gram": "g", "grams": "g", "kg": "kg", "fl oz": "floz", "ml": "ml", "l": "l", "liter": "l", "liters": "l", "quart": "qt", "quarts": "qt", "qt": "qt", "pint": "pt", "pints": "pt", "gallon": "gal", "gallons": "gal"}
def measures(p):
    """'16 oz/1 lbs/454 g' -> [(16, 'oz', 453.6), ...]; None when any part is not one number and one known unit, or when weight and volume are mixed."""
    out = []
    for a in str(p or "").split("/"):
        m = re.fullmatch(r"\s*(\d{1,4}(?:\.\d{1,3})?)\s*([a-z. ]+?)\s*", a.lower()); u = UNIT.get(re.sub(r"\s+", " ", m.group(2).replace(".", " ")).strip()) if m else None
        if not u or float(m.group(1)) <= 0: return
        out.append((float(m.group(1)), u, float(m.group(1)) * OZ[u]))
    return out if len(out) > 1 and len({u in MASS for _, u, _ in out}) == 1 and len({u for _, u, _ in out}) == len(out) else None
def spread(m): v = [x[2] for x in m]; return max(v) / min(v) - 1
def grams(p):
    m = measures(p) or measures("%s/%s" % (p, p.split()[0] + " " + p.split()[-1])) if p and len(p.split()) == 2 and "/" not in p else measures(p); return m[0][2] if m else None

@family("same_product_listing", "product-listings", "noul", "publisher_field", "match", "Two supplier files describe a grocery product. Is it one and the same product, sold under one barcode? Another flavour, recipe or pack size has another barcode.", {"yes": "Yes, the same product", "no": "No, two different products"},
        "The barcode of the two records in USDA's branded foods file, which is withheld. A 'yes' pairs the oldest and the newest record of one barcode, whose descriptions differ. A 'no' pairs records of two barcodes of one company with similar descriptions, and only where the pack size or the ingredients differ. Pairs are matched so that descriptions are equally alike in both groups.", ["usda-branded-foods"], balance=1.0, decision="Merge or keep apart two supplier records of a product")
def _():
    by = defaultdict(list)
    for x in rows("select * exclude(cat,src,mod) from {usda-branded-foods} where src='LI' and ing is not null and pack is not null and length(name)>8 and owner is not null order by gtin"): by[x["owner"]].append(x)
    B = defaultdict(lambda: ([], [])); show = lambda n, p, i: "Description: %s\nPack: %s\nIngredients: %s" % (clean(n, 160), p, clean(i, 200)); near = lambda a, b: a and b and abs(a / b - 1) < .03
    for ow, L in by.items():
        for i, x in enumerate(L):
            if x["ing0"] and x["pack0"] and near(grams(x["pack0"]), grams(x["pack"])):
                j = jac(x["name0"], x["name"]); k = jac(x["ing0"][:200], x["ing"][:200])
                if j < 1: B[int(j * 8), int(k * 5)][0].append((ow, x, show(x["name0"], x["pack0"], x["ing0"]), show(x["name"], x["pack"], x["ing"]), "yes", {"barcode_1": x["gtin"], "barcode_2": x["gtin"], "record_dates": [x["pub0"], x["pub"]]}))
            r = rng("same", x["gtin"]); C = [y for y in L[max(0, i - 30):i + 30] if y is not x] if len(L) < 1500 or i % 3 == 0 else []; C = sorted(((jac(x["name"], y["name"]), y["gtin"], y) for y in r.sample(C, min(12, len(C)))), key=lambda z: (-z[0], z[1]))[:2]
            for j, _, y in C:
                k = jac(x["ing"][:200], y["ing"][:200]); a, b = grams(x["pack"]), grams(y["pack"])
                if j < .12 or not a or not b or (near(a, b) and k > .85) or (j == 1 and near(a, b)): continue
                B[min(7, int(j * 8)), int(k * 5)][1].append((ow, x, show(x["name"], x["pack"], x["ing"]), show(y["name"], y["pack"], y["ing"]), "no", {"barcode_1": x["gtin"], "barcode_2": y["gtin"]}))
    for k in sorted(B):
        yn = B[k]; n = min(len(yn[0]), len(yn[1]))
        for c in yn:
            for ow, x, a, b, l, e in sorted(c, key=lambda z: h("pick", z[1]["gtin"], z[4], z[3]))[:n]:
                if h("flip", x["gtin"]) % 2: a, b = b, a
                yield Cand(ow, "File 1\n%s\n\nFile 2\n%s" % (a, b), l, None, x["gtin"], FDCU % x["fdc_id"], e, "", x["pub"])

@family("electronics_shelf", "product-listings", "choice", "publisher_field", "match", "On which shelf of the electronics shop's website does this product stand?", {},
        "The lowest category of the product in Best Buy's open data set. Wrong options are neighbouring categories under the same parent, or under the parent above it.", ["bestbuy-open-data-set"], decision="Choose the shelf of a new product")
def _():
    R = [x for x in rows("select * from {bestbuy-open-data-set} where len(path)>=3 and length(description)>40 order by sku")]; kids = defaultdict(Counter); bad = re.compile(r"(?i)^(all|other|shop|more|name brands|see|top|outlet|featured|clearance)\b|accessories$|& more|deals|\d{4}")
    for x in R:
        for i in range(1, len(x["path"])): kids[tuple(x["path"][:i])][x["path"][i]] += 1
    for x in R:
        p = x["path"]; me = p[-1]; r = rng("shelf", x["sku"]); near = lambda q: [k for k, n in kids[tuple(q)].items() if n >= 5 and k != me and not bad.search(k) and not words(me) <= words(k) and not words(k) <= words(me)]
        if bad.search(me): continue
        a = sorted(near(p[:-1])); b = sorted(set(near(p[:-2])) - set(a) - {p[-2]}) if len(p) > 3 else []; r.shuffle(a); r.shuffle(b); w = (a + b)[:5]
        if len(w) < 4: continue
        o, l = lettered(r, me, w); d = clean(x["description"], 420)
        yield Cand("sku:%s" % (int(x["sku"]) // 50), pairs([("Product", clean(x["name"], 160)), ("Maker", x["maker"]), ("Description", d)]), l, o, str(x["sku"]), "https://github.com/BestBuyAPIs/open-data-set", {"path": " > ".join(p), "sku": x["sku"]}, "", "2016-05")

# "Specialty", "miscellaneous" and "table wine" shelves are left out: they overlap the others.
# ------------------------------------------------------------------ packs, barcodes and labels
def check_digit(d): return (10 - sum(int(c) * (3 if i % 2 == 0 else 1) for i, c in enumerate(reversed(d)))) % 10
GTIN = lambda g: len(g) in (8, 12, 13, 14) and g.isdigit() and len(set(g.lstrip("0"))) > 2
CHECKQ = "Is the last digit of this barcode the right check digit? Leave out the last digit. Going from right to left, multiply the other digits by 3, 1, 3, 1 and so on, and add up. The check digit is what must be added to reach the next multiple of 10."
@family("retail_barcode_check_digit", "packs-labels", "noul", "injected_error", "compute", CHECKQ, {"yes": "Yes, the check digit is right", "no": "No, the check digit is wrong"},
        "Barcodes of real products in USDA's branded foods file and Best Buy's data set whose check digit is right. In half of them code changed one digit or swapped two neighbouring digits, and the rule in the question, computed by code, then fails.", ["usda-branded-foods", "bestbuy-open-data-set"], numeric=True, balance=1.0, cap=12000, decision="Reject a mistyped barcode before it enters the product file")
def _():
    for x in rows("select gtin,name,fdc_id id,'f' src,pub from {usda-branded-foods} where hash(gtin)%25=0 union all select upc,name,sku::varchar,'b',null from {bestbuy-open-data-set} where upc is not null and hash(upc)%12=0 order by gtin"):
        g = x["gtin"]
        if not GTIN(g) or check_digit(g[:-1]) != int(g[-1]): continue
        r = rng("gtin", g); s, how = g, "as published"
        if r.random() < .5:
            for _ in range(20):
                i = r.randrange(1, len(g) - 1)
                if r.random() < .5: s, how = g[:i] + r.choice([c for c in "0123456789" if c != g[i]]) + g[i + 1:], "digit %d changed" % (i + 1)
                else: s, how = g[:i] + g[i + 1] + g[i] + g[i + 2:], "digits %d and %d swapped" % (i + 1, i + 2)
                if check_digit(s[:-1]) != int(s[-1]): break
        ok = check_digit(s[:-1]) == int(s[-1])
        yield Cand("gtin:" + g[:7], "Product: %s\nBarcode: %s" % (clean(x["name"], 120), s), "yes" if ok else "no", None, g, FDCU % x["id"] if x["src"] == "f" else "https://github.com/BestBuyAPIs/open-data-set", {"published": g, "change": how, "right_check_digit": check_digit(s[:-1])}, "", x["pub"] or "")
@family("real_retail_barcode_check_digit", "packs-labels", "noul", "arithmetic", "compute", CHECKQ, {"yes": "Yes, the check digit is right", "no": "No, the check digit is wrong"},
        "Barcodes exactly as they stand in USDA's branded foods file. The wrong ones were published like that; each is paired with a right one of the same length. The label is the rule in the question, computed by code.", ["usda-branded-foods"], numeric=True, balance=1.0, real=True, natural={"yes": .9983, "no": .0017}, decision="Reject a mistyped barcode before it enters the product file")
def _():
    good, bad = defaultdict(list), []
    for x in rows("select gtin,name,fdc_id,pub from {usda-branded-foods} where length(gtin) in (12,13,14) order by gtin"):
        g = x["gtin"]
        if not GTIN(g): continue
        if check_digit(g[:-1]) != int(g[-1]): bad.append(x)
        elif h("rg", g) % 40 == 0: good[len(g)].append(x)
    bad.sort(key=lambda x: h("rb", x["gtin"])); bad = bad[:1000]; take = [good[len(x["gtin"])].pop() for x in bad if good[len(x["gtin"])]]
    for x in bad + take: g = x["gtin"]; yield Cand("gtin:" + g[:7], "Product: %s\nBarcode: %s" % (clean(x["name"], 120), g), "yes" if check_digit(g[:-1]) == int(g[-1]) else "no", None, g, FDCU % x["fdc_id"], {"right_check_digit": check_digit(g[:-1])}, "", x["pub"])

PACKQ = "Do the net contents printed on this pack agree with each other, to within 4 percent? 1 oz = 28.35 g, 1 lb = 16 oz = 453.6 g, 1 fl oz = 29.57 mL, 1 quart = 2 pints = 32 fl oz = 946 mL, 1 gallon = 4 quarts."
PACKO = {"yes": "Yes, they state the same quantity", "no": "No, at least one figure does not fit the others"}
@family("real_net_contents_mismatch", "packs-labels", "noul", "arithmetic", "compute", PACKQ, PACKO, "Net contents exactly as they stand in USDA's branded foods file. The mismatches were published like that; whether the label or the record is wrong is not known. Each is paired with a pack whose figures agree. Mismatches by a whole factor, such as one bar against a box of six, and pounds followed by extra ounces are left out.", ["usda-branded-foods"], numeric=True, balance=1.0, real=True, natural={"yes": .9962, "no": .0038}, decision="Check the net quantity on a label before it goes to print")
def _():
    bad, good = [], []
    for x in rows("select gtin,name,pack,fdc_id,owner,pub from {usda-branded-foods} where pack like '%/%' order by gtin"):
        m = measures(x["pack"])
        if not m: continue
        s = spread(m) + 1; v = {u: g for _, u, g in m}
        if s < 1.02: good.append(x) if h("rn", x["gtin"]) % 30 == 0 else None
        elif s > 1.07:
            dots = measures(re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", x["pack"]))      # "1.644 g" with a dot for the thousands
            if dots and spread(dots) <= .07: continue
            if any(abs(s / k - 1) < .04 for k in range(2, 61)) or ("lb" in v and "oz" in v and len(v) > 2 and any(abs((v["lb"] + v["oz"]) / g - 1) < .04 for u, g in v.items() if u not in ("lb", "oz"))): continue
            bad.append(x)
    bad.sort(key=lambda x: h("rnb", x["gtin"])); bad = bad[:1500]; good.sort(key=lambda x: h("rng", x["gtin"]))
    for x in bad + good[:len(bad)]: m = measures(x["pack"]); yield Cand(x["owner"] or x["gtin"], "Product: %s\nNet contents: %s" % (clean(x["name"], 120), " / ".join(p.strip() for p in x["pack"].split("/"))), "no" if spread(m) > .07 else "yes", None, x["gtin"], FDCU % x["fdc_id"], {"in_grams_or_ml": [round(g, 1) for _, _, g in m]}, "", x["pub"])

ALG = {"milk": r"milk|dairy", "eggs": r"eggs?", "wheat": r"wheat", "soy": r"soy(?:beans?|bean)?", "peanuts": r"peanuts?", "tree nuts": r"(?:tree ?nuts?|almonds?|cashews?|walnuts?|pecans?|hazelnuts?|pistachios?|macadamias?|macadamia nuts?|coconuts?|brazil nuts?|pine nuts?)(?: ?\([^)]*\))?", "sesame": r"sesame(?: seeds?)?", "fish": r"fish(?: ?\([^)]*\))?|anchov(?:y|ies)|tuna|salmon|cod|tilapia|pollock", "shellfish": r"(?:crustacean )?shellfish(?: ?\([^)]*\))?|shrimp|crab|lobster"}
STM = re.compile(r"(?i)\b(?:allergens?:? ?|allergy information:? ?|allergen information:? ?)?contains\s*:\s*([^.:]{3,140})(?:\.|$)")
@family("allergen_statement_names", "packs-labels", "noul", "publisher_field", "classify", "US food labels end with a statement of the major allergens the product contains. Going by the ingredients, does the maker's statement on this product, left out here, name the allergen asked about?", {"yes": "Yes, the statement names it", "no": "No, the statement does not name it"},
        "The 'Contains:' statement that the maker printed after the ingredients, as recorded in USDA's branded foods file. The statement is cut from the text shown. Statements with anything but plain allergen names are left out. At most 40 products of one brand are used, and nobody is asked about tree nuts where coconut is an ingredient. For each allergen, half of the items are 'yes'.", ["usda-branded-foods"], balance=1.0, natural={"no": .762, "yes": .238}, decision="Check the allergen statement of a food label against its ingredients")
def _():
    Y, N, seen = defaultdict(list), defaultdict(list), Counter()
    for x in rows("select gtin,name,owner,brand,ing,fdc_id,pub from {usda-branded-foods} where ing ilike '%contains%:%' order by hash(gtin)"):
        ms = list(STM.finditer(x["ing"]))
        if len(ms) != 1: continue
        m = ms[0]; tok = [t.strip(" *") for t in re.split(r",|&|\band\b|;", re.sub(r"(?i) ingredients?$", "", m.group(1)).lower()) if t.strip(" *")]; hit = {a for t in tok for a, p in ALG.items() if re.fullmatch(p, t)}
        if not hit or any(not any(re.fullmatch(p, t) for p in ALG.values()) for t in tok): continue
        rest = (x["ing"][:m.start()] + " " + x["ing"][m.end():]).strip()
        if len(rest) < 60 or re.search(r"(?i)\bcontains?\b(?! (?:less|2|one or|\d))|allerg|may contain|facility|equipment", rest): continue
        b = (x["brand"] or x["owner"] or x["gtin"]).lower(); seen[b] += 1; rest = re.sub(r"(?i)^\s*ingredients\s*:\s*", "", rest.replace("_x000D_", " "))
        if seen[b] > 40: continue          # a few large brands print most of these statements
        for a in ALG:
            if a != "tree nuts" or "coconut" not in rest.lower() + m.group().lower(): (Y if a in hit else N)[a].append((x, rest, m.group().strip()))      # some makers count coconut as a tree nut, others do not
    for a in ALG:
        n = min(len(Y[a]), len(N[a]))
        for l, L in (("yes", Y[a]), ("no", N[a])):
            for x, rest, st in sorted(L, key=lambda z: h("alg", a, z[0]["gtin"]))[:n]: yield Cand((x["brand"] or x["owner"] or x["gtin"]).lower(), "Product: %s\nIngredients: %s\nAllergen asked about: %s" % (clean(x["name"], 120), clean(rest, 1500), a), l, None, x["gtin"], FDCU % x["fdc_id"], {"statement": st, "barcode": x["gtin"]}, "", x["pub"])

# ------------------------------------------------------------------ prices and offers
SHOP = {"PARKNSHOP": "ParknShop", "WELLCOME": "Wellcome", "JASONS": "Jasons", "AEON": "Aeon", "WATSONS": "Watsons", "MANNINGS": "Mannings", "LUNGFUNG": "Lung Fung", "DCHFOOD": "DCH Food Mart", "SASA": "Sasa", "MARKETPLACE": "Market Place"}
HKH = "https://data.gov.hk/en-data/dataset/cc-pricewatch-pricewatch"
def offers(t, p):
    """The offer text -> [(number of units, price in cents for them), ...] beside the single price; None when any part is not understood."""
    out = [(1, p)]
    for a in re.split(r"\s*/\s*", t.strip()) if t.strip() else []:
        if m := re.fullmatch(r"(?i)(?:buy )?(\d+)(?: item\(s\))? (?:at|for) \$([\d.]+)", a): out.append((int(m[1]), round(float(m[2]) * 100)))
        elif m := re.fullmatch(r"(?i)buy (\d+)(?: item\(s\))? (?:to )?save \$([\d.]+)", a): out.append((int(m[1]), int(m[1]) * p - round(float(m[2]) * 100)))
        elif m := re.fullmatch(r"(?i)buy (\d+)(?: item\(s\))? get (\d+)(?: item\(s\))? free", a): out.append((int(m[1]) + int(m[2]), int(m[1]) * p))
        elif re.fullmatch(r"(?i)(?:buy )?2nd (?:item )?(?:at half price|for 50% off)", a): out.append((2, round(1.5 * p)))
        else: return
    return None if any(k < 1 or c <= 0 or c > k * p for k, c in out) else out
def cost(n, of):
    best = [0] + [10 ** 9] * n
    for i in range(1, n + 1): best[i] = min(best[i - k] + c for k, c in of if k <= i)
    return best[n]
@family("cheapest_shop_for_quantity", "prices-offers", "choice", "arithmetic", "compute", "The customer needs exactly the number of packs stated. In which shop do they cost least? An offer may be used as often as it fits, and packs outside an offer cost the single price.", {},
        "Computed by code from the prices and offers that the Hong Kong Consumer Council collected that day. The shops are shown as numbers and the offers in one wording, because some chains are nearly always the cheapest. Items with an offer that code cannot read, or with two shops within 1 percent of the lowest cost, are left out.", ["hk-online-price-watch"], numeric=True, decision="Choose where to buy a given quantity when shops run multi-buy offers")
def _():
    G = defaultdict(list)
    for x in rows("select * from {hk-online-price-watch} order by date,code,shop"): G[x["date"], x["code"]].append(x)
    for (d, code), L in G.items():
        P = {}
        for x in L:
            try: p = round(float(x["price"]) * 100)
            except ValueError: P = {}; break
            P[SHOP.get(x["shop"], x["shop"])] = (p, x["offer"] or "", offers(x["offer"] or "", p))
        if len(P) < 3 or any(v[2] is None for v in P.values()) or not any(v[1] for v in P.values()): continue
        D = {}
        for k in sorted(P): D.setdefault((P[k][0], tuple(sorted(P[k][2]))), k)      # two shops with the same price and offer could never be right: one is kept
        P = {k: P[k] for k in D.values()}
        if len(P) < 3 or not any(len(v[2]) > 1 for v in P.values()): continue
        r = rng("hk", code, json.dumps(P)); low = min(v[0] for v in P.values()); C = []; names = sorted(P); r.shuffle(names); no = {k: "Shop %d" % i for i, k in enumerate(names, 1)}
        say = lambda k: " or ".join("%d for $%.2f" % (m, c / 100) if r.random() < .5 else "buy %d, save $%.2f" % (m, (m * P[k][0] - c) / 100) for m, c in P[k][2][1:])
        for n in range(2, 10):
            c = sorted((cost(n, v[2]), k) for k, v in P.items())
            if c[1][0] > c[0][0] * 1.01: C.append((n, c, P[c[0][1]][0] > low))
        turn = [z for z in C if z[2]]; same = [z for z in C if not z[2]]; r.shuffle(turn); r.shuffle(same)
        for n, c, t in turn[:3] + (same[:1] if r.random() < .6 else []):
            o, l = lettered(r, no[c[0][1]], [no[k] for k in names if k != c[0][1]])
            yield Cand("hk:" + code, "Product: %s, %s\nPacks needed: %d\n%s" % (L[0]["brand"], clean(L[0]["name"], 100), n, "\n".join("%s: $%.2f each%s" % (no[k], P[k][0] / 100, "; offer: " + say(k) if len(P[k][2]) > 1 else "") for k in names)), l, o, "%s-%s-%d" % (code, d, n), HKH,
                       {"cost": {k: a / 100 for a, k in c}, "shops": {v: k for k, v in no.items()}, "lowest_single_price_wins": not t}, "", d)

@family("was_price_allowed", "prices-offers", "noul", "arithmetic", "compute", "The shop cuts the price on the date shown and wants to advertise it against a 'was' price. Is that 'was' price allowed? It may not be higher than the lowest price the shop charged in the 30 days before the cut.",
        {"yes": "Yes, it is not above the lowest price of those 30 days", "no": "No, the shop charged less within those 30 days"}, "The prices are what Malaysian price inspectors recorded in one shop, from the government's PriceCatcher data. Code picked the date of a real price cut and a 'was' price from the record, and computed the answer. The rule is that of the European Union's price indication directive, applied here as an exercise.", ["malaysia-pricecatcher"], numeric=True, balance=1.0, cap=14000, decision="Clear a price reduction claim before it is advertised")
def _():
    Q = """with t as (select *, lag(price) over w p1, count(*) over (partition by shop,item) n from {malaysia-pricecatcher} window w as (partition by shop,item order by date)), c as (select shop,item,date from t where price<p1 and n between 15 and 200 and date>='2026-08-05'),
        d as (select *, row_number() over (partition by shop,item order by hash(date)) k from c) select d.shop,d.item,d.date cut,any_value(p.name) as name,any_value(p.unit) unit,any_value(p.kind) kind,any_value(p.state) state,list(struct_pack(d:=p.date,p:=p.price) order by p.date) log
        from d join {malaysia-pricecatcher} p on p.shop=d.shop and p.item=d.item and p.date<=d.date and p.date>=d.date-60 where d.k<=3 group by all order by d.shop,d.item,d.date"""
    for x in rows(Q):
        cut, log = x["cut"], [(z["d"], round(z["p"], 2)) for z in x["log"]]; W = [p for d, p in log if 0 < (cut - d).days <= 30]; old = [p for d, p in log if (cut - d).days > 30]; r = rng("was", x["shop"], x["item"], cut)
        if len(W) < 4 or len(set(W)) < 2 or any((cut - d).days in (30, 31) for d, _ in log): continue
        lo, now = min(W), log[-1][1]
        if now >= lo and r.random() < .7: continue
        high = [p for p in W + old if p > lo]; was = lo if r.random() < .5 else r.choice([W[-1]] * 3 + high if W[-1] > lo else high)
        if was <= now: continue
        yield Cand("pc:%s" % x["shop"], "Product: %s, %s\nShop: %s, %s\nPrices on record, in ringgit:\n%s\nPrice cut on %s: from %.2f to %.2f\nPlanned claim: \"Was RM %.2f, now RM %.2f\"" % (x["name"], x["unit"], x["kind"], x["state"], "\n".join("%s: %.2f" % z for z in log[:-1]), cut, W[-1], now, was, now),
                   "yes" if was <= lo else "no", None, "%s-%s-%s" % (x["shop"], x["item"], cut), "https://data.gov.my/data-catalogue/pricecatcher", {"lowest_in_30_days": lo, "claimed": was, "cut": str(cut)}, "", str(cut))

REG = {2: "London", 3: "South East England", 4: "South West England", 5: "East Anglia", 6: "East Midlands", 7: "West Midlands", 8: "Yorkshire and the Humber", 9: "North West England", 10: "North of England", 11: "Wales", 12: "Scotland", 13: "Northern Ireland"}
KINDS = {1: "chain with 10 or more shops", 2: "shop or chain with fewer than 10 outlets", 3: "shop"}; MONTH = lambda m: "%s %s" % (MON[int(m[4:]) - 1], m[:4])
def quotes():
    """Quotes that can be followed from month to month: one line per item, shop and base price in every month."""
    return rows("""with q as (select *, count(*) over (partition by m,item,shop,region,kind,cell,base) n from {ons-price-quotes} where base>0) select item,shop,region,kind,cell,base,min(name) as name,list(struct_pack(m:=m,p:=price,f:=coalesce(flag,''),ok:=ok) order by m) log
        from q group by all having max(n)=1 and count(*)>=3 order by item,shop,region,kind,cell,base""")
def upto(x, i):
    f = {"S": "on sale or special offer", "R": "back from sale", "T": "temporarily out of stock", "M": "not sold in the shop", "C": "replaced by a similar product", "W": "pack size changed"}
    return "Item: %s\nWhere: %s, %s\nPrice in the base month: £%.2f\n%s" % (x["name"].strip().capitalize(), KINDS.get(int(x["kind"]), "shop"), REG.get(int(x["region"]), "catalogue or online, whole country"), x["base"], "\n".join("%s: %s%s" % (MONTH(z["m"]), "£%.2f" % z["p"] if z["p"] else "no price", ", " + f[z["f"]] if z["f"] in f else "") for z in x["log"][:i + 1]))
nextm = lambda a, b: (int(b[:4]) - int(a[:4])) * 12 + int(b[4:]) - int(a[4:]) == 1
@family("sale_still_on_next_month", "prices-offers", "noul", "later_record", "forecast", "Will the price collector still find this item on sale or special offer in the same shop next month?", {"yes": "Yes, still on sale or special offer", "no": "No, back to an ordinary price"},
        "The flag and the price that collectors for the UK's consumer price index recorded for the same item in the same shop one month later. Items that were then missing, replaced or out of stock are left out.", ["ons-price-quotes"], numeric=True, balance=1.0, cap=16000, decision="Buy now or wait: judge how long a competitor's promotion will run")
def _():
    for x in quotes():
        L = x["log"]
        for i in range(len(L) - 1):
            a, b = L[i], L[i + 1]
            if a["f"] != "S" or not a["p"] or b["f"] not in ("S", "R", "") or not b["p"] or b["ok"].upper() != "TRUE" or not nextm(a["m"], b["m"]) or h("sale", x["item"], x["shop"], a["m"]) % 3: continue
            yield Cand("ons:" + x["item"], upto(x, i), "yes" if b["f"] == "S" else "no", None, "%s-%s-%s" % (x["item"], x["shop"], b["m"]), ONS, {"next_month": b["m"], "flag": b["f"], "price": b["p"]}, "", "%s-%s" % (b["m"][:4], b["m"][4:]))
# ------------------------------------------------------------------ orders, returns and stock
UCI = "https://archive.ics.uci.edu/dataset/502/online+retail+ii"; LAST = "2011-12-09"
def ledger():
    """The wholesaler's product lines of known customers, and the credit notes ('C' invoices)."""
    return rows("select * replace(cast(qty as int) as qty) from {uci-online-retail} where customer<>'' and regexp_matches(code,'^[0-9][0-9][0-9][0-9][0-9][A-Za-z]?[A-Za-z]?$') and qty<>0 and price>0 and name<>'' order by time,invoice,code,qty,price,name,customer")
plus = lambda s, n: (day(s) + dt.timedelta(days=n)).isoformat()
@family("order_line_later_credited", "customers-returns", "noul", "later_record", "forecast", "Will this wholesale customer get a credit note for this product, a return or a cancellation, within 60 days of the order?", {"yes": "Yes, a credit note follows", "no": "No credit note follows"},
        "The credit notes in the wholesaler's own ledger: one for the same customer and product within 60 days after the order. The customer is a number in the source.", ["uci-online-retail"], numeric=True, balance=1.0, cap=14000, natural={"no": .976, "yes": .024}, decision="Pick the order lines to check before they leave the warehouse")
def _():
    L = list(ledger()); C = defaultdict(list); cust = defaultdict(list); item = defaultdict(list)
    for x in L:
        if x["qty"] < 0: C[x["customer"], x["code"]].append(x)
        cust[x["customer"]].append(x); item[x["code"]].append(x)
    for x in L:
        d = x["time"][:10]
        if x["qty"] < 0 or plus(d, 60) > LAST or d < "2010-03-01": continue
        c = [z for z in C[x["customer"], x["code"]] if x["time"] < z["time"] and z["time"][:10] <= plus(d, 60)]
        if not c and h("cr", x["invoice"], x["code"]) % 40: continue
        if any(z["qty"] > 0 and x["time"] < z["time"] < (c[0]["time"] if c else "") for z in cust[x["customer"]] if z["code"] == x["code"]): continue
        past = [z for z in cust[x["customer"]] if z["time"] < x["time"]]; same = [z for z in past if z["code"] == x["code"] and z["qty"] > 0]; it = [z for z in item[x["code"]] if z["time"][:10] < d]; sold = [z for z in it if z["qty"] > 0]; back = [z for z in it if z["qty"] < 0]
        inv = {z["invoice"] for z in past if z["qty"] > 0}; cn = {z["invoice"] for z in past if z["qty"] < 0}; qs = sorted(z["qty"] for z in sold)
        yield Cand("cust:" + x["customer"], "Order line of %s: %d x %s at £%.2f, total £%s\nCustomer: in %s, %d earlier orders, %d earlier credit notes%s\nThis customer and this product: %s\nThis product so far: %d order lines, %d credit lines%s" % (d, x["qty"], x["name"], x["price"], num(x["qty"] * x["price"], 2), x["country"], len(inv), len(cn), ", customer since " + past[0]["time"][:10] if past else "", "bought %d times before, last quantity %d" % (len(same), same[-1]["qty"]) if same else "first purchase", len(sold), len(back), ", usual quantity %d" % qs[len(qs) // 2] if qs else ""),
                   "yes" if c else "no", None, x["invoice"] + "-" + x["code"], UCI, {"credit_note": c[0]["invoice"] if c else None, "credit_date": c[0]["time"][:10] if c else None, "credited_quantity": -c[0]["qty"] if c else 0, "order": x["invoice"]}, "", c[0]["time"][:10] if c else plus(d, 60))

DELI = {"ok": "The delivery is exactly what was ordered.", "quantity": "One line has another quantity than ordered.", "item": "One line is another product than ordered.", "missing": "One ordered line was not delivered."}
@family("delivery_matches_order", "orders-stock", "choice", "injected_error", "verify", "Compare the delivery note with the order. What is wrong, if anything?", DELI, "Real orders from a wholesaler's ledger. Code writes the delivery note from the order in another sequence and layout. In half of the items it then changes one quantity, puts in another product that the wholesaler sells, or drops one line.", ["uci-online-retail"], numeric=True, cap=14000, balance=4.0, decision="Book in a delivery, or stop it at the goods-in desk")
def _():
    O = defaultdict(list); near = defaultdict(set)
    for x in ledger():
        if x["qty"] > 0 and h("dl", x["invoice"]) % 3 == 0: O[x["invoice"]].append(x)
        near[x["code"][:4]].add((x["code"], x["name"]))
    near = {k: sorted(v) for k, v in near.items()}
    for inv, L in O.items():
        L = list({z["code"]: z for z in L}.values()); r = rng("deliv", inv)
        if len(L) < 5: continue
        L = r.sample(L, min(len(L), r.randint(5, 11))); D = [[z["code"], z["name"], z["qty"]] for z in L]; r.shuffle(D); k = r.choice(["ok", "ok", "ok", "quantity", "item", "missing"]); e = {"error": k}; i = r.randrange(len(D))
        if k == "quantity":
            q = D[i][2]; n = r.choice([y for y in {q * 2, q // 2, q + 1, q - 1, q + 6, q - 6, q + 12, q * 10, q // 10} if y > 0 and y != q]); e.update(line=D[i][0], ordered=q, delivered=n); D[i][2] = n
        elif k == "item":
            c = [y for y in near[D[i][0][:4]] if y[0] not in {z["code"] for z in L} and y[1] != D[i][1]]
            if not c: continue
            y = r.choice(c); e.update(ordered=D[i][:2], delivered=list(y)); D[i][:2] = y
        elif k == "missing": e.update(line=D.pop(i)[:2])
        yield Cand("inv:" + inv, "ORDER %s, %s\n%s\n\nDELIVERY NOTE\n%s" % (inv, L[0]["time"][:10], "\n".join("%s  %s  x %d" % (z["code"], z["name"], z["qty"]) for z in L), "\n".join("%d pcs %s (%s)" % (q, n, c) for c, n, q in D)), k, None, inv, UCI, e, "", L[0]["time"][:10])

RETO = {"full": "Accept all of it.", "part": "Accept only a part: more is sent back than can still be returned.", "late": "Refuse: the invoice is more than 30 days old.", "not_bought": "Refuse: the product is not on that invoice."}
@family("return_request_decision", "customers-returns", "choice", "arithmetic", "compute", "The returns policy: goods may come back within 30 days after the invoice date, only against the invoice they were bought on, and never more than the quantity bought less what was already returned. What should happen with this request? If a request is late, it is refused whatever else is wrong.", RETO,
        "Invoices from a real wholesaler's ledger. Code writes the policy, earlier returns and the request, and computes the answer from them.", ["uci-online-retail"], numeric=True, cap=12000, balance=1.5, decision="Accept, cut or refuse a return")
def _():
    O = defaultdict(lambda: defaultdict(list))
    for x in ledger():
        if x["qty"] > 1: O[x["customer"]][x["invoice"]].append(x)
    for c, I in O.items():
        N = sorted(I, key=lambda i: I[i][0]["time"]); r = rng("ret", c)
        for a in r.sample(range(len(N)), min(len(N), 8)):
            two = N[a:a + 2]; T = [(i, list({z["code"]: z for z in I[i]}.values())) for i in two]
            if len(two) < 2 or min(len(t[1]) for t in T) < 2: continue
            T = [(i, r.sample(z, min(4, len(z)))) for i, z in T]; k = r.choice(list(RETO)); w = r.randrange(2); inv, Z = T[w]; z = r.choice(Z); d0 = day(z["time"]); other = [y for y in T[1 - w][1] if y["code"] not in {q["code"] for q in I[inv]}]; after = max(day(t[1][0]["time"]) for t in T)
            gap = r.randint(31, 45) if k == "late" else r.randint(12, 30); when = d0 + dt.timedelta(days=gap)
            if when < after or (k == "not_bought" and not other): continue
            prev = r.randint(1, max(1, z["qty"] // 2)) if r.random() < .65 else 0; left = z["qty"] - prev
            if k == "part" and left < 1: continue
            ask = left + r.randint(1, max(1, min(prev or z["qty"], z["qty"]))) if k == "part" else r.randint(1, max(1, left)); it = r.choice(other) if k == "not_bought" else z
            if k == "not_bought": ask = r.randint(1, it["qty"])
            ret = ["%s: %d x %s, against invoice %s" % ((d0 + dt.timedelta(days=r.randint(3, max(4, gap - 3)))).isoformat(), prev, z["name"], inv)] if prev else []
            yield Cand("cust:" + c, "%s\n\nAlready returned: %s\n\nRequest of %s: return %d x %s, against invoice %s" % ("\n".join("Invoice %s, %s\n%s" % (i, t[0]["time"][:10], "\n".join("  %d x %s" % (y["qty"], y["name"]) for y in t)) for i, t in T), "\n".join(ret) or "nothing", when, ask, it["name"], inv),
                       "late" if gap > 30 else "not_bought" if k == "not_bought" else "full" if ask <= left else "part", None, "%s-%s" % (c, inv), UCI, {"days_since_invoice": gap, "bought": 0 if k == "not_bought" else z["qty"], "returned_before": prev, "asked": ask}, "", str(when))

@family("fresh_item_runs_out_tomorrow", "orders-stock", "noul", "later_record", "forecast", "Will this fresh product be out of stock in this shop for 3 hours or more tomorrow, between 6:00 and 22:00?", {"yes": "Yes, out of stock for 3 hours or more", "no": "No, on the shelf all day or nearly"},
        "The hourly stock record of the next day, from the files of Dingdong, a grocery chain in China. Shops and products are numbers in the source, and sales are scaled by a factor that is not given.", ["dingdong-fresh-stock"], numeric=True, balance=1.0, cap=20000, decision="Order more of a fresh product for tomorrow, or not")
def _():
    X = defaultdict(list)
    for x in rows("select * from {dingdong-fresh-stock} order by store,product,dt"): X[x["store"], x["product"]].append(x)
    for (st, p), L in X.items():
        r = rng("fresh", st, p)
        for i in r.sample(range(13, len(L) - 1), 4):
            W, y = L[i - 13:i + 1], L[i + 1]
            if (day(y["dt"]) - day(W[0]["dt"])).days != 14: continue
            line = lambda z: "%s %s: sold %s, %s%s" % (day(z["dt"]).strftime("%a"), z["dt"], num(z["sold"], 1), "out of stock %d of 16 hours, first at %d:00" % (z["out_hours"], z["first_out"] + 5) if z["out_hours"] else "in stock all day", ", price cut by %d%%" % round(100 - 100 * z["discount"]) if z["discount"] < .985 else "")
            yield Cand("shop:%d" % st, "Shop %d, fresh product %d\nLast 14 days (sales in scaled units):\n%s\nTomorrow: %s, %s%s" % (st, p, "\n".join(map(line, W)), day(y["dt"]).strftime("%A"), y["dt"], ", weekend or public holiday" if y["holiday"] else ""),
                       "yes" if y["out_hours"] >= 3 else "no", None, "%d-%d-%s" % (st, p, y["dt"]), FRN, {"hours_out_of_stock": y["out_hours"]}, "", y["dt"])
FUEL = {"Gazole": "diesel (B7)", "SP95": "petrol SP95 (E5)", "SP98": "petrol SP98 (E5)", "E10": "petrol SP95-E10", "E85": "E85", "GPLc": "LPG"}; FRU = "https://www.prix-carburants.gouv.fr/rubrique/opendata/"
def outages():
    """{station: (facts, {fuel: [(start, end or None), ...]})}, temporary stock-outs only."""
    X = {}
    for x in rows("select * from {french-fuel-prices} order by station,year"):
        s, F = X.setdefault(x["station"], (x, {})); L = F.setdefault(x["fuel"], {})
        for a, b, t in json.loads(x["outages"]):
            if t == "temporaire" and a >= "2024-12-01": L[a] = b or None
    return {k: (s, {f: sorted((dt.datetime.fromisoformat(a), dt.datetime.fromisoformat(b) if b else None) for a, b in L.items()) for f, L in F.items()}) for k, (s, F) in X.items()}
place = lambda s: "%s (department %s), %s%s" % (s["town"].title(), s["dept"], "on a motorway" if s["road"] == "A" else "off the motorway", ", pumps open day and night" if s["auto"] else "")
def span(a, b): v = (b - a).total_seconds() / 3600; return "%d hours" % round(v) if v < 48 else "%.1f days" % (v / 24)
T0 = lambda t: t.strftime("%Y-%m-%d %H:%M")
@family("fuel_runs_out_next_week", "orders-stock", "noul", "later_record", "forecast", "Will this filling station run out of this fuel again within the next 7 days?", {"yes": "Yes, a new stock-out starts within 7 days", "no": "No new stock-out within 7 days"},
        "The stock-outs that French filling stations must report to the government's fuel price site, with the time each one starts. Only stations that ran out at least once in the last 60 days are asked about.", ["french-fuel-prices"], numeric=True, balance=1.0, cap=20000, decision="Send the tanker earlier to a station that is likely to run dry")
def _():
    for st, (s, F) in outages().items():
        for f, L in F.items():
            if f not in FUEL or not any(z[1] for z in L): continue
            r = rng("dry", st, f)
            for _ in range(12):
                d = dt.datetime(2025, 3, 1, 8) + dt.timedelta(days=r.randrange(0, 659)); W = [z for z in L if z[1] and d - dt.timedelta(days=60) <= z[0] < d]; nx = [z for z in L if d <= z[0] <= d + dt.timedelta(days=7)]
                if not W or any(z[0] <= d and (z[1] is None or z[1] >= d) for z in L): continue
                oth = sorted({FUEL[g] for g, M in F.items() if g != f and g in FUEL and any(z[0] <= d and (z[1] is None or z[1] >= d) and (d - z[0]).days < 30 for z in M)}); sold = sorted(FUEL[g] for g in F if g in FUEL)
                yield Cand("station:" + st, "Station: %s\nSells: %s\nFuel: %s\nNow: %s, %s\nStock-outs of this fuel in the last 60 days: %d\n%s\nOther fuels out of stock now: %s" % (place(s), ", ".join(sold), FUEL[f], d.strftime("%A"), T0(d), len(W), "\n".join("%s, for %s" % (T0(a), span(a, b)) for a, b in W[-8:]), ", ".join(oth) or "none"),
                           "yes" if nx else "no", None, "%s-%s-%s" % (st, f, d.date()), FRU, {"next_stock_out": T0(nx[0][0]) if nx else None}, "", (nx[0][0] if nx else d + dt.timedelta(days=7)).date().isoformat())
LEN = {"0": "Under 12 hours", "1": "12 to 24 hours", "2": "1 to 3 days", "3": "More than 3 days"}
@family("fuel_stock_out_length", "orders-stock", "score", "later_record", "forecast", "This filling station has just run out of this fuel. How long will it take until the fuel is back?", LEN,
        "The time between start and end of the stock-out, as the station reported them to the French government's fuel price site.", ["french-fuel-prices"], numeric=True, cap=20000, balance=1.3, decision="Tell customers when a sold-out product will be back")
def _():
    for st, (s, F) in outages().items():
        for f, L in F.items():
            L = [z for z in L if z[1] and z[1] > z[0]]
            if f not in FUEL or len(L) < 2: continue
            r = rng("len", st, f)
            for i in r.sample(range(1, len(L)), min(3, len(L) - 1)):
                a, b = L[i]; v = (b - a).total_seconds() / 3600; W = [z for z in L[:i] if z[1] <= a and (a - z[0]).days < 180]; oth = sorted({FUEL[g] for g, M in F.items() if g != f and g in FUEL and any(z[0] <= a and (z[1] is None or z[1] > a) and (a - z[0]).days < 30 for z in M)})
                if not W: continue
                yield Cand("station:" + st, "Station: %s\nFuel: %s\nOut of stock since: %s, %s\nEarlier stock-outs of this fuel:\n%s\nOther fuels out of stock now: %s" % (place(s), FUEL[f], a.strftime("%A"), T0(a), "\n".join("%s %s, for %s" % (p.strftime("%a"), T0(p), span(p, q)) for p, q in W[-8:]), ", ".join(oth) or "none"),
                           "0" if v < 12 else "1" if v < 24 else "2" if v < 72 else "3", None, "%s-%s-%s" % (st, f, a.date()), FRU, {"back": T0(b), "hours": round(v, 1)}, "", b.date().isoformat())

# ------------------------------------------------------------------ shops, inspections and complaints
SNAPU = "https://www.fns.usda.gov/snap/retailer/historical-data"
@family("retailer_gone_in_three_years", "customers-returns", "noul", "later_record", "forecast", "Will this shop have left the food benefits programme (SNAP) within three years? Shops leave when they close, change owner or lose the authorisation.", {"yes": "Yes, it leaves within three years", "no": "No, it is still authorised after three years"},
        "The end date in the retailer file of the US Food and Nutrition Service. The history at the address was built by code from the same file, with nothing later than the date shown.", ["fns-snap-retailers"], numeric=True, balance=1.0, cap=20000, decision="Judge how long a small shop is likely to last before giving it credit")
def _():
    A, Z = defaultdict(list), defaultdict(list)
    for x in rows("select * replace(coalesce(cast(start as varchar),'') as start, coalesce(cast(\"end\" as varchar),'') as \"end\") from {fns-snap-retailers} where start is not null order by start,id"): A[x["place"]].append(x); Z[x["zip"]].append(x)
    for p, L in A.items():
        for x in L:
            r = rng("gone", x["id"])
            if r.random() > .16 or x["type"] in ("Unknown", "Delivery Route", "Wholesaler", "Military Commissary"): continue
            Y = [y for y in range(2008, 2023) if x["start"] <= "%d-06-30" % y and (not x["end"] or x["end"] > "%d-12-31" % y)]
            if not Y: continue
            y = r.choice(Y); now, then = "%d-12-31" % y, "%d-12-31" % (y + 3); old = [z for z in L if z is not x and z["start"] <= now and z["end"] and z["end"] <= now]; live = [z for z in Z[x["zip"]] if z["start"] <= now and (not z["end"] or z["end"] > now)]; lost = sum(1 for z in Z[x["zip"]] if z["end"] and "%d-12-31" % (y - 1) < z["end"] <= now)
            yield Cand("place:" + p, "Date: %s\nShop: %s\nType: %s\nPlace: %s, %s\nAuthorised since: %s\nEarlier shops at the same address: %s\nAuthorised shops in this postal code: %d, of which %d of this type\nShops there that left the programme this year: %d" % (now, x["name"], x["type"], x["city"].title(), x["state"], x["start"], "; ".join("%s to %s" % (z["start"][:7], z["end"][:7]) for z in old[-4:]) or "none on file", len(live), sum(z["type"] == x["type"] for z in live), lost),
                       "yes" if x["end"] and x["end"] <= then else "no", None, "%s-%d" % (x["id"], y), SNAPU, {"end_date": x["end"] or None}, "", x["end"] if x["end"] and x["end"] <= then else then)
