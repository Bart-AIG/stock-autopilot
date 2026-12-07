# Option scout: is our probability right, and does it find edge?

Run 2026-12-07 by `option_scout_backtest.py`. Panel: 5 symbols, 2000-01-03 to 2026-11-25. Fit on data through 2018-12-31; every number below is out of sample (2019 onward) unless it says otherwise.

## 1. Volatility blend fitted per horizon (2010-2018)

| Horizon (sessions) | EWMA 0.94 | Last 3 months | Last year |
|---|---|---|---|
| 10 | 0.80 | 0.00 | 0.20 |
| 21 | 0.75 | 0.00 | 0.25 |
| 42 | 0.70 | 0.00 | 0.30 |
| 63 | 0.60 | 0.00 | 0.40 |

## 2. Calibration out of sample: stated chance of finishing above a strike vs what happened

Brier score: lower is better. 'Plain normal' = a bell curve on the last month's volatility, the textbook model most probability-of-profit numbers use.

| Horizon | Windows | Strike set | Brier, our model | Brier, plain normal |
|---|---|---|---|---|
| 10 | 17,811 | +-2 sigma, no earnings | 0.1130 | 0.1159 |
| 10 | 11,874 | +-5/10/15% | 0.0488 | 0.0494 |
| 21 | 17,685 | +-2 sigma, no earnings | 0.1122 | 0.1182 |
| 21 | 11,790 | +-5/10/15% | 0.0901 | 0.0937 |
| 42 | 17,505 | +-2 sigma, no earnings | 0.1109 | 0.1218 |
| 42 | 11,670 | +-5/10/15% | 0.1280 | 0.1402 |
| 63 | 17,325 | +-2 sigma, no earnings | 0.1054 | 0.1207 |
| 63 | 11,550 | +-5/10/15% | 0.1438 | 0.1669 |

Reliability at 21 sessions (stated chance -> how often it happened):

| Stated | Cases | Our model said | Happened | Plain normal said | Happened |
|---|---|---|---|---|---|
| 0%-5%  | 3,930 | 2.2% | 4.1% | 2.2% | 3.4% |
| 15%-30%  | 1,965 | 16.3% | 18.4% | 22.6% | 33.5% |
| 30%-50%  | 1,965 | 37.7% | 43.9% | 31.9% | 41.1% |
| 50%-70%  | 1,965 | 60.0% | 65.4% | 55.7% | 68.6% |
| 70%-85%  | 1,965 | 76.2% | 80.4% | 77.4% | 86.4% |
| 85%-95%  | 3,930 | 91.4% | 93.4% | 90.6% | 93.9% |
| 95%-100%  | 1,965 | 97.5% | 97.9% | 97.8% | 97.7% |

## 2b. After a dip in an uptrend (RSI(2) < 10 above the 200-day), out of sample

The swing sleeves' tested entry. Does knowing the stock just dipped change the odds? Mean Z = the average return in forecast-sigma units (0 = no drift).

| Horizon | Dip windows (test) | Mean Z, train dips | Mean Z, train all | Mean Z, test dips | Brier, dip shape | Brier, ordinary shape |
|---|---|---|---|---|---|---|
| 10 | 631 | +0.275 | +0.084 | +0.159 | 0.1387 | 0.1398 |
| 21 | 625 | +0.296 | +0.118 | +0.376 | 0.1171 | 0.1215 |
| 42 | 604 | +0.345 | +0.183 | +0.602 | 0.1217 | 0.1291 |
| 63 | 601 | +0.369 | +0.225 | +0.650 | 0.1073 | 0.1131 |

## 3. The edge test on REAL option prices: selling SPY puts, 106 monthly cycles x 5 strikes

Each put sold at its real closing price at entry and held to expiry (costs as in options_backtest.py). Grouped by what OUR model said the sale was worth at entry.

| Model expected profit at entry | Puts | Avg real P/L per put | Win rate | Model chance it ends in the money | Actually ended in the money | VIX-implied chance in the money |
|---|---|---|---|---|---|---|
| Model says sell (EV > 0) | 486 | $75.62 | 89.7% | 13.9% | 13.4% | 19.2% |
| Model says do not (EV <= 0) | 44 | $388.86 | 95.5% | 30.6% | 13.6% | 37.0% |
| Passes every scout test (pop >= 60%, stressed EV > 0) | 315 | $20.28 | 90.2% | 10.5% | 12.1% | 15.9% |
| Fails at least one scout test | 215 | $220.79 | 90.2% | 22.3% | 15.3% | 27.7% |

| Model EV quintile | Puts | Avg model EV | Avg real P/L | Real P/L per $1,000 of margin |
|---|---|---|---|---|
| 1 | 106 | $-14.46 | $190.89 | $5.64 |
| 2 | 106 | $42.16 | $66.06 | $1.92 |
| 3 | 106 | $74.62 | $63.45 | $1.19 |
| 4 | 106 | $120.19 | $188.38 | $3.39 |
| 5 | 106 | $259.05 | $-0.68 | $-2.08 |

z = 0: model EV $109.80, real P/L $202.91, model P(ITM) 39.9%, VIX P(ITM) 50.0%, actual 34.9% (n=106)

z = 0.5: model EV $119.41, real P/L $132.39, model P(ITM) 21.4%, VIX P(ITM) 30.7%, actual 16.0% (n=106)

z = 1.0: model EV $107.02, real P/L $87.88, model P(ITM) 9.6%, VIX P(ITM) 15.2%, actual 10.4% (n=106)

z = 1.5: model EV $83.51, real P/L $53.35, model P(ITM) 3.9%, VIX P(ITM) 5.9%, actual 4.7% (n=106)

z = 2.0: model EV $61.80, real P/L $31.58, model P(ITM) 1.5%, VIX P(ITM) 1.7%, actual 0.9% (n=106)
