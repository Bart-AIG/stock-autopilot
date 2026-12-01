# Priced to perfection: has betting against it paid?

Run 2026-12-01 21:13Z by perfection_backtest.py. Universe: S&P 100 + Nasdaq-100 as of end-2018. Point-in-time grades from annual filings (history, implied growth, run-up checks); the forward and analyst-target checks have no history and are not tested. Returns are vs SPY unless marked raw. t = month-clustered t-statistic. A negative excess return is what a short or put needs.

## 1. Month-end panel, 2012-2018: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 12967 | 84 | +1.32% | 7.7 | 47% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1494 | 84 | +2.35% | 5.6 | 46% |
| STRETCHED | 3749 | 84 | +0.83% | 2.8 | 47% |
| NONE | 7724 | 84 | +1.22% | 5.9 | 47% |
| valuation flag (any of the top 3) | 5243 | 84 | +1.13% | 4.3 | 47% |
| run-up only, no valuation flag | 140 | 59 | +4.01% | 1.8 | 46% |

### By trend state (2012-2018), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 973 | 84 | +2.44% | 4.4 | 46% |
| not flagged, INTACT | 3494 | 84 | +1.16% | 4.0 | 47% |
| P2P, STALLING | 75 | 42 | +1.01% | 0.8 | 49% |
| not flagged, STALLING | 385 | 72 | +1.55% | 1.8 | 47% |
| P2P, CRACKING | 255 | 69 | +3.39% | 3.4 | 42% |
| not flagged, CRACKING | 1316 | 81 | +1.68% | 2.9 | 46% |
| P2P, BROKEN | 191 | 62 | +0.43% | 0.7 | 50% |
| not flagged, BROKEN | 2529 | 84 | +1.29% | 2.5 | 46% |

## 1. Month-end panel, 2019-2026: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 14390 | 92 | +0.01% | 0.0 | 53% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1841 | 92 | +1.17% | 2.2 | 51% |
| STRETCHED | 3838 | 92 | -0.28% | -0.9 | 53% |
| NONE | 8711 | 92 | -0.11% | -0.3 | 53% |
| valuation flag (any of the top 3) | 5679 | 92 | +0.16% | 0.5 | 53% |
| run-up only, no valuation flag | 160 | 67 | +5.10% | 2.2 | 51% |

### By trend state (2019-2026), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 1142 | 89 | +0.79% | 1.1 | 51% |
| not flagged, INTACT | 3171 | 92 | -0.25% | -0.4 | 54% |
| P2P, STALLING | 106 | 51 | -0.85% | -0.4 | 58% |
| not flagged, STALLING | 417 | 81 | -0.91% | -1.0 | 52% |
| P2P, CRACKING | 323 | 79 | +1.09% | 0.7 | 51% |
| not flagged, CRACKING | 1231 | 90 | -0.78% | -1.1 | 52% |
| P2P, BROKEN | 270 | 85 | +2.25% | 2.1 | 47% |
| not flagged, BROKEN | 3892 | 92 | -0.36% | -0.7 | 52% |

## 1. Month-end panel, all: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 27357 | 176 | +0.64% | 3.7 | 50% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 3335 | 176 | +1.73% | 5.0 | 49% |
| STRETCHED | 7587 | 176 | +0.25% | 1.1 | 50% |
| NONE | 16435 | 176 | +0.53% | 2.2 | 50% |
| valuation flag (any of the top 3) | 10922 | 176 | +0.62% | 3.1 | 50% |
| run-up only, no valuation flag | 300 | 126 | +4.59% | 2.9 | 49% |

### By trend state (all), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 2115 | 173 | +1.59% | 3.4 | 49% |
| not flagged, INTACT | 6665 | 176 | +0.42% | 1.3 | 51% |
| P2P, STALLING | 181 | 93 | -0.01% | -0.0 | 54% |
| not flagged, STALLING | 802 | 153 | +0.25% | 0.4 | 50% |
| P2P, CRACKING | 578 | 148 | +2.16% | 2.2 | 47% |
| not flagged, CRACKING | 2547 | 171 | +0.38% | 0.8 | 49% |
| P2P, BROKEN | 461 | 147 | +1.48% | 2.2 | 48% |
| not flagged, BROKEN | 6421 | 176 | +0.43% | 1.2 | 50% |

