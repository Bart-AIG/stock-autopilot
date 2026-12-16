"""Fetch the raw inputs for analyst_target.py (run on the GitHub runner; the sandbox
cannot reach FMP or FRED).

For each symbol it saves data/targets/<SYM>.json with the FMP /stable pieces an
equity analyst works from: profile (price, beta, shares), 10 years of annual
ratios and key metrics (P/E, EV/EBITDA, P/FCF, EV), annual income and cash-flow
statements, the latest balance sheet, consensus annual estimates (EPS / revenue /
EBITDA, low / avg / high) and the Street price-target summary. FRED's 10-year
Treasury yield goes to data/targets/DGS10.csv (fetched with curl in the workflow).

Read-only research input. It never touches the ledger, the reports or an account.

    python target_fetch.py            # the default list below
    python target_fetch.py MSFT LLY   # named symbols only
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = "https://financialmodelingprep.com/stable"
OUT = Path("data/targets")

# Ryan's three lists (2026-12-07): the Nov 30 $50k growth proposal, the
# Quality @ 200-day list (Dec 4) and the re-buy watch.
GROWTH_50K = ["MSFT", "GOOGL", "AMZN", "NOW", "TSM", "NVDA", "AVGO", "CDNS", "ANET", "ETN",
              "APH", "GE", "GEV", "LLY", "ISRG", "ARGX", "VRTX", "MA", "MELI", "NU"]
QUALITY_200D = ["META", "WES", "B", "MU", "AFRM", "IAG", "PAC", "MSFT", "APP", "NEM",
                "MPWR", "AEM", "ADI", "AM", "CSCO", "ISRG"]
REBUY = ["COHR"]
DEFAULT = list(dict.fromkeys(GROWTH_50K + QUALITY_200D + REBUY))

CALLS = {
    "profile": "profile?symbol={s}",
    "ratios": "ratios?symbol={s}&period=annual&limit=10",
    "key_metrics": "key-metrics?symbol={s}&period=annual&limit=10",
    "ratios_ttm": "ratios-ttm?symbol={s}",
    "key_metrics_ttm": "key-metrics-ttm?symbol={s}",
    "income": "income-statement?symbol={s}&period=annual&limit=10",
    "cash_flow": "cash-flow-statement?symbol={s}&period=annual&limit=10",
    "balance": "balance-sheet-statement?symbol={s}&period=annual&limit=1",
    "estimates": "analyst-estimates?symbol={s}&period=annual&limit=10",
    "pt_consensus": "price-target-consensus?symbol={s}",
    "pt_summary": "price-target-summary?symbol={s}",
}


def get(path: str, key: str, tries: int = 3):
    url = f"{BASE}/{path}{'&' if '?' in path else '?'}apikey={key}"
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i < tries - 1:
                time.sleep(3 * (i + 1))
                continue
            return {"_error": f"HTTP {e.code}"}
        except (urllib.error.URLError, ValueError, TimeoutError) as e:
            if i < tries - 1:
                time.sleep(3)
                continue
            return {"_error": str(e)[:120]}
    return None


def main(symbols: list[str]) -> int:
    key = os.environ.get("FMP_API_KEY")
    if not key:
        print("FMP_API_KEY missing")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    ok = 0
    for s in symbols:
        rec = {"symbol": s, "fetched_utc": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())}
        for name, path in CALLS.items():
            rec[name] = get(path.format(s=s), key)
            time.sleep(0.25)
        good = isinstance(rec["profile"], list) and rec["profile"]
        (OUT / f"{s}.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        est = rec["estimates"] if isinstance(rec["estimates"], list) else []
        print(f"{s:6} profile={'ok' if good else 'MISSING'} ratios={len(rec['ratios'] or [])} "
              f"estimates={len(est)}")
        ok += bool(good)
    print(f"{ok}/{len(symbols)} symbols with a profile")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or DEFAULT))
