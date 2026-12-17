"""Download openFDA FAERS reports whose drug indication mentions leukemia/leukaemia.
Saves one gzipped JSON-lines file (one report per line) per year in data/faers_leukemia/."""
import gzip, json, os, sys, time, urllib.request, urllib.error, calendar
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "faers_leukemia")
os.makedirs(OUT, exist_ok=True)
BASE = "https://api.fda.gov/drug/event.json"
IND = "patient.drug.drugindication:(leukemia+leukaemia)"

def get(url):
    for a in range(6):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404: return {"results": [], "meta": {"results": {"total": 0}}}
            time.sleep(5 * (a + 1))
        except Exception:
            time.sleep(5 * (a + 1))
    raise RuntimeError(url)

def fetch(lo, hi):
    rng = f"receivedate:[{lo}+TO+{hi}]"
    skip, rows = 0, []
    while True:
        d = get(f"{BASE}?search={IND}+AND+{rng}&limit=100&skip={skip}")
        res = d.get("results", [])
        total = d["meta"]["results"]["total"] if "meta" in d else 0
        rows += res
        skip += 100
        if not res or skip >= total: break
        if skip > 25000: raise RuntimeError(f"too many in {lo}-{hi}")
        time.sleep(0.27)
    return rows

for year in range(2004, 2027):
    path = os.path.join(OUT, f"faers_leukemia_{year}.jsonl.gz")
    if os.path.exists(path): continue
    n = 0
    with gzip.open(path + ".tmp", "wt") as f:
        for m in range(1, 13):
            last = calendar.monthrange(year, m)[1]
            rows = fetch(f"{year}{m:02d}01", f"{year}{m:02d}{last}")
            for r in rows: f.write(json.dumps(r) + "\n")
            n += len(rows)
    os.rename(path + ".tmp", path)
    print(year, n, flush=True)
print("done")
