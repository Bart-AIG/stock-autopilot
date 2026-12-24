# Stocks-in-play day-trading test — run 2026-12-24 05:11Z

151 names with 5-minute data, 495 sessions (2024-12-26 → 2026-12-23). Returns are for the day-trading sleeve itself (1x, cash, flat every night).

QQQ buy & hold over the same sessions: 14.2%/yr, max DD -23%.

| Version | CAGR | Max DD | Sharpe | 1st year | 2nd year | Trades/day | Win % | Avg R | Avg trade | Exit mix |
|---|---|---|---|---|---|---|---|---|---|---|
| Published (top 20, long/short, 0.1 ATR stop active at once, exit at close, ideal fills) | -2.8% | -7% | -0.73 | 1.5% | -7.1% | 16.0 | 18% | +0.11 | -1.4 bp | stop 81%, time 19% |
| Published rules, long-only, ideal fills | 0.6% | -3% | 0.22 | 1.6% | -0.5% | 8.0 | 19% | +0.15 | +0.6 bp | stop 80%, time 20% |
| Realistic plain: top 10, long-only, 0.1 ATR stop from next fire, exit 15:50 | 0.1% | -6% | 0.04 | 1.9% | -1.9% | 4.1 | 20% | +0.09 | +0.1 bp | stop 52%, stop (before protected) 27%, time 21% |
| DYNAMIC: top 10, long-only, plan set at entry + 15-min monitoring | -1.7% | -6% | -0.54 | -0.3% | -3.1% | 4.1 | 37% | +0.04 | -1.6 bp | market turned 35%, stop 32%, stop (before protected) 17%, target 10%, lost VWAP 4%, time 1% |
| DYNAMIC, long/short (reference - cannot short) | -4.3% | -9% | -0.96 | -0.3% | -8.3% | 8.1 | 38% | +0.05 | -2.1 bp | market turned 38%, stop 30%, stop (before protected) 17%, target 11%, lost VWAP 3%, time 1% |
| DYNAMIC, top 5 | -5.5% | -13% | -1.44 | -4.2% | -6.8% | 2.0 | 35% | -0.02 | -5.5 bp | market turned 36%, stop 33%, stop (before protected) 17%, target 9%, lost VWAP 4%, time 1% |
| DYNAMIC, RVOL >= 2 | -2.6% | -7% | -0.91 | -2.6% | -2.7% | 3.4 | 35% | +0.00 | -3.1 bp | market turned 35%, stop 32%, stop (before protected) 18%, target 10%, lost VWAP 4%, time 1% |
| DYNAMIC, RVOL >= 3 | -1.6% | -6% | -0.64 | -1.3% | -1.8% | 2.4 | 36% | +0.01 | -2.7 bp | market turned 36%, stop 31%, stop (before protected) 18%, target 10%, lost VWAP 4%, time 1% |
| DYNAMIC without the VWAP exit | -1.3% | -6% | -0.40 | -0.1% | -2.5% | 4.1 | 37% | +0.05 | -1.2 bp | market turned 37%, stop 33%, stop (before protected) 17%, target 11%, time 1% |
| DYNAMIC without the market (QQQ) exit | -0.8% | -5% | -0.21 | -0.6% | -1.1% | 4.1 | 30% | +0.06 | -0.8 bp | stop 55%, stop (before protected) 17%, target 15%, lost VWAP 10%, time 3% |
| DYNAMIC, routine every 30 min | -1.9% | -7% | -0.48 | -0.5% | -3.6% | 4.1 | 38% | +0.04 | -1.8 bp | stop 28%, market turned 26%, stop (before protected) 24%, target 14%, lost VWAP 6%, time 2% |

## Data log

- AAL: 5min not served
- ADSK: 5min not served
- MRK: 5min not served
