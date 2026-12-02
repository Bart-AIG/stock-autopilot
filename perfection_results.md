# Priced to perfection: has betting against it paid?

Run 2026-12-02 19:24Z by perfection_backtest.py. Universe: S&P 100 + Nasdaq-100 as of end-2018. Point-in-time grades from annual filings (history, implied growth, run-up checks); the forward and analyst-target checks have no history and are not tested. Returns are vs SPY unless marked raw. t = month-clustered t-statistic. A negative excess return is what a short or put needs.

## 1. Month-end panel, 2012-2018: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 12913 | 84 | +1.29% | 7.9 | 47% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1458 | 84 | +2.23% | 5.4 | 46% |
| STRETCHED | 3645 | 84 | +0.81% | 2.9 | 47% |
| NONE | 7810 | 84 | +1.20% | 5.8 | 47% |
| valuation flag (any of the top 3) | 5103 | 84 | +1.07% | 4.2 | 47% |
| run-up only, no valuation flag | 151 | 61 | +4.50% | 2.3 | 44% |

### By trend state (2012-2018), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 942 | 84 | +2.25% | 3.6 | 46% |
| not flagged, INTACT | 3546 | 84 | +1.09% | 3.9 | 47% |
| P2P, STALLING | 73 | 41 | +0.84% | 0.7 | 49% |
| not flagged, STALLING | 387 | 73 | +1.27% | 1.5 | 47% |
| P2P, CRACKING | 250 | 69 | +3.21% | 3.2 | 43% |
| not flagged, CRACKING | 1331 | 81 | +1.63% | 2.8 | 45% |
| P2P, BROKEN | 193 | 64 | +0.30% | 0.5 | 51% |
| not flagged, BROKEN | 2546 | 84 | +1.22% | 2.5 | 47% |

## 1. Month-end panel, 2019-2026: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 14574 | 92 | +0.00% | 0.0 | 53% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1830 | 92 | +1.22% | 2.3 | 51% |
| STRETCHED | 3844 | 92 | -0.30% | -0.9 | 54% |
| NONE | 8900 | 92 | -0.11% | -0.3 | 53% |
| valuation flag (any of the top 3) | 5674 | 92 | +0.15% | 0.5 | 53% |
| run-up only, no valuation flag | 169 | 67 | +5.58% | 2.5 | 50% |

### By trend state (2019-2026), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 1143 | 89 | +0.82% | 1.1 | 51% |
| not flagged, INTACT | 3245 | 92 | -0.23% | -0.4 | 54% |
| P2P, STALLING | 105 | 51 | -0.90% | -0.4 | 58% |
| not flagged, STALLING | 420 | 81 | -0.98% | -1.0 | 52% |
| P2P, CRACKING | 320 | 79 | +1.08% | 0.6 | 52% |
| not flagged, CRACKING | 1257 | 90 | -0.92% | -1.3 | 53% |
| P2P, BROKEN | 262 | 85 | +2.39% | 2.3 | 45% |
| not flagged, BROKEN | 3978 | 92 | -0.37% | -0.7 | 52% |

## 1. Month-end panel, all: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 27487 | 176 | +0.62% | 3.6 | 50% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 3288 | 176 | +1.70% | 5.0 | 49% |
| STRETCHED | 7489 | 176 | +0.23% | 1.0 | 50% |
| NONE | 16710 | 176 | +0.52% | 2.2 | 50% |
| valuation flag (any of the top 3) | 10777 | 176 | +0.59% | 3.0 | 50% |
| run-up only, no valuation flag | 320 | 128 | +5.06% | 3.4 | 48% |

### By trend state (all), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 2085 | 173 | +1.52% | 3.1 | 48% |
| not flagged, INTACT | 6791 | 176 | +0.40% | 1.2 | 51% |
| P2P, STALLING | 178 | 92 | -0.13% | -0.1 | 54% |
| not flagged, STALLING | 807 | 154 | +0.08% | 0.1 | 50% |
| P2P, CRACKING | 570 | 148 | +2.07% | 2.1 | 48% |
| not flagged, CRACKING | 2588 | 171 | +0.29% | 0.6 | 49% |
| P2P, BROKEN | 455 | 149 | +1.49% | 2.3 | 48% |
| not flagged, BROKEN | 6524 | 176 | +0.39% | 1.1 | 50% |

