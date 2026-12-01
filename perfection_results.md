# Priced to perfection: has betting against it paid?

Run 2026-12-01 21:38Z by perfection_backtest.py. Universe: S&P 100 + Nasdaq-100 as of end-2018. Point-in-time grades from annual filings (history, implied growth, run-up checks); the forward and analyst-target checks have no history and are not tested. Returns are vs SPY unless marked raw. t = month-clustered t-statistic. A negative excess return is what a short or put needs.

## 1. Month-end panel, 2012-2018: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 12913 | 84 | +1.30% | 7.5 | 47% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1482 | 84 | +2.36% | 5.6 | 46% |
| STRETCHED | 3665 | 84 | +0.81% | 2.7 | 47% |
| NONE | 7766 | 84 | +1.19% | 5.9 | 47% |
| valuation flag (any of the top 3) | 5147 | 84 | +1.13% | 4.3 | 47% |
| run-up only, no valuation flag | 140 | 59 | +4.01% | 1.8 | 46% |

### By trend state (2012-2018), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 961 | 84 | +2.45% | 4.5 | 45% |
| not flagged, INTACT | 3499 | 84 | +1.08% | 3.7 | 47% |
| P2P, STALLING | 74 | 42 | +1.03% | 0.8 | 49% |
| not flagged, STALLING | 384 | 72 | +1.56% | 1.7 | 47% |
| P2P, CRACKING | 254 | 69 | +3.42% | 3.4 | 42% |
| not flagged, CRACKING | 1326 | 82 | +1.75% | 3.0 | 46% |
| P2P, BROKEN | 193 | 64 | +0.30% | 0.5 | 51% |
| not flagged, BROKEN | 2557 | 84 | +1.31% | 2.7 | 47% |

## 1. Month-end panel, 2019-2026: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 14574 | 92 | +0.00% | 0.0 | 53% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1841 | 92 | +1.14% | 2.1 | 51% |
| STRETCHED | 3812 | 92 | -0.28% | -0.9 | 53% |
| NONE | 8921 | 92 | -0.10% | -0.3 | 53% |
| valuation flag (any of the top 3) | 5653 | 92 | +0.14% | 0.5 | 53% |
| run-up only, no valuation flag | 169 | 67 | +5.38% | 2.4 | 50% |

### By trend state (2019-2026), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 1143 | 89 | +0.71% | 1.0 | 51% |
| not flagged, INTACT | 3254 | 92 | -0.20% | -0.4 | 54% |
| P2P, STALLING | 106 | 51 | -0.85% | -0.4 | 58% |
| not flagged, STALLING | 424 | 81 | -0.95% | -1.0 | 52% |
| P2P, CRACKING | 323 | 79 | +1.09% | 0.7 | 51% |
| not flagged, CRACKING | 1264 | 90 | -0.88% | -1.2 | 53% |
| P2P, BROKEN | 269 | 85 | +2.19% | 2.1 | 47% |
| not flagged, BROKEN | 3979 | 92 | -0.36% | -0.7 | 52% |

## 1. Month-end panel, all: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 27487 | 176 | +0.62% | 3.6 | 50% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 3323 | 176 | +1.72% | 5.0 | 49% |
| STRETCHED | 7477 | 176 | +0.24% | 1.1 | 50% |
| NONE | 16687 | 176 | +0.52% | 2.2 | 50% |
| valuation flag (any of the top 3) | 10800 | 176 | +0.62% | 3.0 | 50% |
| run-up only, no valuation flag | 309 | 126 | +4.74% | 3.0 | 48% |

### By trend state (all), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 2104 | 173 | +1.55% | 3.3 | 48% |
| not flagged, INTACT | 6753 | 176 | +0.41% | 1.2 | 51% |
| P2P, STALLING | 180 | 93 | +0.00% | 0.0 | 54% |
| not flagged, STALLING | 808 | 153 | +0.23% | 0.3 | 50% |
| P2P, CRACKING | 577 | 148 | +2.18% | 2.2 | 47% |
| not flagged, CRACKING | 2590 | 172 | +0.37% | 0.8 | 49% |
| P2P, BROKEN | 462 | 149 | +1.37% | 2.1 | 48% |
| not flagged, BROKEN | 6536 | 176 | +0.44% | 1.2 | 50% |