## 2. Triggers, 2012-2018

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 387 | 72 | +2.02% | 2.1 | 45% |
| T50, STRETCHED | 881 | 82 | +1.38% | 2.4 | 48% |
| T50, not flagged (control) | 1409 | 81 | +1.08% | 2.4 | 46% |
| T20, PRICED + BEYOND | 501 | 73 | +2.09% | 2.1 | 44% |
| T20, STRETCHED | 1147 | 83 | +1.75% | 3.1 | 47% |
| T20, not flagged (control) | 1836 | 82 | +1.00% | 2.6 | 46% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=387) | +0.23% | +5.22% | +9.4% | 25% | -47% / -100% / 17% | -48% / -100% / 12% |
| T50, not flagged (control) (n=1409) | +0.35% | +5.01% | +8.8% | 24% | -51% / -100% / 18% | -58% / -100% / 12% |
| T20, PRICED + BEYOND (n=501) | +0.87% | +6.26% | +9.7% | 30% | -49% / -100% / 18% | -52% / -100% / 11% |
| T20, not flagged (control) (n=1837) | +0.46% | +5.07% | +9.0% | 25% | -53% / -100% / 18% | -60% / -100% / 12% |

## 2. Triggers, 2019-2026

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 491 | 83 | +0.92% | 0.8 | 48% |
| T50, STRETCHED | 784 | 86 | -1.47% | -2.1 | 55% |
| T50, not flagged (control) | 1232 | 90 | -0.03% | -0.0 | 53% |
| T20, PRICED + BEYOND | 622 | 89 | +1.16% | 1.0 | 51% |
| T20, STRETCHED | 1012 | 89 | -0.59% | -1.0 | 56% |
| T20, not flagged (control) | 1570 | 91 | -0.16% | -0.3 | 56% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=507) | +0.08% | +5.81% | +10.5% | 34% | -44% / -100% / 18% | -42% / -100% / 15% |
| T50, not flagged (control) (n=1272) | +0.13% | +3.86% | +9.2% | 31% | -31% / -100% / 23% | -25% / -100% / 17% |
| T20, PRICED + BEYOND (n=638) | +0.01% | +5.27% | +10.1% | 34% | -40% / -100% / 22% | -39% / -100% / 17% |
| T20, not flagged (control) (n=1625) | -0.29% | +3.72% | +9.7% | 32% | -33% / -100% / 23% | -29% / -100% / 17% |

## 2. Triggers, all

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 878 | 155 | +1.43% | 1.9 | 47% |
| T50, STRETCHED | 1665 | 168 | -0.07% | -0.2 | 51% |
| T50, not flagged (control) | 2641 | 171 | +0.50% | 1.1 | 49% |
| T20, PRICED + BEYOND | 1123 | 162 | +1.58% | 2.0 | 48% |
| T20, STRETCHED | 2159 | 172 | +0.54% | 1.3 | 51% |
| T20, not flagged (control) | 3406 | 173 | +0.39% | 1.1 | 51% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=894) | +0.15% | +5.55% | +9.9% | 30% | -45% / -100% / 18% | -45% / -100% / 14% |
| T50, not flagged (control) (n=2681) | +0.25% | +4.48% | +9.0% | 27% | -42% / -100% / 20% | -43% / -100% / 14% |
| T20, PRICED + BEYOND (n=1139) | +0.39% | +5.71% | +9.8% | 32% | -44% / -100% / 20% | -44% / -100% / 15% |
| T20, not flagged (control) (n=3462) | +0.11% | +4.45% | +9.3% | 28% | -44% / -100% / 20% | -45% / -100% / 14% |

## 3. By year and by check (month-end panel, mean 63d vs SPY, pooled)

