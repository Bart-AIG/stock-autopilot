# Option scout: a broad daily search for option plays, priced on our own probability

**Asked by Ryan, live turn 2026-12-07:** *"Let's work on a scheduled task that looks for
opportunities in option plays. It should a broad comprehensive search I don't want you to pigeon
hole yourself into the names I typically ask about unless they be up being good potential plays
just looking for all and any opportunities that have a high probability of doing well. You may
have to determine your own algorithm on which plays have high probability or the probability
itself as I wouldn't depend on the probability given in Robinhood or other sources."*

Code: `option_scout.py` (engine, tests `test_option_scout.py`), `option_scout_run.py` (the daily
job), `option_scout_backtest.py` (fit and test), `option_scout_fetch.py` (research panel).
Model: `option_scout_model.json`. Evidence: `option_scout_results.md`. Output:
`option_scout_report.md` (the card), `option_scout.json` (state), `option_scout_log.json` (every
listed play, scored at expiry). Settings: `option_scout_config.json` (optional; defaults in
`option_scout_run.defaults()`).

## 1. What runs, and when

| Step | What | Where |
|---|---|---|
| Trigger | After every Stock Report run on master (cron-job.org, hourly 9:00 am to 2:00 pm Central). Scans once per trading day, on the first trigger at or after 10:30 ET. | `.github/workflows/option-scout.yml` |
| Universe | Every US stock FMP lists above $10B of market cap (top 550 by size) plus 26 liquid ETFs. Not a watch list. | `option_scout_run.universe()` |
| Chains | Alpaca's free options data (a free Alpaca account's "indicative" feed): bid, ask and greeks for every contract 14 to 70 days out within 50% of the price, and open interest from Alpaca's contract list. Keys in the `ALPACA_KEY_ID` / `ALPACA_SECRET_KEY` repo secrets. Cboe's free feed was the first choice and refuses GitHub's runners (measured 2026-12-07). | `alpaca_chain()` |
| Spot | Read from the chain itself by put-call parity, so the stock price and the option quotes share a timestamp. | `parity_spot()` |
| Prices | FMP daily closes (3 years) and past earnings dates; the FMP earnings calendar for the next report. | `closes()`, `past_earnings()` |
| Model | Our distribution of the price at every expiry 14 to 70 days out; every single leg and vertical priced against it. | `option_scout.score_expiry()` |
| Card | Best play per name, top 10, pushed to the phone once a day. | `option_scout_report.md` |
| Forward test | The top 10 are logged with the price and probability we stated; at expiry they are settled at the stock's close. The card shows the running record. | `option_scout_log.json` |

It runs on a GitHub runner, not as a Claude routine, so it uses none of the Claude usage allowance
the trading routine needs (CLAUDE.md, incident 2026-11-13), and it can scan during market hours.

## 2. The probability (ours, not the broker's)

Robinhood's "chance of profit" and every textbook figure come from the option prices themselves,
which carry the volatility premium sellers are paid for: they overstate how often a stock moves a
long way. Ours is built from what the stock actually does.

1. **Volatility for the holding period.** A blend of three variance estimates from the stock's
   own daily closes: EWMA (lambda 0.94), the last 3 months and the last year. The blend weights
   are fitted per horizon (10, 21, 42 and 63 sessions) on 2010-2018 and tested on 2019-2026.
   Earnings-reaction days are left out of the base variance.
2. **Shape.** The log return to expiry = forecast volatility x sqrt(days) x Z. Z is drawn from the
   pooled distribution of standardized returns of the whole research panel over the same horizon.
   It carries the real fat left tail and the real average drift; nothing is assumed normal.
3. **Earnings.** When the expiry spans a report, a jump is added, drawn from that stock's own last
   12 earnings reactions (each re-scaled to today's volatility), or the pooled reactions when it
   has fewer than 4.

The result is a set of equally weighted prices at expiry. Every play is priced against it.

## 3. What counts as a good play

All of these, on every play:

| Test | Rule |
|---|---|
| Liquid | Every leg: bid/ask spread at most 10% of mid, open interest at least 100; a leg we sell has a bid of at least $0.05. |
| Time | 14 to 70 days to expiry. 0-1 DTE stays banned (CLAUDE.md). |
| High probability | Our chance of a profit at expiry at least 60%. |
| Positive edge | Expected profit after costs above zero under our model AND under all three stressed models (volatility 20% lower and 25% higher, and no upward drift). |
| Size | Max loss per play at most $500 (`max_risk`). |
| No naked calls | A short call is only ever the short leg of a spread. |

Costs: the limit at mid plus half of the half-spread on each leg, $0.04 a contract in fees, and the
same again to close any leg that ends in the money. Plays are held to expiry in the model.
Ranking: the worst-case expected profit per dollar at risk, per 30 days. At most one play per name.

## 4. What the evidence says

See `option_scout_results.md` for the full tables. Summary filled in from the panel run below.

## 5. Limits, stated so no session oversells it

- **High probability is not the same as a good trade.** Most plays that clear a 60% bar are
  premium sales: they win often and lose several times the credit when they lose.
- **Our edge is unproven on single stocks.** The only test against real option prices is SPY
  (106 months). The forward log is the test for everything else; read its record before trusting
  any single card.
- **Account size.** Options can only be traded in the agentic account (level 3, about $3,600 on
  2026-12-07, of which $1,140 was Ryan's own MU calls). The joint account has no options approval
  and the individual account holds nothing. A $500 max loss is 14% of the account: one or two plays
  at a time, and every option bought shrinks the sleeves' money (CLAUDE.md, SLEEVE MONEY).
- **The quotes are indicative, not the exchanges' own.** Alpaca's free feed is derived from the
  exchange quotes and may differ from what Robinhood shows. Re-quote in Robinhood before placing.
- **Hold to expiry, European payoff.** Early assignment and dividends are ignored.
- **Advisory only.** Nothing is placed. A play Ryan places himself is `placed_agent: "user"`; the
  trading routine records it and never closes it. Opening any options sleeve run by the agent
  still needs a live Ryan turn (CLAUDE.md, Options section).

## 6. Standing rules

- No unattended run changes the model, the tests in section 3, the universe rule or the card.
  Changing them needs a live Ryan turn and a re-run of `option_scout_backtest.py`.
- `max_risk` and `top` may be changed by a live Ryan turn in `option_scout_config.json`.
