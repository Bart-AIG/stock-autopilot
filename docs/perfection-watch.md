# Perfection watch: names priced to perfection or beyond, and the levels to bet against them

Ryan, live turn 2026-12-01: *"Lets develop a scheduled task to identify which stock names are priced
to perfection or beyond. So we can determine price levels to be short or have puts on them."*

Advisory only. A GitHub Actions job (`.github/workflows/perfection-watch.yml`), no Claude usage, no
broker connection, no orders. Code `perfection.py` (engine, pure functions), `perfection_watch_run.py`
(the job), tests `test_perfection.py`. Evidence `perfection_results.md`, written by
`perfection_backtest.py` from the same engine. Report `perfection_watch_report.md`, state
`perfection_watch.json`.

## What "priced to perfection" means

Five checks per name, each yes / no / not measurable:

| Check | Yes when | Source |
|---|---|---|
| H history | valued 25%+ above its own 10-year multiples (valuation.py EXPENSIVE), MED/HIGH confidence | FMP statements |
| I implied growth | a reverse DCF on P/FCF (9% cost of equity, 10 years, then 3%) needs FCF growth 5+ points above the larger of its 5-year revenue CAGR and next year's consensus revenue growth; with no usable FCF, EV/Sales of 20 or more | FMP |
| F forward | 10%+ above next year's consensus x its own 5-year multiples (valuation.forward_target), MED/HIGH confidence | FMP estimates |
| S Street | at or above the consensus 12-month analyst target | FMP price-target consensus |
| R run-up | +100% in 12 months, or 40%+ above its 200-day average | prices |

A label needs a valuation reason (H or I). A run-up, or a price above the analysts, is not by itself
"priced to perfection".

- **BEYOND PERFECTION**: a valuation reason, and either above the highest analyst target or 4+ checks.
- **PRICED FOR PERFECTION**: a valuation reason and 2 or 3 checks.
- **STRETCHED**: one valuation check only.

Reverse-DCF anchor points (9% / 10 years / 3%): P/FCF 13.7 prices in 0% growth, 20 = 5%, 30 = 10%,
50 = 17%, 80 = 23%, 150 = 32%.

## The price levels

The label says the price needs everything to go right. It does not say when the price will turn,
and expensive stocks keep rising for years. So each listed name carries levels from its own chart:

- **Trigger**: a CLOSE below the 50-day average. Until then the trend is against a short or a put.
- **Alt trigger**: a close below the lowest close of the prior 20 sessions (earlier, noisier).
- **Invalidation**: a close back above the 20-session high. The bet is wrong; step aside.
- **Objectives**: the 200-day average, then the analyst consensus, the forward target and the
  own-history fair value, whichever sit below the price, nearest first.
- **Trend state** at the last close: INTACT (above a rising 50-day), STALLING (above a falling
  50-day), CRACKING (below the 50-day, above the 200-day: the turn this watch waits for), BROKEN
  (below the 200-day: the move is under way and a new bet is late; the 2026-08-10 ZTS put lesson).

## When it runs and when it pushes

- After every Bottom watch run (so after every on-time Stock Report run). The first run after a
  close re-grades the whole universe (report universe + joint holdings + sleeve picks, about 220
  names, about 15 minutes of FMP calls). Every other run re-quotes only the listed names.
- Pushes: the first reading; a name newly PRICED or BEYOND; a listed name trading below its trigger
  (heads-up, once per name per day); a listed name closing below it (high priority); a name dropping
  off the list; a Monday digest.

## Tags and what they mean for Ryan

- `HELD joint`: Ryan owns it in the joint account. The question is trim or protect, not short.
- `SLEEVE LONG`: the agentic sleeves hold it this month. A short or put on it cancels the sleeve.
- `ERN <date>`: earnings inside 60 days. A put bought before the print pays for the expected move
  and loses the implied-volatility premium after it.

## Rules

- No unattended run places a short or a put off this report. The agentic account may not short
  (HARD RULE: no margin borrowing, ever) and may not open options without a live Ryan turn; the
  2026-11-13 options research found buying premium loses on average and asked for new evidence
  before re-proposing it.
- Not a gate, filter or signal for the sleeves (the standing ban).
- Changing a threshold, a check or the levels needs a live Ryan turn and a re-run of
  `perfection_backtest.py`; `test_perfection.py` must pass.

## Evidence: betting against these names lost money (measured 2026-12-01)

`perfection_results.md`: S&P 100 + Nasdaq-100 constituents as of end-2018 (159 names), month-ends
2012-01 to 2026-10, point-in-time grades from annual filings and FMP's market-cap history. Only the
history, implied-growth and run-up checks have history; the forward and Street checks (analyst
forecasts and targets) could not be tested, so BEYOND never appears in the test.

| Measure (63 sessions after the signal, vs SPY) | Flagged PRICED | Not flagged |
|---|---|---|
| Month-end panel, 2012-2026 | **+1.72%** (t 5.0, n 3,327) | +0.52% |
| Month-end panel, 2019-2026 (no hindsight in the name list) | **+1.16%** (t 2.2) | -0.11% |
| After a close below the 50-day (T50), 2012-2026 | **+1.42%** (t 1.9, n 877) | +0.47% |
| After a close below the 20-day low (T20), 2012-2026 | **+1.56%** (t 2.0, n 1,118) | +0.35% |
| Expensive AND a big run-up | **+8.24%** (t 5.0, n 552) | |
| Fell 20%+ within 63 sessions | 3.3% | 3.9% |
| Modeled 3-month ATM put after T50: mean / median / paid off | -45% / -100% / 18% | -42% / -100% / 21% |

- Flagged names beat SPY in 13 of 15 calendar years. The exceptions: 2021 (-0.8%, the unflagged
  did -0.7%) and 2022 (+0.7% vs +2.0% for the unflagged).
- The most "beyond perfection"-looking names (expensive plus a big run-up) did BEST: momentum wins.
- What the screen mostly finds in large caps is expensive QUALITY (COST, ADP, PAYX, CTAS, LLY,
  WMT): businesses that earn their premium and keep it. A high multiple there is a trait, not a
  bubble.
- The put proxy prices puts at realized volatility x 1.15. Real implied volatility on these names
  is usually higher, so real puts did worse than the table.
- Consistent with the literature: valuation alone is a weak short signal
  ([CFA Institute on AQR's short-side research](https://rpc.cfainstitute.org/blogs/enterprising-investor/2023/shorting-lousy-stocks-lousy-returns));
  run-ups predict crash risk but not lower average returns
  ([Greenwood, Shleifer & You 2019](https://www.nber.org/system/files/working_papers/w23191/w23191.pdf));
  the growth "earnings torpedo" ([Skinner & Sloan 2002](https://ideas.repec.org/a/spr/reaccs/v7y2002i2d10.1023_a1020294523516.html))
  disappears in later work where shorting is unconstrained.

**Not tested, so not ruled out:** speculative pre-profit names (quantum, small nuclear, AI small
caps) flagged on EV/Sales alone, and the analyst-target checks. A test of the first needs a
point-in-time list of such names; picking today's famous ones would build the answer in.

**Do not re-propose valuation-based shorts or puts on large caps without new evidence.**