| Year | PRICED for perfection | n | Not flagged | n |
|---|---|---|---|---|
| 2012 | +3.46% | 41 | +1.63% | 1500 |
| 2013 | +4.23% | 159 | +3.41% | 1188 |
| 2014 | +2.49% | 205 | +1.15% | 1050 |
| 2015 | +1.49% | 188 | +0.93% | 1100 |
| 2016 | +1.48% | 235 | +1.54% | 1073 |
| 2017 | +1.40% | 386 | +0.04% | 821 |
| 2018 | +1.13% | 280 | +0.06% | 992 |
| 2019 | +0.34% | 201 | -0.34% | 1084 |
| 2020 | +2.27% | 209 | +2.12% | 1102 |
| 2021 | -0.77% | 465 | -0.79% | 832 |
| 2022 | +0.66% | 168 | +1.94% | 1229 |
| 2023 | +0.59% | 203 | -1.97% | 1235 |
| 2024 | +0.16% | 192 | -0.45% | 1275 |
| 2025 | +4.17% | 201 | -0.42% | 1220 |
| 2026 | +2.84% | 202 | -1.35% | 734 |

| Check combination | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| history only | 5030 | 176 | +1.14% | 4.3 | 47% |
| implied growth only | 2965 | 176 | -0.16% | -0.5 | 54% |
| history and implied | 2927 | 175 | +0.58% | 1.8 | 49% |
| valuation + run-up | 550 | 143 | +8.20% | 5.0 | 45% |
| no check at all | 16135 | 176 | +0.47% | 2.0 | 50% |

Share that fell 20% or more within 63 sessions: PRICED for perfection 3.3% of 3335; not flagged 3.9% of 16435.

## 4. The card's exact rules (the routine's BUY / SELL lines), T50 only

Buy the session after the close below the 50-day; a put ~90 days out, strike 5% under the 50-day; sell at the first close above the 20-session high (stop), at/below the lower of the 200-day and 10% under the 50-day (target), or after 42 sessions (time). Return on the premium paid, 5% spread each way, constant volatility (realized x 1.15).

| Period, group | Trades | Mean | Median | Made money | Avg sessions held | Stop / target / time (share, mean) |
|---|---|---|---|---|---|---|
| 2012-2018, PRICED + BEYOND | 387 | -29% | -68% | 20% | 27 | 54% -75% / 12% +207% / 34% -36% |
| 2012-2018, STRETCHED | 881 | -27% | -67% | 21% | 24 | 54% -73% / 17% +149% / 30% -43% |
| 2012-2018, not flagged (control) | 1409 | -35% | -66% | 19% | 24 | 57% -72% / 15% +126% / 28% -43% |
| 2019-2026, PRICED + BEYOND | 494 | -25% | -64% | 23% | 26 | 53% -73% / 18% +134% / 29% -38% |
| 2019-2026, STRETCHED | 798 | -18% | -61% | 26% | 24 | 49% -70% / 22% +131% / 29% -43% |
| 2019-2026, not flagged (control) | 1255 | -18% | -58% | 27% | 24 | 48% -70% / 24% +117% / 29% -42% |
| all, PRICED + BEYOND | 881 | -27% | -65% | 22% | 26 | 54% -74% / 15% +159% / 31% -37% |
| all, STRETCHED | 1679 | -23% | -64% | 24% | 24 | 52% -72% / 19% +139% / 29% -43% |
| all, not flagged (control) | 2664 | -27% | -62% | 23% | 24 | 53% -71% / 19% +121% / 29% -43% |

## Skipped

- BMRN: market value from the last filing x price change on 72 month-ends (FMP market-cap history missing)
- CSX: market value from the last filing x price change on 72 month-ends (FMP market-cap history missing)
- HD: market value from the last filing x price change on 72 month-ends (FMP market-cap history missing)
- JPM: market value from the last filing x price change on 36 month-ends (FMP market-cap history missing)
- PG: market value from the last filing x price change on 72 month-ends (FMP market-cap history missing)
- V: market value from the last filing x price change on 36 month-ends (FMP market-cap history missing)