## 2. Triggers, 2012-2018

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 384 | 72 | +2.06% | 2.1 | 45% |
| T50, STRETCHED | 871 | 82 | +1.48% | 2.5 | 47% |
| T50, not flagged (control) | 1409 | 82 | +1.12% | 2.4 | 47% |
| T20, PRICED + BEYOND | 493 | 73 | +2.11% | 2.1 | 44% |
| T20, STRETCHED | 1136 | 83 | +1.74% | 3.0 | 47% |
| T20, not flagged (control) | 1833 | 82 | +0.90% | 2.4 | 47% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=384) | +0.28% | +5.31% | +9.4% | 25% | -48% / -100% / 17% | -48% / -100% / 12% |
| T50, not flagged (control) (n=1409) | +0.31% | +4.92% | +8.8% | 24% | -50% / -100% / 19% | -57% / -100% / 13% |
| T20, PRICED + BEYOND (n=493) | +0.86% | +6.38% | +9.8% | 30% | -51% / -100% / 17% | -53% / -100% / 11% |
| T20, not flagged (control) (n=1833) | +0.45% | +4.99% | +9.0% | 24% | -52% / -100% / 18% | -59% / -100% / 12% |

## 2. Triggers, 2019-2026

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 491 | 83 | +0.89% | 0.8 | 48% |
| T50, STRETCHED | 781 | 86 | -1.51% | -2.2 | 55% |
| T50, not flagged (control) | 1265 | 90 | -0.05% | -0.1 | 53% |
| T20, PRICED + BEYOND | 624 | 89 | +1.17% | 1.0 | 51% |
| T20, STRETCHED | 1006 | 89 | -0.65% | -1.1 | 56% |
| T20, not flagged (control) | 1608 | 91 | -0.27% | -0.4 | 55% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=507) | +0.02% | +5.77% | +10.5% | 34% | -44% / -100% / 18% | -42% / -100% / 15% |
| T50, not flagged (control) (n=1305) | +0.15% | +3.93% | +9.3% | 31% | -31% / -100% / 23% | -25% / -100% / 17% |
| T20, PRICED + BEYOND (n=640) | +0.00% | +5.20% | +10.1% | 34% | -39% / -100% / 23% | -38% / -100% / 18% |
| T20, not flagged (control) (n=1665) | -0.28% | +3.74% | +9.7% | 32% | -32% / -100% / 23% | -28% / -100% / 17% |

## 2. Triggers, all

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 875 | 155 | +1.43% | 1.9 | 47% |
| T50, STRETCHED | 1652 | 168 | -0.05% | -0.1 | 51% |
| T50, not flagged (control) | 2674 | 172 | +0.51% | 1.1 | 50% |
| T20, PRICED + BEYOND | 1117 | 162 | +1.59% | 2.1 | 48% |
| T20, STRETCHED | 2142 | 172 | +0.50% | 1.2 | 51% |
| T20, not flagged (control) | 3441 | 173 | +0.29% | 0.8 | 51% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=891) | +0.13% | +5.57% | +9.9% | 30% | -46% / -100% / 18% | -45% / -100% / 14% |
| T50, not flagged (control) (n=2714) | +0.23% | +4.45% | +9.0% | 27% | -41% / -100% / 21% | -42% / -100% / 15% |
| T20, PRICED + BEYOND (n=1133) | +0.38% | +5.72% | +9.9% | 32% | -44% / -100% / 20% | -45% / -100% / 15% |
| T20, not flagged (control) (n=3498) | +0.10% | +4.41% | +9.3% | 28% | -43% / -100% / 20% | -45% / -100% / 14% |

