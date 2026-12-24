# Exit backtest part 2 — SWING_M profit exit on real intraday prices — run 2026-12-24 04:49Z

Period 2019-01-02 → 2026-12-23. Cells are CAGR / max drawdown. Formula and K values unchanged from part 1 (exit_results.md). 'True intraday' = checks at 09:35 … 15:00 on 5-minute bars and the close decision at 15:50 for every variant; 'daily proxy' = part 1's method.

**QQQ:** full 21.1% / -35.1% · 2019–22 15.3% / -35.1% · 2023–26 27.5% / -22.8%

## SWING_M alone

| Variant | Full (true intraday) | 2019–22 | 2023–26 | Full (daily proxy) | Trades (true intraday, 1x) |
|---|---|---|---|---|---|
| BASE (current rules) | 18.9% / -34.7% | 19.0% / -27.5% | 19.4% / -34.7% | 24.9% / -29.7% | 2323 trades, win 64%, avg +1.43%, avg win +4.67% / loss -4.25%, hold 4.7d, exits rule/profit/loss 2323/0/0 |
| profit K=2 | 18.2% / -27.0% | 18.5% / -23.4% | 18.4% / -27.0% | 21.8% / -26.4% | 2837 trades, win 72%, avg +1.16%, avg win +3.12% / loss -3.93%, hold 3.2d, exits rule/profit/loss 1344/1493/0 |
| profit K=3 | 19.2% / -30.2% | 20.1% / -24.2% | 18.9% / -30.2% | 22.8% / -27.1% | 2592 trades, win 69%, avg +1.28%, avg win +3.74% / loss -4.20%, hold 3.8d, exits rule/profit/loss 1757/835/0 |
| profit K=4 | 19.5% / -32.1% | 19.4% / -24.2% | 20.1% / -32.1% | 21.6% / -27.0% | 2472 trades, win 66%, avg +1.33%, avg win +4.17% / loss -4.19%, hold 4.2d, exits rule/profit/loss 2006/466/0 |
| profit K=5 | 19.2% / -33.7% | 20.2% / -24.2% | 18.8% / -33.7% | 23.5% / -26.7% | 2406 trades, win 65%, avg +1.35%, avg win +4.32% / loss -4.22%, hold 4.4d, exits rule/profit/loss 2132/274/0 |

## Portfolio: 70% SWING_Q (current rules) + 30% SWING_M (variant), true intraday

| SWING_M variant | Full | 2019–22 | 2023–26 |
|---|---|---|---|
| BASE (current rules) | 26.3% / -24.8% | 22.4% / -24.8% | 30.7% / -18.4% |
| profit K=2 | 26.0% / -24.3% | 22.4% / -24.3% | 30.3% / -17.0% |
| profit K=3 | 26.3% / -25.1% | 22.7% / -25.1% | 30.5% / -17.6% |
| profit K=4 | 26.4% / -25.1% | 22.5% / -25.1% | 30.9% / -18.1% |
| profit K=5 | 26.3% / -25.0% | 22.7% / -25.0% | 30.5% / -18.4% |

## Walk-forward — chosen on 2019–22, scored on 2023–26 (SWING_M, true intraday)

| Choice rule | Variant | 2019–22 | 2023–26 (unseen) | BASE 2023–26 |
|---|---|---|---|---|
| Best return / drawdown (MAR) | profit K=5 | 20.2% / -24.2% | 18.8% / -33.7% | 19.4% / -34.7% |
| Best CAGR | profit K=5 | 20.2% / -24.2% | 18.8% / -33.7% | 19.4% / -34.7% |

## Yearly, SWING_M (true intraday)

| Variant | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| BASE (current rules) | +2.1% | +45.2% | +20.9% | +10.5% | +11.6% | +15.8% | +19.5% | +28.6% |
| profit K=2 | +14.5% | +34.0% | +18.5% | +7.9% | +9.2% | +18.3% | +25.9% | +18.0% |
| profit K=3 | +16.6% | +37.9% | +20.4% | +6.2% | +12.7% | +14.4% | +25.9% | +20.4% |
| profit K=4 | +12.8% | +40.0% | +16.9% | +9.0% | +16.0% | +15.0% | +25.2% | +21.7% |
| profit K=5 | +14.8% | +43.6% | +15.8% | +8.0% | +15.7% | +13.8% | +22.8% | +20.2% |

## Data log

- pick-days with 5-minute bars: 18841/20060 (94%); the rest use the daily-bar proxy
- AAPL 5min 2019-12-02: None
- AAPL 5min 2019-12-09: None
- AAPL 5min 2019-12-16: None
- AAPL 5min 2020-05-04: None
- AAPL 5min 2020-05-11: None
- AAPL 5min 2020-05-18: None
- AAPL 5min 2020-12-28: None
- AAPL 5min 2021-01-04: None
- AAPL 5min 2021-01-11: None
- ABBV 5min 2022-04-01: None
- ABBV 5min 2022-04-08: None
- ABBV 5min 2023-01-30: None
- ABT 5min 2019-01-02: None
- ABT 5min 2019-01-09: None
- ADBE 5min 2019-01-02: None
- ADBE 5min 2019-01-09: None
- ADI 5min 2026-11-02: None
- ADI 5min 2026-11-09: None
- ADI 5min 2026-11-16: None
- ADP 5min 2019-04-05: None
- ADP 5min 2019-04-12: None
- ADP 5min 2019-04-19: None
- ADSK 5min 2019-02-01: None
- ADSK 5min 2019-02-08: None
- ADSK 5min 2019-02-15: None
- ALGN 5min 2020-11-02: None
- ALGN 5min 2020-11-09: None
- ALL 5min 2024-08-01: None
- ALL 5min 2024-08-08: None
