# Daily report: trading day 2026-12-28 (Monday, session 19 of December)

*Written by the 15:16 ET run (20:16Z, prompt v22), the first run at or after 2:15 pm CT. The decision-window run (15:20-15:52 ET) amends it if the sleeves trade.*

**Today in one line:** QQQ **678.30, −0.37%** (prior close 680.84), still under its 200-day average (688.96). SPY 738.84, −0.19%. SOXX 142.07, +0.22%, also under its 200-day (163.55). The sleeves are **+0.04%** on **$3,887.38**, mostly cash.

**Agent orders today: none so far.** No sleeve rule has fired an order.

## Sleeves (as of 20:16Z; swing sleeves are decided in the 15:20-15:52 ET window)
- **SWING_Q (QLD, 33% of base):** flat. QQQ is under its 200-day, so neither dip rule can buy, and today is not a turn-of-the-month day. The window run confirms.
- **SWING_M (24%, 2.4% a pick):** five names held, about $432 in total, all bought on the IBS rule (price near the low of its day's range). Keep or sell is decided in the window.

| Name | Shares | Cost | Now | Today | P/L |
|---|---|---|---|---|---|
| TGT (since 12-21) | 0.540408 | $159.62 | $162.41 | +2.8% | +$1.51 |
| VLO (since 12-24) | 0.235340 | $366.83 | $365.70 | +0.0% | −$0.27 |
| CRWD (since 12-24) | 0.333394 | $258.91 | $258.48 | −0.4% | −$0.14 |
| PANW (since 12-24) | 0.173176 | $498.51 | $499.59 | −0.3% | +$0.19 |
| AMD (since 12-24) | 0.178896 | $482.57 | $479.97 | −0.2% | −$0.47 |

  Not held: MRNA (232.08, −7.5% today; sold Thursday at 252.39), MPC, MU, DELL, WDC.
- **BBW (20%):** NVDL flat, 11.73 (+0.5%). No signal on any candle through the one that closed at 15:15 ET. Weekly search done this morning: only NVDL (live), NVDU and NVDA pass. NVDU and NVDA have been waiting for Ryan's yes or no since 11-02; both follow the same stock as NVDL.
- **LEVX (10%, live, sleeve $369.30):** nothing held overnight, so nothing to sell this morning. The TQQQ DAY check was off every half hour from 10:00 to 15:00 ET (it needed a close above at least 54.49; TQQQ is 53.90). The NIGHT decision is at 15:46 ET. With QQQ and SOXX both under their 200-day averages, both weights stay 0 unless that changes.
- **PCS (13%, live):** no position. Next entry 2027-01-19. The 13% is in cash.
- **Legacy book:** closed 2026-10-14. **Options:** none open in the account.

## Capital and drawdown (20:16Z)
- Total value **$3,887.38**, cash $3,455.00. Cash is $100 higher than Thursday because of a deposit; the broker still lists $100 as pending. Ryan's own positions: **none**, so sleeve money = **$3,887.38**. Base $3,693.01, reserve $194.37, deployable **$3,260.63**.
- Sleeve index 0.948128 against a high-water mark of 1.022029 (2026-10-09): **−7.23%**. That is **$535.08** of further sleeve loss before the −20% notice and **$744.60** before the −25% halt. Action: none.
- Realized equity P/L, all time (broker): **+$149.26**; today $0.

| | Sleeves | QQQ |
|---|---|---|
| Today | +0.04% | −0.37% |
| December to date | +3.94% | +3.06% |
| Since 2026-09-30 | −5.19% | −8.30% |

## Weekly scorecard (taken at 10:31 ET, closes from the broker)
Last week: 4 closes, 3 wins, −$2.57. Since the start:

| Sleeve | Closes | Win rate | Win rate needed to break even | Realized |
|---|---|---|---|---|
| SWING_Q | 8 | 62.5% | 39.1% | +$78.68 |
| SWING_M | 74 | 71.6% | 62.6% | +$55.22 |
| BBW NVDL | 2 | 0% | n/a | −$5.59 |
| LEVX | 8 | 62.5% | 55.7% | +$7.37 |
| PCS | 0 | n/a | n/a | $0 |

It includes a few sleeve closes Ryan made himself (11-20 and 12-02). BBW, LEVX and PCS have too few trades to judge.

## Growth paper (no real orders)
5 names, cost $252.17, value **$264.35 (+4.8%)**: ANET +29.6%, NET +8.3%, SNOW +2.1%, LLY −2.1%, CRWD −5.1%. Monday's exit check found no reason to sell any of them.

## What's next
- **12-29 and 12-30:** normal sessions, not turn of the month.
- **Turn of the month:** starts Thursday 12-31 and runs through the first 3 sessions of January. It turns on QLD and every SWING_M pick, whatever the 200-day averages say.
- **First session of January:** new SWING_M picks, the BBW monthly review and the growth scorecard.
- **For an interactive session (not urgent):** one BBW test, `test_backtest_reproduces`, fails because the price cache now runs past the period it was written for. The trading rules are unchanged and the live-path test passes.
