# Priced to perfection: has betting against it paid?

Run 2026-12-24 03:18Z by perfection_backtest.py. Universe: S&P 100 + Nasdaq-100 as of end-2018. Point-in-time grades from annual filings (history, implied growth, run-up checks); the forward and analyst-target checks have no history and are not tested. Returns are vs SPY unless marked raw. t = month-clustered t-statistic. A negative excess return is what a short or put needs.

## 1. Month-end panel, 2012-2018: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 10909 | 84 | +1.28% | 6.9 | 47% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1276 | 84 | +2.50% | 5.3 | 45% |
| STRETCHED | 2937 | 84 | +0.74% | 2.3 | 47% |
| NONE | 6696 | 84 | +1.16% | 5.0 | 47% |
| valuation flag (any of the top 3) | 4213 | 84 | +1.13% | 4.1 | 47% |
| run-up only, no valuation flag | 137 | 59 | +3.52% | 1.6 | 47% |

### By trend state (2012-2018), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 819 | 84 | +3.03% | 4.5 | 44% |
| not flagged, INTACT | 3049 | 84 | +1.15% | 3.3 | 47% |
| P2P, STALLING | 63 | 35 | +1.34% | 1.1 | 51% |
| not flagged, STALLING | 323 | 70 | +1.89% | 1.5 | 49% |
| P2P, CRACKING | 219 | 68 | +2.81% | 2.6 | 43% |
| not flagged, CRACKING | 1139 | 82 | +1.57% | 2.5 | 46% |
| P2P, BROKEN | 175 | 60 | -0.08% | -0.1 | 52% |
| not flagged, BROKEN | 2185 | 84 | +1.24% | 2.3 | 48% |

## 1. Month-end panel, 2019-2026: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 12385 | 92 | +0.06% | 0.2 | 53% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 1469 | 92 | +1.71% | 2.9 | 50% |
| STRETCHED | 3078 | 92 | -0.35% | -1.0 | 54% |
| NONE | 7838 | 92 | -0.14% | -0.3 | 53% |
| valuation flag (any of the top 3) | 4547 | 92 | +0.28% | 0.8 | 53% |
| run-up only, no valuation flag | 154 | 55 | +5.30% | 2.2 | 49% |

### By trend state (2019-2026), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 913 | 89 | +1.29% | 1.6 | 50% |
| not flagged, INTACT | 2884 | 92 | -0.03% | -0.0 | 54% |
| P2P, STALLING | 87 | 45 | -1.12% | -0.4 | 60% |
| not flagged, STALLING | 379 | 82 | -0.15% | -0.1 | 51% |
| P2P, CRACKING | 257 | 75 | +1.24% | 0.7 | 52% |
| not flagged, CRACKING | 1116 | 88 | -0.24% | -0.4 | 52% |
| P2P, BROKEN | 212 | 81 | +2.05% | 1.7 | 46% |
| not flagged, BROKEN | 3459 | 92 | -0.48% | -0.9 | 52% |

## 1. Month-end panel, all: forward return vs SPY by label

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| all graded | 23294 | 176 | +0.64% | 3.5 | 50% |
| BEYOND PERFECTION | 0 | - | - | - | - |
| PRICED FOR PERFECTION | 2745 | 176 | +2.09% | 5.4 | 48% |
| STRETCHED | 6015 | 176 | +0.17% | 0.7 | 51% |
| NONE | 14534 | 176 | +0.48% | 2.0 | 50% |
| valuation flag (any of the top 3) | 8760 | 176 | +0.68% | 3.1 | 50% |
| run-up only, no valuation flag | 291 | 114 | +4.38% | 2.8 | 48% |

### By trend state (all), PRICED + BEYOND only vs everyone else

| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| P2P, INTACT | 1732 | 173 | +2.13% | 4.1 | 47% |
| not flagged, INTACT | 5933 | 176 | +0.54% | 1.5 | 51% |
| P2P, STALLING | 150 | 80 | -0.04% | -0.0 | 56% |
| not flagged, STALLING | 702 | 152 | +0.79% | 1.0 | 50% |
| P2P, CRACKING | 476 | 143 | +1.99% | 1.8 | 48% |
| not flagged, CRACKING | 2255 | 170 | +0.64% | 1.4 | 49% |
| P2P, BROKEN | 387 | 141 | +1.14% | 1.5 | 49% |
| not flagged, BROKEN | 5644 | 176 | +0.34% | 0.9 | 50% |

