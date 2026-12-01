# Priced to perfection: has betting against it paid?

Run 2026-12-01 19:20Z by perfection_backtest.py. Universe: S&P 100 + Nasdaq-100 as of end-2018. Point-in-time grades from annual filings (history, implied growth, run-up checks); the forward and analyst-target checks have no history and are not tested. Returns are vs SPY unless marked raw. t = month-clustered t-statistic. A negative excess return is what a short or put needs.

## 1. Month-end panel, 2012-2018: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 12997 | 84 | +1.31% | 7.6 | 47% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1485 | 84 | +2.34% | 5.6 | 46% |
| STRETCHED | 3739 | 84 | +0.82% | 2.7 | 47% |
| NONE | 7773 | 84 | +1.21% | 5.9 | 47% |
| valuation flag (any of the top 3) | 5224 | 84 | +1.12% | 4.2 | 47% |
| run-up only, no valuation flag | 140 | 59 | +4.01% | 1.8 | 46% |

### By trend state (2012-2018), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 964 | 84 | +2.42% | 4.4 | 45% |
| not flagged, INTACT | 3512 | 84 | +1.12% | 3.8 | 47% |
| P2P, STALLING | 74 | 42 | +1.03% | 0.8 | 49% |
| not flagged, STALLING | 386 | 73 | +1.67% | 1.9 | 47% |
| P2P, CRACKING | 254 | 69 | +3.42% | 3.4 | 42% |
| not flagged, CRACKING | 1322 | 81 | +1.70% | 3.0 | 46% |
| P2P, BROKEN | 193 | 64 | +0.30% | 0.5 | 51% |
| not flagged, BROKEN | 2553 | 84 | +1.29% | 2.5 | 47% |

## 1. Month-end panel, 2019-2026: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 14574 | 92 | +0.00% | 0.0 | 53% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1842 | 92 | +1.16% | 2.2 | 51% |
| STRETCHED | 3828 | 92 | -0.28% | -0.9 | 53% |
| NONE | 8904 | 92 | -0.11% | -0.3 | 53% |
| valuation flag (any of the top 3) | 5670 | 92 | +0.14% | 0.5 | 53% |
| run-up only, no valuation flag | 169 | 67 | +5.58% | 2.5 | 50% |

### By trend state (2019-2026), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 1144 | 89 | +0.78% | 1.1 | 51% |
| not flagged, INTACT | 3246 | 92 | -0.22% | -0.4 | 54% |
| P2P, STALLING | 106 | 51 | -0.85% | -0.4 | 58% |
| not flagged, STALLING | 421 | 81 | -0.99% | -1.0 | 52% |
| P2P, CRACKING | 323 | 79 | +1.09% | 0.7 | 51% |
| not flagged, CRACKING | 1260 | 90 | -0.90% | -1.2 | 53% |
| P2P, BROKEN | 269 | 85 | +2.19% | 2.1 | 47% |
| not flagged, BROKEN | 3977 | 92 | -0.37% | -0.7 | 52% |

## 1. Month-end panel, all: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 27571 | 176 | +0.63% | 3.6 | 50% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 3327 | 176 | +1.72% | 5.0 | 49% |
| STRETCHED | 7567 | 176 | +0.24% | 1.1 | 50% |
| NONE | 16677 | 176 | +0.52% | 2.2 | 50% |
| valuation flag (any of the top 3) | 10894 | 176 | +0.61% | 3.0 | 50% |
| run-up only, no valuation flag | 309 | 126 | +4.84% | 3.1 | 48% |

### By trend state (all), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 2108 | 173 | +1.58% | 3.4 | 48% |
| not flagged, INTACT | 6758 | 176 | +0.42% | 1.3 | 51% |
| P2P, STALLING | 180 | 93 | +0.00% | 0.0 | 54% |
| not flagged, STALLING | 807 | 154 | +0.27% | 0.4 | 50% |
| P2P, CRACKING | 577 | 148 | +2.18% | 2.2 | 47% |
| not flagged, CRACKING | 2582 | 171 | +0.33% | 0.7 | 49% |
| P2P, BROKEN | 462 | 149 | +1.37% | 2.1 | 48% |
| not flagged, BROKEN | 6530 | 176 | +0.42% | 1.2 | 50% |

## 2. Triggers, 2012-2018

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 385 | 72 | +2.04% | 2.1 | 45% |
| T50, STRETCHED | 880 | 82 | +1.48% | 2.5 | 47% |
| T50, not flagged (control) | 1414 | 81 | +1.05% | 2.3 | 46% |
| T20, PRICED + BEYOND | 494 | 73 | +2.09% | 2.1 | 44% |
| T20, STRETCHED | 1149 | 83 | +1.80% | 3.1 | 47% |
| T20, not flagged (control) | 1843 | 82 | +0.96% | 2.6 | 46% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=385) | +0.25% | +5.27% | +9.4% | 25% | -47% / -100% / 17% | -48% / -100% / 12% |
| T50, not flagged (control) (n=1414) | +0.33% | +4.97% | +8.8% | 24% | -51% / -100% / 18% | -58% / -100% / 12% |
| T20, PRICED + BEYOND (n=494) | +0.83% | +6.34% | +9.8% | 30% | -50% / -100% / 18% | -52% / -100% / 11% |
| T20, not flagged (control) (n=1843) | +0.46% | +5.05% | +9.0% | 24% | -53% / -100% / 18% | -60% / -100% / 12% |

