# Option scout: is our probability right, and does it find edge?

Run 2026-12-07 by `option_scout_backtest.py`. Panel: 229 symbols, 2008-01-02 to 2026-12-07. Fit on data through 2018-12-31; every number below is out of sample (2019 onward) unless it says otherwise.

## 1. Volatility blend fitted per horizon (2010-2018)

| Horizon (sessions) | EWMA 0.94 | Last 3 months | Last year |
|---|---|---|---|
| 10 | 0.75 | 0.05 | 0.20 |
| 21 | 0.60 | 0.15 | 0.25 |
| 42 | 0.60 | 0.10 | 0.30 |
| 63 | 0.60 | 0.05 | 0.35 |

## 2. Calibration out of sample: stated chance of finishing above a strike vs what happened

Brier score: lower is better. 'Plain normal' = a bell curve on the last month's volatility, the textbook model most probability-of-profit numbers use.

| Horizon | Windows | Strike set | Brier, our model | Brier, plain normal |
|---|---|---|---|---|
| 10 | 680,490 | +-2 sigma, no earnings | 0.1179 | 0.1197 |
| 10 | 116,622 | +-2 sigma, spans earnings | 0.1651 | 0.1672 |
| 10 | 531,408 | +-5/10/15% | 0.0810 | 0.0825 |
| 21 | 547,821 | +-2 sigma, no earnings | 0.1188 | 0.1208 |
| 21 | 245,106 | +-2 sigma, spans earnings | 0.1468 | 0.1486 |
| 21 | 528,618 | +-5/10/15% | 0.1235 | 0.1255 |
| 42 | 303,822 | +-2 sigma, no earnings | 0.1179 | 0.1207 |
| 42 | 480,762 | +-2 sigma, spans earnings | 0.1347 | 0.1362 |
| 42 | 523,056 | +-5/10/15% | 0.1623 | 0.1653 |
| 63 | 88,317 | +-2 sigma, no earnings | 0.1157 | 0.1209 |
| 63 | 686,376 | +-2 sigma, spans earnings | 0.1289 | 0.1303 |
| 63 | 516,462 | +-5/10/15% | 0.1814 | 0.1847 |

Reliability at 21 sessions (stated chance -> how often it happened):

| Stated | Cases | Our model said | Happened | Plain normal said | Happened |
|---|---|---|---|---|---|
| 0%-5%  | 60,869 | 2.0% | 2.1% | 2.3% | 3.4% |
| 5%-15%  | 60,869 | 6.2% | 6.1% | 9.5% | 9.6% |
| 15%-30%  | 60,869 | 17.2% | 16.0% | 22.3% | 22.9% |
| 30%-50%  | 60,869 | 37.0% | 34.3% | 33.2% | 32.7% |
| 50%-70%  | 60,869 | 59.5% | 56.2% | 56.3% | 62.8% |
| 70%-85%  | 60,869 | 78.0% | 74.8% | 77.7% | 82.9% |
| 85%-95%  | 60,869 | 89.2% | 87.5% | 90.5% | 92.1% |
| 95%-100%  | 121,738 | 96.6% | 95.7% | 97.7% | 96.8% |
| 0%-5% (earnings) | 12,276 | 3.4% | 5.5% | 2.3% | 7.8% |
| 5%-15% (earnings) | 33,650 | 9.6% | 9.7% | 9.4% | 16.8% |
| 15%-30% (earnings) | 31,062 | 22.2% | 20.5% | 22.6% | 31.0% |
| 30%-50% (earnings) | 32,843 | 39.5% | 38.0% | 32.0% | 39.1% |
| 50%-70% (earnings) | 34,437 | 59.7% | 58.4% | 55.9% | 61.6% |
| 70%-85% (earnings) | 35,800 | 77.7% | 76.9% | 77.4% | 77.2% |
| 85%-95% (earnings) | 42,724 | 90.4% | 89.0% | 90.6% | 87.3% |
| 95%-100% (earnings) | 22,314 | 96.6% | 95.0% | 97.7% | 93.2% |

## 2b. After a dip in an uptrend (RSI(2) < 10 above the 200-day), out of sample