## 2. Triggers, 2012-2018

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 318 | 70 | +2.04% | 1.9 | 45% |
| T50, STRETCHED | 682 | 82 | +1.55% | 2.2 | 47% |
| T50, not flagged (control) | 1225 | 81 | +1.13% | 2.2 | 47% |
| T20, PRICED + BEYOND | 417 | 74 | +2.38% | 2.3 | 43% |
| T20, STRETCHED | 893 | 82 | +1.95% | 3.3 | 47% |
| T20, not flagged (control) | 1595 | 82 | +0.73% | 1.8 | 47% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=318) | +0.42% | +5.29% | +9.6% | 26% | -41% / -100% / 19% | -39% / -100% / 13% |
| T50, not flagged (control) (n=1225) | +0.26% | +4.90% | +8.6% | 24% | -50% / -100% / 19% | -57% / -100% / 13% |
| T20, PRICED + BEYOND (n=417) | +1.01% | +6.63% | +9.9% | 31% | -49% / -100% / 18% | -49% / -100% / 12% |
| T20, not flagged (control) (n=1595) | +0.43% | +4.97% | +9.0% | 24% | -52% / -100% / 18% | -59% / -100% / 12% |

## 2. Triggers, 2019-2026

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 392 | 79 | +1.46% | 1.1 | 48% |
| T50, STRETCHED | 653 | 86 | -0.83% | -1.2 | 54% |
| T50, not flagged (control) | 1153 | 90 | +0.21% | 0.3 | 52% |
| T20, PRICED + BEYOND | 501 | 84 | +1.80% | 1.4 | 51% |
| T20, STRETCHED | 845 | 88 | -0.29% | -0.4 | 55% |
| T20, not flagged (control) | 1466 | 91 | -0.16% | -0.3 | 54% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=412) | +0.18% | +5.69% | +10.5% | 34% | -41% / -100% / 20% | -38% / -100% / 17% |
| T50, not flagged (control) (n=1178) | +0.09% | +3.95% | +9.0% | 31% | -30% / -100% / 23% | -24% / -100% / 17% |
| T20, PRICED + BEYOND (n=521) | +0.22% | +5.32% | +10.4% | 35% | -38% / -100% / 24% | -36% / -100% / 18% |
| T20, not flagged (control) (n=1507) | -0.43% | +3.70% | +9.6% | 32% | -31% / -100% / 23% | -26% / -100% / 18% |

## 2. Triggers, all

T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 sessions' lowest close. Both only while above the 200-day.

| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| T50, PRICED + BEYOND | 710 | 149 | +1.73% | 2.0 | 47% |
| T50, STRETCHED | 1335 | 168 | +0.33% | 0.7 | 50% |
| T50, not flagged (control) | 2378 | 171 | +0.65% | 1.4 | 50% |
| T20, PRICED + BEYOND | 918 | 158 | +2.08% | 2.5 | 47% |
| T20, STRETCHED | 1738 | 170 | +0.79% | 1.8 | 51% |
| T20, not flagged (control) | 3061 | 173 | +0.26% | 0.7 | 51% |

| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |
|---|---|---|---|---|---|---|
| T50, PRICED + BEYOND (n=730) | +0.28% | +5.51% | +10.1% | 31% | -41% / -100% / 19% | -39% / -100% / 15% |
| T50, not flagged (control) (n=2403) | +0.18% | +4.44% | +8.8% | 27% | -40% / -100% / 21% | -41% / -100% / 15% |
| T20, PRICED + BEYOND (n=938) | +0.58% | +5.92% | +10.3% | 33% | -43% / -100% / 21% | -42% / -100% / 15% |
| T20, not flagged (control) (n=3102) | +0.01% | +4.36% | +9.2% | 28% | -42% / -100% / 21% | -43% / -100% / 15% |

