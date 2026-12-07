"""Fetch the research panel for the option scout's probability model (run 2026-12-07).

Runs on the GitHub runner (the only place with FMP access). Writes, per symbol,
data/scout/bars/<SYM>.csv.gz (date, close, adj) from 2008, and data/scout/earnings.json
{SYM: [past report dates]}. Read-only research input: touches no ledger, report or account.

Universe: S&P 100 + Nasdaq-100 as of end-2018 (backtest.py; no hindsight for 2019-2026, the
test years), plus liquid ETFs and a set of high-volatility names so the pooled shape is not
only mega-caps.
"""
from __future__ import annotations

import csv
import gzip
import io
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

from backtest import NDX100_2018, SP100_2018

FMP = "https://financialmodelingprep.com/stable"
OUT = Path("data/scout")
ETFS = ["SPY", "QQQ", "IWM", "DIA", "XLE", "XLF", "XLK", "XLV", "XLU", "SMH", "XBI", "GLD", "SLV",
        "TLT", "EEM", "KRE", "XOP", "ARKK", "HYG", "FXI"]
HIGH_VOL = ["AMD", "SQ", "SHOP", "ROKU", "ENPH", "MRNA", "PLTR", "SNAP", "UBER", "DKNG", "RIVN",
            "COIN", "CRWD", "NET", "DDOG", "SNOW", "ZS", "MDB", "TTD", "ETSY", "PINS", "SE",
            "AFRM", "U", "LULU", "CMG", "DECK", "FSLR", "CCL", "NCLH", "RCL", "APA", "DVN",
            "FCX", "X", "CLF", "AA", "MARA", "RIOT", "HOOD", "SOFI", "LCID", "NIO", "BABA",
            "SMCI", "ANET", "MPWR", "ON", "CELH", "TWLO"]
SYMBOLS = sorted(set(SP100_2018) | set(NDX100_2018) | set(ETFS) | set(HIGH_VOL))


def get(url: str, tries: int = 5):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url), timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(3 * (i + 1))
                continue
            print("HTTP", e.code, url.split("apikey")[0])
            return []
        except Exception as e:  # noqa: BLE001
            if i < tries - 1:
                time.sleep(3 * (i + 1))
                continue
            print("ERR", e, url.split("apikey")[0])
            return []
    return []


def paged(endpoint: str, sym: str, key: str, start: date) -> list[dict]:
    rows: dict[str, dict] = {}
    end = date.today()
    for _ in range(8):
        q = urllib.parse.quote(sym)
        js = get(f"{FMP}/{endpoint}?symbol={q}&from={start}&to={end}&apikey={key}")
        if not isinstance(js, list) or not js:
            break
        for r in js:
            rows[r["date"]] = r
        oldest = min(r["date"] for r in js)
        if len(js) < 4000 or date.fromisoformat(oldest) <= start:
            break
        end = date.fromisoformat(oldest) - timedelta(days=1)
        time.sleep(0.2)
    return [rows[d] for d in sorted(rows)]


def main() -> None:
    key = os.environ.get("FMP_API_KEY", "")
    if not key:
        raise SystemExit("FMP_API_KEY missing")
    (OUT / "bars").mkdir(parents=True, exist_ok=True)
    earn: dict[str, list[str]] = {}
    log = []
    start = date(2008, 1, 1)
    for sym in SYMBOLS:
        full = paged("historical-price-eod/full", sym, key, start)
        if len(full) < 600:
            log.append(f"{sym}: skipped ({len(full)} rows)")
            print(log[-1], flush=True)
            continue
        adj = {r["date"]: r.get("adjClose") for r in
               paged("historical-price-eod/dividend-adjusted", sym, key, start)}
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["date", "close", "adj"])
        for r in full:
            a = adj.get(r["date"]) or r["close"]
            w.writerow([r["date"], r["close"], round(float(a), 4)])
        with gzip.open(OUT / "bars" / f"{sym}.csv.gz", "wt") as f:
            f.write(buf.getvalue())
        if sym not in ETFS:
            e = get(f"{FMP}/earnings?symbol={urllib.parse.quote(sym)}&limit=100&apikey={key}")
            ds = sorted({r["date"][:10] for r in e if isinstance(r, dict) and r.get("date")
                         and r["date"][:10] <= date.today().isoformat()
                         and (r.get("epsActual") is not None or r.get("revenueActual") is not None)})
            earn[sym] = ds
        log.append(f"{sym}: {len(full)} rows {full[0]['date']}..{full[-1]['date']}, adj {len(adj)}, "
                   f"earnings {len(earn.get(sym, []))}")
        print(log[-1], flush=True)
        time.sleep(0.2)
    (OUT / "earnings.json").write_text(json.dumps(earn, indent=0))
    (OUT / "_fetch_log.txt").write_text("\n".join(log) + "\n")


if __name__ == "__main__":
    main()
