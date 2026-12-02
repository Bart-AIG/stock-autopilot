# SWING_M in 2x funds, and levering up only in an uptrend or after a bottom

Data through 2026-11-30. Re-run with `python3 swing_m_lev_test.py` (needs FMP_API_KEY). Ryan, live turns 2026-12-01.

**The sleeve:** SWING_M as it runs live: each month the top 10 of the 158-name no-hindsight pool by 12-month return, each trading RSI(2) / IBS above its own 200-day plus the turn of the month, 10% of the sleeve each. Only the vehicle changes between rows. Return a year / worst drawdown, net of costs.

**Vehicles:** 1x = the stock at 1 bp a side. 2x = a daily-reset 2x fund built from the stock, charged its fee and financing (1.3% + T-bills + 1.5% a year) and 5 / 15 / 30 bp a side to trade (measured full spreads 2026-11-13: NVDL 6 bp, TSLL 10, AMDL 22, LITX 41-51, COHX 70-110). Real = the most liquid real 2x fund on that stock trading >= $2M a day, at its own prices and measured-cost model, else the stock.

**Regimes (known at the close they are used):** UP = QQQ closed above its 200-day. AFTER A BOTTOM SIGNAL = the 60 sessions after the bottom watch first read >= 70% in a QQQ selloff, false signals included (held-out readings for finished selloffs, the live model for the open one).

## 1. The sleeve on its own

| Vehicle | 2019-26 | 2019-22 | 2023-26 | 2026 so far | Trades | Avg trade | Worst trade |
|---|---|---|---|---|---|---|---|
| 1x (live SWING_M) | 22.0% / -28% | 22.7% / -18% | 21.2% / -28% | 52.4% / -28% | 2798 | 0.56% | -35% |
| 2x always, 5 bp a side | 33.0% / -52% | 37.2% / -32% | 28.9% / -52% | 92.9% / -52% | 2798 | 0.92% | -65% |
| 2x always, 15 bp a side | 24.6% / -53% | 28.4% / -34% | 20.7% / -53% | 81.3% / -53% | 2798 | 0.72% | -65% |
| 2x always, 30 bp a side | 12.8% / -55% | 16.2% / -40% | 9.4% / -55% | 65.2% / -55% | 2798 | 0.41% | -65% |
| Real 2x fund where one trades, else 1x | 22.9% / -50% | 22.7% / -18% | 23.0% / -50% | 61.1% / -50% | 2798 | 0.62% | -65% |
| 2x only while QQQ is above its 200-day | 23.7% / -53% | 25.9% / -33% | 21.6% / -53% | 73.3% / -53% | 2996 | 0.62% | -65% |
| 2x only in the 60 sessions after a bottom signal | 29.4% / -39% | 27.9% / -24% | 30.9% / -39% | 128.2% / -39% | 2925 | 0.72% | -51% |
| 2x in either of those, else 1x | 23.1% / -55% | 26.6% / -35% | 19.6% / -55% | 70.4% / -55% | 2941 | 0.61% | -65% |

**Real funds only exist from 2022.** From 2022-08-01: 1x 22.1% / -28%; real-or-1x 23.8% / -50%; synthetic 2x at 15 bp 23.2% / -53%. From 2025: 1x 32.4% / -28%, real-or-1x 35.8% / -50%. 27% of held position-days since 2022-08-01 were in a real fund; the rest had no liquid fund and stayed 1x.

Confirmed 2x funds on pool stocks: 100 funds on 47 of 158 names.

## 2. When does 2x pay? Same sleeve, split by regime (2019-26)

Each cell compounds only the days the regime held, annualised; the drawdown is inside those days.

| Vehicle | QQQ above 200-day | QQQ below 200-day | 60 sessions after a bottom signal | Everything else |
|---|---|---|---|---|
| 1x (live SWING_M) | 21.9% / -28% (1612 days) | 22.4% / -14% (377 days) | 42.2% / -16% (670 days) | 12.8% / -28% (1319 days) |
| 2x always, 15 bp a side | 24.5% / -53% (1612 days) | 24.6% / -27% (377 days) | 69.9% / -30% (670 days) | 6.4% / -51% (1319 days) |
| Real 2x fund where one trades, else 1x | 22.4% / -49% (1612 days) | 25.1% / -16% (377 days) | 55.6% / -27% (670 days) | 9.0% / -47% (1319 days) |

## 3. Every bottom signal since 2019 (first reading >= 70% in a QQQ selloff)