The swing sleeves' tested entry. Does knowing the stock just dipped change the odds? Mean Z = the average return in forecast-sigma units (0 = no drift).

| Horizon | Dip windows (test) | Mean Z, train dips | Mean Z, train all | Mean Z, test dips | Brier, dip shape | Brier, ordinary shape |
|---|---|---|---|---|---|---|
| 10 | 20,278 | +0.174 | +0.110 | +0.040 | 0.1276 | 0.1274 |
| 21 | 16,512 | +0.240 | +0.159 | +0.047 | 0.1247 | 0.1237 |
| 42 | 8,952 | +0.295 | +0.232 | +0.118 | 0.1219 | 0.1212 |
| 63 | 2,739 | +0.311 | +0.278 | +0.289 | 0.1163 | 0.1164 |

Live model: no dip shape is used. It did not beat the ordinary shape out of sample by at least 1% at any horizon, so a dip is priced like any other day.

## 3. The edge test on REAL option prices: selling SPY puts, 106 monthly cycles x 5 strikes

Each put sold at its real closing price at entry and held to expiry (costs as in options_backtest.py). Grouped by what OUR model said the sale was worth at entry.

| Model expected profit at entry | Puts | Avg real P/L per put | Win rate | Model chance it ends in the money | Actually ended in the money | VIX-implied chance in the money |
|---|---|---|---|---|---|---|
| Model says sell (EV > 0) | 509 | $85.13 | 89.8% | 14.0% | 13.8% | 20.0% |
| Model says do not (EV <= 0) | 21 | $501.21 | 100.0% | 31.7% | 4.8% | 37.7% |
| Passes every scout test (pop 60-95%, stressed EV > 0) | 163 | $98.21 | 84.7% | 21.7% | 22.1% | 31.5% |
| Fails at least one scout test | 367 | $103.14 | 92.6% | 11.7% | 9.5% | 15.9% |

| Model EV quintile | Puts | Avg model EV | Avg real P/L | Real P/L per $1,000 of margin |
|---|---|---|---|---|
| 1 | 106 | $4.62 | $192.91 | $5.33 |
| 2 | 106 | $53.62 | $113.41 | $2.78 |
| 3 | 106 | $84.87 | $-6.41 | $0.11 |
| 4 | 106 | $138.82 | $177.13 | $2.95 |
| 5 | 106 | $287.20 | $31.07 | $-1.11 |

z = 0: model EV $147.72, real P/L $202.91, model P(ITM) 40.5%, VIX P(ITM) 50.0%, actual 34.9% (n=106)

z = 0.5: model EV $148.57, real P/L $132.39, model P(ITM) 19.9%, VIX P(ITM) 30.7%, actual 16.0% (n=106)

z = 1.0: model EV $121.19, real P/L $87.88, model P(ITM) 8.6%, VIX P(ITM) 15.2%, actual 10.4% (n=106)

z = 1.5: model EV $88.43, real P/L $53.35, model P(ITM) 3.4%, VIX P(ITM) 5.9%, actual 4.7% (n=106)

z = 2.0: model EV $63.22, real P/L $31.58, model P(ITM) 1.4%, VIX P(ITM) 1.7%, actual 0.9% (n=106)

## 3b. Where our chance of profit stops being trustworthy

The same puts grouped by OUR chance the sale makes money. Above 95% the outcome is decided in the far tail, where the model has least data; this is why the scout lists nothing rated above 95%.

| Our chance of profit | Puts | Model chance it ends in the money | Actually ended in the money | VIX-implied | Avg real P/L per put | Worst put |
|---|---|---|---|---|---|---|
| 60%-85% | 160 | 34.3% | 27.5% | 43.4% | $211.17 | $-8,564 |
| 85%-95% | 146 | 12.2% | 12.3% | 19.9% | $93.60 | $-7,864 |
| 95%-99% | 161 | 3.1% | 4.3% | 6.1% | $70.35 | $-6,959 |
| 99%-100% | 63 | 0.7% | 3.2% | 2.3% | $-78.08 | $-6,061 |

Small samples, and the puts in one month move together: read the bands as direction, not precision.
