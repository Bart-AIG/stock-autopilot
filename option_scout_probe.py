"""One-off probe (2026-12-07): can the GitHub runner read free option chains and a broad universe?
Prints sizes and field names only. Delete after the probe (re-run 2)."""
import json, os, time, urllib.request, urllib.error

def get(url, hdr=None):
    req = urllib.request.Request(url, headers=hdr or {"User-Agent": "curl/8.5.0", "Accept": "*/*"})
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            b = r.read()
            return r.status, b, time.time() - t
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:300], time.time() - t
    except Exception as e:
        return None, str(e).encode(), time.time() - t

for sym in ["SPY", "AAPL", "_SPX", "MU", "CRWV"]:
    st, b, dt = get(f"https://cdn.cboe.com/api/global/delayed_quotes/options/{sym}.json")
    print("CBOE", sym, st, len(b), f"{dt:.1f}s")
    if st == 200:
        js = json.loads(b)
        d = js.get("data", {})
        opts = d.get("options", [])
        print("  keys", list(js.keys()), "data keys", [k for k in d.keys() if k != "options"])
        print("  n options", len(opts), "timestamp", js.get("timestamp"))
        if opts:
            print("  sample", json.dumps(opts[len(opts)//2])[:600])
        print("  underlying", {k: d.get(k) for k in ("current_price", "close", "iv30", "iv30_change", "prev_day_close")})

key = os.environ.get("FMP_API_KEY", "")
for path in ["company-screener?marketCapMoreThan=5000000000&isActivelyTrading=true&isEtf=false&limit=2000",
             "earnings-calendar?from=2026-12-07&to=2027-01-15"]:
    st, b, dt = get(f"https://financialmodelingprep.com/stable/{path}&apikey={key}")
    print("FMP", path.split("?")[0], st, len(b), f"{dt:.1f}s", b[:300] if st != 200 else "")
    if st == 200:
        js = json.loads(b)
        print("  rows", len(js), json.dumps(js[0])[:400] if js else "")