## 3. By year and by check (month-end panel, mean 63d vs SPY, pooled)

| Year | PRICED for perfection | n | Not flagged | n |
|---|---|---|---|---|
| 2012 | +3.70% | 34 | +1.82% | 1265 |
| 2013 | +5.16% | 138 | +3.77% | 1012 |
| 2014 | +3.25% | 155 | +1.33% | 926 |
| 2015 | +0.63% | 145 | +1.20% | 934 |
| 2016 | +1.68% | 206 | +1.14% | 913 |
| 2017 | +1.43% | 355 | -0.42% | 761 |
| 2018 | +1.35% | 243 | -0.57% | 885 |
| 2019 | +0.15% | 171 | -0.27% | 1007 |
| 2020 | +2.10% | 146 | +2.21% | 993 |
| 2021 | -0.60% | 346 | -1.17% | 759 |
| 2022 | +1.67% | 138 | +2.05% | 1087 |
| 2023 | +0.71% | 188 | -2.10% | 1105 |
| 2024 | +1.90% | 144 | -0.42% | 1152 |
| 2025 | +6.14% | 163 | -0.05% | 1085 |
| 2026 | +3.23% | 173 | -1.95% | 650 |

| Check combination | Obs | Months | Mean 63d vs SPY | t | Share below SPY |
|---|---|---|---|---|---|
| history only | 3977 | 176 | +0.86% | 3.2 | 48% |
| implied growth only | 2396 | 176 | +0.31% | 0.9 | 54% |
| history and implied | 2387 | 175 | +0.82% | 2.5 | 49% |
| valuation + run-up | 489 | 139 | +9.30% | 5.2 | 42% |
| no check at all | 14243 | 176 | +0.42% | 1.7 | 50% |

Share that fell 20% or more within 63 sessions: PRICED for perfection 3.2% of 2745; not flagged 4.0% of 14534.

## 4. The card's exact rules (the routine's BUY / SELL lines), T50 only

Buy the session after the close below the 50-day; a put ~90 days out, strike 5% under the 50-day; sell at the first close above the 20-session high (stop), at/below the lower of the 200-day and 10% under the 50-day (target), or after 42 sessions (time). Return on the premium paid, 5% spread each way, constant volatility (realized x 1.15).

| Period, group | Trades | Mean | Median | Made money | Avg sessions held | Stop / target / time (share, mean) |
|---|---|---|---|---|---|---|
| 2012-2018, PRICED + BEYOND | 318 | -28% | -69% | 20% | 26 | 56% -75% / 12% +214% / 32% -34% |
| 2012-2018, STRETCHED | 682 | -31% | -67% | 21% | 24 | 56% -73% / 16% +142% / 28% -42% |
| 2012-2018, not flagged (control) | 1225 | -33% | -65% | 19% | 25 | 55% -73% / 15% +129% / 30% -40% |
| 2019-2026, PRICED + BEYOND | 397 | -25% | -64% | 23% | 26 | 54% -73% / 18% +141% / 28% -38% |
| 2019-2026, STRETCHED | 657 | -20% | -61% | 27% | 24 | 48% -71% / 21% +127% / 30% -41% |
| 2019-2026, not flagged (control) | 1158 | -18% | -58% | 27% | 24 | 47% -69% / 23% +119% / 29% -41% |
| all, PRICED + BEYOND | 715 | -26% | -66% | 22% | 26 | 55% -74% / 15% +167% / 30% -36% |
| all, STRETCHED | 1339 | -25% | -64% | 24% | 24 | 52% -72% / 18% +133% / 29% -42% |
| all, not flagged (control) | 2383 | -25% | -62% | 23% | 25 | 51% -71% / 19% +123% / 30% -41% |

## Skipped

- ADSK: skipped (0 closes)
- BIIB: skipped (0 closes)
- BRK-B: skipped (0 closes)
- QCOM: skipped (0 closes)
- SNPS: market value from the last filing x price change on 72 month-ends (FMP market-cap history missing)
- VRSK: skipped (0 closes)
- WDAY: skipped (0 closes)