"Low was in" = the selloff's lowest close had already printed when the signal fired.

| Signal date | Reading | Low was in? | QQQ next 60 sessions | SWING_M 1x | SWING_M 2x (15 bp) |
|---|---|---|---|---|---|
| 2019-06-05 | 73% | yes | 6.9% | 3.4% | 3.2% |
| 2020-03-02 | 86% | **no** | 6.6% | 4.4% | -0.4% |
| 2020-09-09 | 85% | **no** | 9.7% | 14.1% | 24.7% |
| 2020-10-28 | 78% | yes | 21.2% | 14.2% | 25.5% |
| 2021-03-09 | 83% | yes | 6.0% | 11.7% | 20.1% |
| 2022-01-31 | 77% | **no** | -12.6% | 2.3% | 2.5% |
| 2023-11-01 | 79% | yes | 19.4% | 2.6% | 1.9% |
| 2024-08-12 | 70% | yes | 9.2% | 1.4% | -1.5% |
| 2025-03-24 | 73% | **no** | 7.8% | 1.8% | -1.1% |
| 2026-04-01 | 74% | yes | 24.1% | 56.3% | 134.6% |
| 2026-07-30 | 75% | yes | 3.2% | 0.2% | -2.4% |
| 2026-11-09 | 70% | open | -3.1% (14 sessions so far) | 0.0% | -1.5% |

## 4. In the account (monthly rebalance)

BBW and LEVX are left out (their weights sit in T-bills), so these show only what SWING_M's vehicle does to the account. The account halts new buys at -25%.

| Split | SWING_M vehicle | 2019-26 | 2019-22 | 2023-26 | 2026 so far |
|---|---|---|---|---|---|
| 40 SWING_Q / 30 SWING_M / 30 cash (today's weights) | 1x (live SWING_M) | 21.1% / -18% | 22.5% / -12% | 19.8% / -18% | 26.9% / -18% |
| 40 SWING_Q / 30 SWING_M / 30 cash (today's weights) | 2x always, 15 bp a side | 23.1% / -25% | 24.7% / -16% | 21.5% / -25% | 41.8% / -25% |
| 40 SWING_Q / 30 SWING_M / 30 cash (today's weights) | 2x in either of those, else 1x | 22.6% / -25% | 23.9% / -16% | 21.1% / -25% | 39.0% / -25% |
| 70 / 30 / 0 (the original tested split) | 1x (live SWING_M) | 30.7% / -25% | 34.3% / -20% | 27.0% / -25% | 32.2% / -25% |
| 70 / 30 / 0 (the original tested split) | 2x always, 15 bp a side | 32.5% / -32% | 36.6% / -21% | 28.5% / -32% | 46.5% / -32% |
| 70 / 30 / 0 (the original tested split) | 2x in either of those, else 1x | 31.9% / -32% | 35.8% / -21% | 28.1% / -32% | 43.6% / -32% |

## 5. Robustness: without 2026, since 2022, and without the April 2026 rebound

| Vehicle | 2019-25 (no 2026) | 2022-25 | Worst drawdown, 2019-26 |
|---|---|---|---|
| 1x (live SWING_M) | 18.5% / -18% | 13.3% / -18% | 2026-06-30 to 2026-11-20 |
| 2x always, 5 bp a side | 26.8% / -37% | 16.2% / -37% | 2026-06-30 to 2026-11-20 |
| 2x always, 15 bp a side | 18.6% / -40% | 8.9% / -40% | 2026-06-30 to 2026-11-20 |
| 2x always, 30 bp a side | 7.3% / -44% | -1.2% / -44% | 2026-06-30 to 2026-11-20 |
| Real 2x fund where one trades, else 1x | 18.6% / -22% | 13.5% / -22% | 2026-06-30 to 2026-11-20 |
| 2x only while QQQ is above its 200-day | 18.4% / -33% | 9.1% / -33% | 2026-06-30 to 2026-11-20 |
| 2x only in the 60 sessions after a bottom signal | 20.2% / -27% | 11.3% / -27% | 2026-10-05 to 2026-11-20 |
| 2x in either of those, else 1x | 18.0% / -39% | 8.9% / -39% | 2026-06-30 to 2026-11-20 |

With the 2026-04-01 rebound window held at 1x instead of 2x, "2x only in the 60 sessions after a bottom signal" makes 22.9% / -39% for 2019-26, against 22.0% / -28% at 1x.