## 3. By year and by check (month-end panel, mean 63d vs SPY, pooled)

| Year | PRICED for perfection | n | Not flagged | n |
|---|---|---|---|---|
| 2012 | +3.46% | 41 | +1.62% | 1497 |
| 2013 | +4.30% | 158 | +3.30% | 1188 |
| 2014 | +2.65% | 202 | +1.10% | 1049 |
| 2015 | +1.60% | 187 | +0.95% | 1116 |
| 2016 | +1.26% | 233 | +1.61% | 1072 |
| 2017 | +1.42% | 385 | +0.11% | 827 |
| 2018 | +1.15% | 276 | -0.14% | 1017 |
| 2019 | +0.34% | 201 | -0.33% | 1121 |
| 2020 | +2.27% | 209 | +2.06% | 1127 |
| 2021 | -0.80% | 467 | -0.70% | 854 |
| 2022 | +0.45% | 166 | +1.97% | 1256 |
| 2023 | +0.59% | 203 | -2.03% | 1259 |
| 2024 | +0.16% | 192 | -0.43% | 1298 |
| 2025 | +3.97% | 201 | -0.39% | 1252 |
| 2026 | +2.84% | 202 | -1.46% | 754 |

| Check combination | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| history only | 4963 | 176 | +1.09% | 4.0 | 48% |
| implied growth only | 2924 | 176 | -0.07% | -0.2 | 54% |
| history and implied | 2913 | 175 | +0.57% | 1.8 | 49% |
| valuation + run-up | 552 | 142 | +8.21% | 5.0 | 45% |
| no check at all | 16378 | 176 | +0.46% | 1.9 | 50% |

Share that fell 20% or more within 63 sessions: PRICED for perfection 3.3% of 3323; not flagged 3.9% of 16687.

## 4. The card's exact rules (the routine's BUY / SELL lines), T50 only

Buy the session after the close below the 50-day; a put ~90 days out, strike 5% under the 50-day; sell at the first close above the 20-session high (stop), at/below the lower of the 200-day and 10% under the 50-day (target), or after 42 sessions (time). Return on the premium paid, 5% spread each way, constant volatility (realized x 1.15).

| Period, group | Trades | Mean | Median | Made money | Avg sessions held | Stop / target / time (share, mean) |
|---|---|---|---|---|---|---|
| 2012-2018, PRICED + BEYOND | 384 | -30% | -68% | 19% | 27 | 54% -75% / 11% +207% / 34% -36% |
| 2012-2018, STRETCHED | 871 | -27% | -66% | 22% | 24 | 54% -73% / 17% +150% / 29% -43% |
| 2012-2018, not flagged (control) | 1409 | -35% | -66% | 19% | 24 | 56% -72% / 15% +126% / 29% -44% |
| 2019-2026, PRICED + BEYOND | 494 | -25% | -63% | 23% | 26 | 53% -73% / 18% +134% / 29% -37% |
| 2019-2026, STRETCHED | 795 | -19% | -61% | 27% | 24 | 49% -70% / 22% +128% / 29% -42% |
| 2019-2026, not flagged (control) | 1288 | -18% | -58% | 27% | 24 | 48% -70% / 23% +119% / 29% -43% |
| all, PRICED + BEYOND | 878 | -27% | -65% | 22% | 26 | 54% -74% / 15% +158% / 31% -37% |
| all, STRETCHED | 1666 | -23% | -64% | 24% | 24 | 52% -72% / 19% +138% / 29% -42% |
| all, not flagged (control) | 2697 | -27% | -62% | 22% | 24 | 52% -71% / 19% +121% / 29% -43% |

## Skipped

- BMY: market value from the last filing x price change on 36 month-ends (FMP market-cap history missing)
- GM: market value from the last filing x price change on 71 month-ends (FMP market-cap history missing)
- VZ: market value from the last filing x price change on 72 month-ends (FMP market-cap history missing)