## 2. Triggers, 2019-2026

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 492 | 83 | +0.90% | 0.8 | 48% |
| T50, STRETCHED | 783 | 86 | -1.51% | -2.2 | 55% |
| T50, not flagged (control) | 1262 | 90 | -0.06% | -0.1 | 53% |
| T20, PRICED + BEYOND | 624 | 89 | +1.13% | 1.0 | 51% |
| T20, STRETCHED | 1010 | 89 | -0.64% | -1.1 | 56% |
| T20, not flagged (control) | 1605 | 91 | -0.19% | -0.3 | 55% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=508) | +0.06% | +5.74% | +10.5% | 34% | -44% / -100% / 18% | -42% / -100% / 15% |
| T50, not flagged (control) (n=1302) | +0.15% | +3.95% | +9.3% | 31% | -31% / -100% / 23% | -25% / -100% / 17% |
| T20, PRICED + BEYOND (n=640) | +0.02% | +5.18% | +10.1% | 34% | -39% / -100% / 23% | -38% / -100% / 18% |
| T20, not flagged (control) (n=1662) | -0.29% | +3.76% | +9.7% | 33% | -32% / -100% / 23% | -28% / -100% / 17% |

## 2. Triggers, all

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 877 | 155 | +1.43% | 1.9 | 47% |
| T50, STRETCHED | 1663 | 168 | -0.05% | -0.1 | 51% |
| T50, not flagged (control) | 2676 | 171 | +0.47% | 1.0 | 49% |
| T20, PRICED + BEYOND | 1118 | 162 | +1.56% | 2.0 | 48% |
| T20, STRETCHED | 2159 | 172 | +0.54% | 1.3 | 51% |
| T20, not flagged (control) | 3448 | 173 | +0.35% | 1.0 | 51% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=893) | +0.14% | +5.53% | +9.9% | 30% | -45% / -100% / 18% | -44% / -100% / 14% |
| T50, not flagged (control) (n=2716) | +0.24% | +4.49% | +9.0% | 27% | -42% / -100% / 21% | -42% / -100% / 14% |
| T20, PRICED + BEYOND (n=1134) | +0.38% | +5.70% | +9.9% | 32% | -44% / -100% / 20% | -44% / -100% / 15% |
| T20, not flagged (control) (n=3505) | +0.11% | +4.45% | +9.3% | 28% | -44% / -100% / 20% | -45% / -100% / 14% |

## 3. By year and by check (month-end panel, mean 63d vs SPY, pooled)

| Year | PRICED for perfection | n | Not flagged | n |
|---|---|---|---|---|
| 2012 | +3.46% | 41 | +1.63% | 1500 |
| 2013 | +4.30% | 158 | +3.41% | 1188 |
| 2014 | +2.55% | 204 | +1.15% | 1052 |
| 2015 | +1.50% | 188 | +0.96% | 1104 |
| 2016 | +1.26% | 233 | +1.52% | 1076 |
| 2017 | +1.42% | 385 | +0.05% | 834 |
| 2018 | +1.15% | 276 | -0.04% | 1019 |
| 2019 | +0.34% | 201 | -0.36% | 1117 |
| 2020 | +2.27% | 209 | +2.06% | 1132 |
| 2021 | -0.80% | 467 | -0.70% | 854 |
| 2022 | +0.66% | 168 | +1.95% | 1252 |
| 2023 | +0.59% | 203 | -2.02% | 1258 |
| 2024 | +0.16% | 192 | -0.43% | 1298 |
| 2025 | +4.02% | 200 | -0.37% | 1243 |
| 2026 | +2.84% | 202 | -1.48% | 750 |

| Check combination | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| history only | 5010 | 176 | +1.12% | 4.2 | 47% |
| implied growth only | 2967 | 176 | -0.14% | -0.4 | 54% |
| history and implied | 2917 | 175 | +0.56% | 1.8 | 49% |
| valuation + run-up | 552 | 143 | +8.24% | 5.0 | 45% |
| no check at all | 16368 | 176 | +0.46% | 1.9 | 50% |

Share that fell 20% or more within 63 sessions: PRICED for perfection 3.3% of 3327; not flagged 3.9% of 16677.

## 4. The card's exact rules (the routine's BUY / SELL lines), T50 only

Buy the session after the close below the 50-day; a put ~90 days out, strike 5% under the 50-day; sell at the first close above the 20-session high (stop), at/below the lower of the 200-day and 10% under the 50-day (target), or after 42 sessions (time). Return on the premium paid, 5% spread each way, constant volatility (realized x 1.15).

| Period, group | Trades | Mean | Median | Made money | Avg sessions held | Stop / target / time (share, mean) |
|---|---|---|---|---|---|---|
| 2012-2018, PRICED + BEYOND | 385 | -29% | -68% | 19% | 27 | 54% -75% / 11% +208% / 34% -36% |
| 2012-2018, STRETCHED | 880 | -27% | -66% | 21% | 24 | 54% -73% / 17% +149% / 30% -43% |
| 2012-2018, not flagged (control) | 1414 | -35% | -66% | 19% | 24 | 57% -72% / 15% +126% / 29% -43% |
| 2019-2026, PRICED + BEYOND | 495 | -25% | -63% | 23% | 26 | 53% -73% / 18% +134% / 29% -37% |
| 2019-2026, STRETCHED | 797 | -18% | -61% | 27% | 24 | 49% -70% / 22% +129% / 29% -42% |
| 2019-2026, not flagged (control) | 1285 | -18% | -58% | 27% | 24 | 48% -70% / 23% +118% / 29% -43% |
| all, PRICED + BEYOND | 880 | -27% | -65% | 22% | 26 | 54% -74% / 15% +159% / 31% -37% |
| all, STRETCHED | 1677 | -23% | -64% | 24% | 24 | 52% -71% / 19% +138% / 29% -43% |
| all, not flagged (control) | 2699 | -27% | -62% | 22% | 24 | 52% -71% / 19% +121% / 29% -43% |

