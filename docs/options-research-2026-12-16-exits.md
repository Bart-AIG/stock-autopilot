# Options: the income-guide exit rules, tested (2026-12-16)

**Asked by Ryan, live turn 2026-12-16:** he shared "How to Trade Options to Make Consistent Income"
(@MikeTheTrader, 8 pages) and asked whether to add its method. Its trade is the one tested on
2026-11-13 (`docs/options-research-2026-11-13.md`): a ~27-delta put credit spread, 30-45 days
out. What it adds is management: take profit at half the credit, stop at 2x the credit, close
before the final week, sell when implied volatility is high against its own year. Section 6.3 of
the 2026-11-13 document listed exits before expiration as untested. Code: `options_exits_test.py`.

## How

Same 106 monthly SPY cycles (2017-12 to 2026-10), same real entry prices, same cost model, same
$5-wide spread short z = 0.5. **The daily marks between entry and expiration are modelled**: each
leg re-priced at every SPY close with Black-Scholes at its own entry implied volatility times
VIX(t) / VIX(entry). The pull kept entry prices only. Entry and expiration values are real.
Exits are checked at daily closes. After an early exit the money waits for the next monthly entry.

## Results (per spread, per month, modelled cost)

| Rules | Trades | Win % | Avg P/L | Avg loss | Worst | t | 5% at risk: CAGR / max DD | 20% at risk |
|---|---|---|---|---|---|---|---|---|
| Hold to expiration (2026-11-13) | 106 | 84.9 | +$15.0 | -$385 | -$465 | 0.90 | 2.0% / -12% | 4.1% / -45% |
| Take profit at 50% | 106 | 92.5 | +$16.2 | -$434 | -$465 | 1.32 | 2.3% / -10% | 7.2% / -39% |
| Stop at 2x credit | 106 | 81.1 | +$22.4 | -$253 | -$423 | 1.62 | 3.1% / -13% | 10.4% / -46% |
| 50% profit + 2x stop | 106 | 89.6 | +$20.2 | -$256 | -$415 | 2.10 | 2.9% / -7% | 10.8% / -25% |
| **50% profit + 2x stop + close at 7 days** | 106 | 87.7 | **+$21.3** | -$191 | -$338 | **2.46** | 3.1% / -7% | 11.8% / -25% |
| Same, close at 14 days | 106 | 79.2 | +$16.0 | -$109 | -$264 | 2.16 | 2.3% / -9% | 8.8% / -33% |
| Guide's full set, only when VIX rank >= 30% | 27 | 74.1 | -$1.8 | -$186 | -$338 | -0.06 | -0.1% / -5% | -0.9% / -23% |
| Hold to expiration, VIX rank >= 30% | 27 | 77.8 | -$4.5 | -$366 | -$465 | -0.13 | -0.3% / -14% | -2.6% / -52% |
| Hold to expiration, VIX rank < 30% | 79 | 87.3 | +$21.7 | -$396 | -$455 | 1.24 | 2.3% / -13% | 6.9% / -48% |

At twice the modelled cost the best set makes +$14.9 a spread (t 1.64); holding makes +$9.7 (t 0.57).

## What it says

1. **The management rules help, mostly through the stop.** The average loss falls from -$385 to
   -$191 and the worst month from -$465 to -$338. P/L per spread rises about 40%, and the drawdown
   at 20% of capital at risk halves (-45% to -25%).
2. **"Sell when IV rank is high" was backwards here.** Entries with the VIX in the top 70% of its
   year lost money under every rule set; low-VIX-rank entries made all of it. Same direction as the
   2026-11-13 dip split. 27 trades: a description, not a rule.
3. **At the guide's own sizing (1% to 5% of the account at risk) the strategy makes about 1% to
   3% a year.** It is an overlay, not an engine.
4. **Limits.** The marks are modelled, the best of seven rule sets was picked after the fact
   (t = 2.46 overstates the evidence), stops are filled at the close (real gaps and stress-widened
   spreads are worse), and there is no re-entry after an early exit.

## Fit (2026-12-16)

| Account | Size | One $5 spread at risk | Guide's 1-5% rule allows |
|---|---|---|---|
| Agent (sleeve money) | $3,637 | about $413 = 11% | $36 to $182: not one spread |
| Joint | about $86,000 of stock | under 1% | 2 to 10 spreads, but no options approval (2026-11-13) and already long tech |

Not added. Before any real money: pull real daily marks for the 106 cycles after the bell (about
1.2 million tokens) to confirm the exit result, then paper-trade it. Opening any options sleeve
needs a live Ryan turn.
