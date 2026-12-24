# Options-income sleeves — run 2026-12-24 03:06Z

## 1. DIY covered call ("run the QQQI strategy ourselves") — model vs the real funds

| Check | Real fund (CAGR / max DD) | Our model | QQQ same period |
|---|---|---|---|
| QYLD (real) vs model "ATM, 100% covered (QYLD-style)", 2016-07-05 → 2026-12-23 | 9.4% / -25% | 12.4% / -19% | 20.1% / -35% |
| QQQI (real) vs model "2% OTM + buy 6% OTM call (QQQI-style call spread)", 2024-01-31 → 2026-12-23 | 16.3% / -20% | 15.5% / -20% | 18.9% / -23% |

| Covered-call variant (CAGR / max DD) | 2007–2026 | 2008 crisis | 2019–2026 | 2022 | 2023–2026 |
|---|---|---|---|---|---|
| QQQ buy & hold | 19.6% / -35% | n/a | 21.1% / -35% | -33.5% / -35% | 27.5% / -23% |
| ATM, 100% covered (QYLD-style) | 12.3% / -19% | n/a | 13.1% / -19% | -15.9% / -19% | 17.6% / -15% |
| 2% OTM, 100% covered | 16.9% / -22% | n/a | 17.4% / -22% | -18.3% / -22% | 21.5% / -17% |
| 2% OTM + buy 6% OTM call (QQQI-style call spread) | 13.6% / -33% | n/a | 14.0% / -33% | -31.3% / -33% | 21.1% / -20% |
| 1% OTM + buy 5% OTM call | 12.2% / -33% | n/a | 12.9% / -33% | -31.9% / -33% | 20.5% / -19% |
| 2% OTM, 50% covered | 18.5% / -29% | n/a | 19.4% / -29% | -26.2% / -29% | 24.6% / -20% |

## 2. QuantGlide-style 0DTE credit spread — structural test on SPY (1960 sessions)

P&L in units of spread width; the credit is an assumption because no option prices are available. QuantGlide's own example: $0.45 credit on a 15-point spread = 3% of width.

| Short strike distance | Direction | Trades / yr | Win rate | Avg loss when breached (x width) | Max-loss days | Breakeven credit (% of width) |
|---|---|---|---|---|---|---|
| 1.5× expected move | with morning direction | 192 | 97.9% | 0.81 | 20 | 2.2% |
| 1.5× expected move | fade (reverse) | 192 | 98.4% | 0.77 | 16 | 1.7% |
| 2.0× expected move | with morning direction | 192 | 99.1% | 0.78 | 8 | 1.2% |
| 2.0× expected move | fade (reverse) | 192 | 99.5% | 0.91 | 7 | 1.0% |
| 2.5× expected move | with morning direction | 192 | 99.6% | 0.73 | 4 | 0.8% |
| 2.5× expected move | fade (reverse) | 192 | 99.6% | 0.60 | 2 | 0.7% |

**Sleeve returns (CAGR / max DD) at 10% and 30% of the sleeve at risk per trade:**

| Distance | Credit | 10% at risk | 30% at risk (QuantGlide sizing) |
|---|---|---|---|
| 1.5× | 2% | -4.3% / -59% | -21.2% / -97% |
| 1.5× | 3% | 13.7% / -39% | 31.9% / -85% |
| 1.5× | 5% | 62.2% / -23% | 280.4% / -59% |
| 2.0× | 2% | 14.4% / -17% | 43.5% / -48% |
| 2.0× | 3% | 36.2% / -16% | 141.6% / -46% |
| 2.0× | 5% | 95.0% / -14% | 603.9% / -41% |
| 2.5× | 2% | 22.6% / -14% | 80.8% / -42% |
| 2.5× | 3% | 46.1% / -11% | 204.9% / -34% |
| 2.5× | 5% | 109.5% / -10% | 792.0% / -30% |

## 3. Portfolios, 2019-01-02 → 2026-12-23, monthly rebalance

CORE = vol-targeted QQQ core; SWING-M = swing rules on the momentum picks (trading at the close; the earlier test lost ~25% of swing return trading at 15:50); CC = DIY QQQI (2% OTM + 6% OTM call bought); 0DTE = 2.0× distance, 3% credit, 10% at risk per trade.

| CORE / SWING-M / CC / 0DTE | CAGR | Max DD | Sharpe | Worst year | $3,340 becomes |
|---|---|---|---|---|---|
| QQQ buy & hold | 21.1% | -35.1% | 0.91 | -32.6% | $15,424 |
| 50 / 50 / 0 / 0 | 22.1% | -22.6% | 1.11 | -1.4% | $16,364 |
| 40 / 40 / 20 / 0 | 20.6% | -21.4% | 1.08 | -7.8% | $14,836 |
| 35 / 35 / 30 / 0 | 19.8% | -20.9% | 1.06 | -10.9% | $14,100 |
| 30 / 30 / 40 / 0 | 19.0% | -20.4% | 1.03 | -13.9% | $13,383 |
| 45 / 45 / 0 / 10 | 23.9% | -19.9% | 1.29 | 1.0% | $18,437 |
| 40 / 40 / 0 / 20 | 25.8% | -17.5% | 1.50 | 3.4% | $20,713 |
| 35 / 35 / 20 / 10 | 22.4% | -18.8% | 1.27 | -5.5% | $16,691 |
| 0 / 0 / 100 / 0 | 14.0% | -32.6% | 0.74 | -30.5% | $9,521 |
| 0 / 0 / 0 / 100 | 39.4% | -10.5% | 3.57 | 20.9% | $47,366 |

## Data log

- SPY 5min 2018-02-05..2018-02-11: None
- SPY 5min 2018-02-12..2018-02-18: None
- SPY 5min 2018-02-19..2018-02-25: None
- SPY 5min 2018-08-06..2018-08-12: None
- SPY 5min 2018-08-13..2018-08-19: None
- SPY 5min 2018-08-20..2018-08-26: None
- SPY 5min 2018-12-03..2018-12-09: None
- SPY 5min 2018-12-10..2018-12-16: None
- SPY 5min 2018-12-17..2018-12-23: None
- SPY 5min 2019-04-22..2019-04-28: None
- SPY 5min 2019-04-29..2019-05-05: None
- SPY 5min 2019-05-06..2019-05-12: None
- SPY 5min 2019-08-26..2019-09-01: None
- SPY 5min 2019-09-02..2019-09-08: None
- SPY 5min 2019-09-09..2019-09-15: None
- SPY 5min 2019-12-30..2020-01-05: None
- SPY 5min 2020-01-06..2020-01-12: None
- SPY 5min 2020-01-13..2020-01-19: None
- SPY 5min 2020-03-09..2020-03-15: None
- SPY 5min 2020-03-16..2020-03-22: None