## 2. Triggers, 2012-2018

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 375 | 72 | +1.77% | 1.8 | 46% |
| T50, STRETCHED | 859 | 82 | +1.21% | 2.2 | 48% |
| T50, not flagged (control) | 1430 | 81 | +1.14% | 2.6 | 46% |
| T20, PRICED + BEYOND | 481 | 72 | +2.15% | 2.4 | 44% |
| T20, STRETCHED | 1124 | 83 | +1.72% | 3.0 | 47% |
| T20, not flagged (control) | 1860 | 82 | +0.92% | 2.5 | 46% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=375) | +0.12% | +4.92% | +9.2% | 24% | -46% / -100% / 18% | -46% / -100% / 12% |
| T50, not flagged (control) (n=1430) | +0.41% | +5.02% | +8.9% | 24% | -51% / -100% / 18% | -57% / -100% / 12% |
| T20, PRICED + BEYOND (n=481) | +0.68% | +5.94% | +9.7% | 28% | -50% / -100% / 18% | -51% / -100% / 11% |
| T20, not flagged (control) (n=1860) | +0.47% | +4.99% | +9.0% | 25% | -52% / -100% / 18% | -59% / -100% / 12% |

## 2. Triggers, 2019-2026

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 493 | 83 | +0.95% | 0.8 | 48% |
| T50, STRETCHED | 785 | 86 | -1.55% | -2.3 | 55% |
| T50, not flagged (control) | 1261 | 91 | +0.01% | 0.0 | 53% |
| T20, PRICED + BEYOND | 620 | 89 | +0.95% | 0.8 | 51% |
| T20, STRETCHED | 1015 | 89 | -0.65% | -1.1 | 56% |
| T20, not flagged (control) | 1603 | 91 | -0.19% | -0.3 | 55% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=508) | +0.10% | +5.87% | +10.7% | 34% | -45% / -100% / 18% | -43% / -100% / 15% |
| T50, not flagged (control) (n=1300) | +0.14% | +3.95% | +9.3% | 31% | -31% / -100% / 23% | -25% / -100% / 17% |
| T20, PRICED + BEYOND (n=637) | +0.04% | +5.11% | +10.2% | 34% | -40% / -100% / 22% | -39% / -100% / 17% |
| T20, not flagged (control) (n=1660) | -0.29% | +3.76% | +9.7% | 33% | -32% / -100% / 23% | -28% / -100% / 17% |

## 2. Triggers, all

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 868 | 155 | +1.33% | 1.7 | 47% |
| T50, STRETCHED | 1644 | 168 | -0.20% | -0.4 | 51% |
| T50, not flagged (control) | 2691 | 172 | +0.54% | 1.2 | 49% |
| T20, PRICED + BEYOND | 1101 | 161 | +1.49% | 2.0 | 48% |
| T20, STRETCHED | 2139 | 172 | +0.49% | 1.2 | 52% |
| T20, not flagged (control) | 3463 | 173 | +0.33% | 0.9 | 51% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=883) | +0.11% | +5.46% | +9.8% | 30% | -45% / -100% / 18% | -44% / -100% / 14% |
| T50, not flagged (control) (n=2730) | +0.29% | +4.52% | +9.1% | 28% | -42% / -100% / 20% | -42% / -100% / 14% |
| T20, PRICED + BEYOND (n=1118) | +0.32% | +5.47% | +9.8% | 31% | -44% / -100% / 20% | -44% / -100% / 15% |
| T20, not flagged (control) (n=3520) | +0.11% | +4.42% | +9.3% | 28% | -43% / -100% / 20% | -45% / -100% / 14% |

## 3. By year and by check (month-end panel, mean 63d vs SPY, pooled)

