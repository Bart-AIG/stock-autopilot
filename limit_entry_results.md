# Limit-entry backtest — run 2026-12-24 03:12Z

Period 2019-01-02 → 2026-12-23 (8.0 yrs). SWING_Q = QQQ signals at 2x; SWING_M = monthly top-10 at 1x; MIX = 70/30, monthly rebalance (live split). 1 bp per side. Self-check passed: with the limit off, the code reproduces the tested sleeve exactly.

**QQQ buy-and-hold:** 21.1%/yr, max DD -35.1%.


## Optimistic fills (limit fills if the low touches it)

| Variant | MIX CAGR / max DD | MIX 2019–22 | MIX 2023–26 | SWING_Q CAGR / DD | SWING_M CAGR / DD |
|---|---|---|---|---|---|
| Baseline (buy at the close, as tested) | **32.5% / -22.9%** | 36.8% / -19% | 28.8% / -23% | 38.1% / -28% | 18.6% / -22% |
| RSI-trigger price | **32.2% / -23.7%** | 36.5% / -19% | 28.7% / -24% | 36.9% / -28% | 20.2% / -23% |
| RSI-trigger price -1% | **32.6% / -23.7%** | 37.6% / -19% | 28.3% / -24% | 37.6% / -28% | 20.0% / -22% |
| pct: 1% below prior close | **26.9% / -25.3%** | 29.0% / -25% | 25.3% / -25% | 31.9% / -35% | 14.0% / -26% |
| pct: 2% below prior close | **30.0% / -23.3%** | 31.6% / -21% | 28.9% / -23% | 35.3% / -30% | 16.8% / -25% |
| pct: 3% below prior close | **32.0% / -23.2%** | 36.7% / -18% | 27.9% / -23% | 37.1% / -28% | 19.1% / -23% |
| pct: 5% below prior close | **34.1% / -23.0%** | 39.2% / -18% | 29.7% / -23% | 39.6% / -28% | 20.3% / -21% |

## Pessimistic fills (the low must trade 0.1% through the limit)

| Variant | MIX CAGR / max DD | MIX 2019–22 | MIX 2023–26 | SWING_Q CAGR / DD | SWING_M CAGR / DD |
|---|---|---|---|---|---|
| RSI-trigger price | **31.3% / -24.3%** | 36.0% / -19% | 27.3% / -24% | 35.7% / -28% | 19.7% / -23% |
| RSI-trigger price -1% | **32.6% / -23.7%** | 37.5% / -19% | 28.3% / -24% | 37.6% / -28% | 19.8% / -22% |
| pct: 1% below prior close | **22.7% / -25.3%** | 25.2% / -25% | 20.8% / -25% | 27.6% / -35% | 10.4% / -27% |
| pct: 2% below prior close | **28.6% / -23.3%** | 30.3% / -21% | 27.3% / -23% | 34.2% / -30% | 14.8% / -25% |
| pct: 3% below prior close | **31.6% / -23.2%** | 36.2% / -18% | 27.6% / -23% | 37.1% / -28% | 17.9% / -24% |
| pct: 5% below prior close | **33.9% / -23.0%** | 39.0% / -18% | 29.5% / -23% | 39.6% / -28% | 19.8% / -22% |

## Fill detail (per position, extra return vs buying at the close that day)

| Variant | Fills | SWING_Q (QLD, 2x) | SWING_M (per name) |
|---|---|---|---|
| RSI-trigger price | opt. | 8/yr; 63% confirmed (-84 bp each) / 37% not (+116 bp each); net -11 bp per fill | 55/yr; 55% confirmed (-61 bp each) / 45% not (+114 bp each); net +18 bp per fill |
| RSI-trigger price -1% | opt. | 2/yr; 84% confirmed (-58 bp each) / 16% not (+233 bp each); net -12 bp per fill | 28/yr; 74% confirmed (-19 bp each) / 26% not (+172 bp each); net +30 bp per fill |
| pct: 1% below prior close | opt. | 27/yr; 44% confirmed (-134 bp each) / 56% not (+80 bp each); net -15 bp per fill | 391/yr; 37% confirmed (-111 bp each) / 63% not (+54 bp each); net -7 bp per fill |
| pct: 2% below prior close | opt. | 9/yr; 67% confirmed (-66 bp each) / 33% not (+70 bp each); net -21 bp per fill | 206/yr; 43% confirmed (-103 bp each) / 57% not (+70 bp each); net -5 bp per fill |
| pct: 3% below prior close | opt. | 3/yr; 65% confirmed (-78 bp each) / 35% not (+64 bp each); net -28 bp per fill | 115/yr; 45% confirmed (-99 bp each) / 55% not (+89 bp each); net +4 bp per fill |
| pct: 5% below prior close | opt. | 0/yr; 0% confirmed (+0 bp each) / 100% not (+300 bp each); net +300 bp per fill | 40/yr; 48% confirmed (-77 bp each) / 52% not (+131 bp each); net +32 bp per fill |
| RSI-trigger price | pess. | 7/yr; 66% confirmed (-94 bp each) / 34% not (+112 bp each); net -24 bp per fill | 51/yr; 57% confirmed (-63 bp each) / 43% not (+112 bp each); net +12 bp per fill |
| RSI-trigger price -1% | pess. | 2/yr; 84% confirmed (-58 bp each) / 16% not (+233 bp each); net -12 bp per fill | 27/yr; 75% confirmed (-22 bp each) / 25% not (+170 bp each); net +27 bp per fill |
| pct: 1% below prior close | pess. | 25/yr; 47% confirmed (-139 bp each) / 53% not (+66 bp each); net -29 bp per fill | 368/yr; 38% confirmed (-117 bp each) / 62% not (+49 bp each); net -14 bp per fill |
| pct: 2% below prior close | pess. | 8/yr; 65% confirmed (-84 bp each) / 35% not (+62 bp each); net -33 bp per fill | 194/yr; 44% confirmed (-111 bp each) / 56% not (+64 bp each); net -12 bp per fill |
| pct: 3% below prior close | pess. | 3/yr; 65% confirmed (-78 bp each) / 35% not (+64 bp each); net -28 bp per fill | 108/yr; 45% confirmed (-107 bp each) / 55% not (+85 bp each); net -3 bp per fill |
| pct: 5% below prior close | pess. | 0/yr; 0% confirmed (+0 bp each) / 100% not (+300 bp each); net +300 bp per fill | 37/yr; 46% confirmed (-93 bp each) / 54% not (+128 bp each); net +25 bp per fill |

*Confirmed* = the close kept the position (the gain is the entry below the close). *Not* = the close did not confirm, sold at the close the same day (incl. two fees). Signs are the extra return vs buying at the close.
