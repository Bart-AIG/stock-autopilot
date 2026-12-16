# PCS sleeve: one SPY put credit spread a month (built 2026-12-16)

**Authority:** Ryan, live turn 2026-12-16, *"We can just do it on the agentic account"*. That came after the review of a
premium-selling income guide, which found that its exit rules helped on our 106 real SPY cycles but that the trade did
not fit inside the guide's 1-5% sizing rule. Code `pcs.py`, tests `test_pcs.py`, state `pcs_state.json`, routine
duties `docs/routine-prompt-v22.md`.

## The rules (every one is a formula in pcs.py)

| Rule | Value | Source |
|---|---|---|
| Entry day | the first session after each monthly expiration (3rd Friday, or the session before it if that Friday is a holiday) | options_backtest.py |
| Entry time | the decision window, 15:20-15:52 ET (12:20-12:52 ET on an early close) | the backtest used that day's close |
| Expiration | the next monthly expiration, 25 to 35 days out | options_backtest.py |
| Short strike | round(SPY x (1 - 0.5 x VIX/100 x sqrt(days/365))), about 27 delta | options_backtest.py (reproduced on all 106 cycles) |
| Long strike | short - $5 | options_backtest.py |
| Size | floor(13% of the base / max loss of one spread); 1 spread at today's sleeve money, 2 from about $6,500 | Ryan's decision, 2026-12-16 |
| Take profit | spread mid at or below 50% of the entry mid credit | options_exits_test.py |
| Stop | spread mid at or above 3x the entry mid credit (a loss of 2x) | options_exits_test.py |
| Time | close with 7 or fewer calendar days left | options_exits_test.py |
| Checked | once a session, in the decision window, from the session after entry | options_exits_test.py (daily closes) |

No stop orders at the broker, no rolling, no adjusting, no re-entry inside a cycle, no VIX or trend filter. A missed
entry day is a missed month. The PCS legs are never passed to `options_grade.exit_check()`: pcs.py is their only exit.

## Funding

13% of the base, taken from SWING_Q (40% to 33%) and SWING_M (30% to 24%, so 2.4% of the base per pick instead of
3%), Ryan's choice on 2026-12-16. `test_weights_fit_the_base` still sums to 100%. At $3,640 of
sleeve money the budget is $450, and one spread's max loss is about $395 to $415.

## Evidence and its limits

| $5 spread, short z = 0.5, 106 monthly cycles 2017-12 to 2026-10 | Avg P/L | t | Worst | 13% of money at risk, rest in cash |
|---|---|---|---|---|
| Hold to expiration, real entry and expiry prices | +$15.0 | 0.90 | -$465 | 3.9%/yr, -30% |
| 50% profit + 2x stop + 7 days, modelled daily marks | +$21.3 | 2.46 | -$338 | 7.9%/yr, -17% |
| Same, at twice the cost assumption | +$14.9 | 1.64 | -$371 | 5.2%/yr, -18% |

For scale: the same 13% of the base earning the swing sleeves' tested 28.8% a year (2019-26) adds about 3.7% a year
to the account. On these numbers PCS is a second source of return of about the same size, not a bigger one, and it
loses in the same selloffs.

1. **The daily marks between entry and expiration are modelled** (Black-Scholes, entry IV scaled by the VIX). The
   real-price check (below) replaces them.
2. **The exit set was the best of seven,** chosen after seeing the results.
3. **Narrower spreads fail on costs** (tested 2026-12-16, same method): $1 wide lost money, $2 wide made +$5.6 a month
   (t 1.43) and lost at twice the cost, $3 wide made +$11.2 (t 2.04). That is why the sleeve uses $5 and sizes by
   weight instead of shrinking the spread.
4. **Live crossing costs are wider than the model.** On 2026-12-16 the Jan-15 667/662 legs quoted 10 to 23 cents wide,
   against the model's 7 to 8 cents. A two-leg order worked at the net mid is the plan; `pcs.py score` measures the
   real cost on every trade and reports to Ryan if, after 6 live trades, it averages more than twice the model's.
5. **It is not diversification.** At entry the spread behaves like about 3 shares of SPY (about $2,100 at $692),
   capped at the max loss, and it loses in the same selloffs as QLD, TQQQ and SOXL.

## Execution (proved by the broker)

- A two-leg SPY put credit spread reviewed clean on 2026-11-13 and again on 2026-12-16: no alerts, $500 collateral,
  $0.04 fees. A multi-leg PLACE was rejected on 2026-08-24 ("not supported in agentic accounts yet"); the tool
  description now says it is supported. The first entry finds out.
- If the two-leg order is refused, the routine legs in: long first, then the short only after a review shows it
  margined as a spread (collateral at or below $500 a spread, no alerts). Out: short first. This order of legs was
  proved with real fills on 2026-08-26 (CLAUDE.md, HARD RULE 8).
- An early assignment on the short put is unlikely under these rules (it is closed at a 2x loss or 7 days out) but
  not impossible on a gap; Robinhood would then deliver 100 SPY shares per contract against a small account. The
  routine reports it to Ryan at once.

## Go-live

Two locks, as for every sleeve: `pcs_state.json` status `"live"` (with `pcs.W_PCS` above 0), and the routine
running prompt v22. Paper mode does every step and places nothing. Only an interactive session with a live Ryan
turn changes the status.

**Status: LIVE from the 2026-12-21 entry (Ryan, live turn 2026-12-16: *"Live Monday regardless"*).** He chose
not to wait for the real-price check. The second lock still holds: no spread is opened until a run's own line-1
stamp reads v22, so prompt v22 must be pasted before 15:20 ET on Monday 2026-12-21 or that month is missed.

**The real-price check:** pull Robinhood's daily bars for the short and long legs of all 106 cycles (expired
contracts, `get_option_historicals`), about 7 minutes and up to 1.2 million tokens. Run it only after the bell or
on a weekend (CLAUDE.md, usage incident 2026-11-13). Then rerun the exit test on real marks. Since the sleeve is
live regardless, the result goes to Ryan as information: if real marks erase the exit rules' gain, he decides whether
to set the sleeve back to paper.

## Automatic actions

None of its own. The sleeve-wide drawdown halt (`capital.py`, -25%) stops new entries; exits always run. The
standing ban applies: no unattended run adds a filter or changes a parameter.