| Year | PRICED for perfection | n | Not flagged | n |
|---|---|---|---|---|
| 2012 | +2.85% | 33 | +1.64% | 1506 |
| 2013 | +3.50% | 152 | +3.39% | 1191 |
| 2014 | +2.64% | 198 | +1.10% | 1062 |
| 2015 | +1.25% | 183 | +0.92% | 1116 |
| 2016 | +1.34% | 234 | +1.42% | 1080 |
| 2017 | +1.45% | 383 | +0.16% | 838 |
| 2018 | +1.12% | 275 | -0.05% | 1017 |
| 2019 | +0.34% | 201 | -0.41% | 1115 |
| 2020 | +2.32% | 212 | +2.07% | 1130 |
| 2021 | -0.62% | 455 | -0.70% | 855 |
| 2022 | +0.99% | 165 | +1.97% | 1252 |
| 2023 | +0.59% | 203 | -2.04% | 1257 |
| 2024 | +0.16% | 192 | -0.43% | 1298 |
| 2025 | +4.02% | 200 | -0.37% | 1243 |
| 2026 | +2.84% | 202 | -1.48% | 750 |

| Check combination | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| history only | 4915 | 176 | +1.13% | 4.1 | 47% |
| implied growth only | 2953 | 176 | -0.21% | -0.7 | 55% |
| history and implied | 2909 | 175 | +0.61% | 1.9 | 49% |
| valuation + run-up | 520 | 141 | +8.72% | 5.2 | 46% |
| no check at all | 16390 | 176 | +0.45% | 1.9 | 50% |

Share that fell 20% or more within 63 sessions: PRICED for perfection 3.2% of 3288; not flagged 3.9% of 16710.

## 4. The card's exact rules (the routine's BUY / SELL lines), T50 only

Buy the session after the close below the 50-day; a put ~90 days out, strike 5% under the 50-day; sell at the first close above the 20-session high (stop), at/below the lower of the 200-day and 10% under the 50-day (target), or after 42 sessions (time). Return on the premium paid, 5% spread each way, constant volatility (realized x 1.15).

| Period, group | Trades | Mean | Median | Made money | Avg sessions held | Stop / target / time (share, mean) |
|---|---|---|---|---|---|---|
| 2012-2018, PRICED + BEYOND | 375 | -29% | -69% | 19% | 27 | 54% -75% / 11% +215% / 34% -36% |
| 2012-2018, STRETCHED | 859 | -27% | -67% | 22% | 24 | 54% -73% / 17% +151% / 30% -43% |
| 2012-2018, not flagged (control) | 1430 | -35% | -66% | 19% | 24 | 57% -72% / 15% +126% / 28% -43% |
| 2019-2026, PRICED + BEYOND | 495 | -26% | -64% | 23% | 25 | 54% -73% / 18% +136% / 29% -37% |
| 2019-2026, STRETCHED | 799 | -18% | -60% | 27% | 24 | 49% -70% / 22% +128% / 29% -42% |
| 2019-2026, not flagged (control) | 1283 | -18% | -58% | 27% | 24 | 48% -70% / 23% +118% / 29% -43% |
| all, PRICED + BEYOND | 870 | -27% | -66% | 21% | 26 | 54% -74% / 15% +162% / 31% -37% |
| all, STRETCHED | 1658 | -22% | -64% | 24% | 24 | 51% -72% / 19% +139% / 29% -42% |
| all, not flagged (control) | 2713 | -27% | -63% | 22% | 24 | 53% -71% / 19% +121% / 29% -43% |

## Skipped

- AVGO: market value from the last filing x price change on 143 month-ends (FMP market-cap history missing)
- CL: market value from the last filing x price change on 108 month-ends (FMP market-cap history missing)
- MU: market value from the last filing x price change on 71 month-ends (FMP market-cap history missing)
- PM: market value from the last filing x price change on 36 month-ends (FMP market-cap history missing)
- TXN: market value from the last filing x price change on 108 month-ends (FMP market-cap history missing)

