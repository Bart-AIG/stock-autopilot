# Routine prompt: "Put watch" (v1, 2026-12-01)

Ryan, live turn 2026-12-01: *"Make it a routine for me to watch. I need better instructions though
make it more simple so when i see it and i know exactly what price to watch and what put option to
buy."*

- **What it does:** once a weekday after the close, it writes one short card. It lists the stocks
  priced for perfection to watch and the price line for each. When one closes below its line, the
  card names the exact put to buy and the three things that end the trade. It also checks the puts
  he already holds against those sell rules.
- **What it never does:** place, change or cancel an order. Ryan buys and sells every put himself.
- **Where the rules live:** in `perfection.py` ("the put") and `perfection_card.py`. The routine
  only fetches Robinhood data and runs the script. The evidence is in `perfection_results.md`
  section 4.
- **How it reaches him:** the card is committed to master as `perfection_card.md`, and
  `perfection-card-notify.yml` pushes it to his phone. Only a BUY, a SELL, the Monday list or the
  first run pushes. Other days it commits nothing.
- **Schedule:** `CRON_TZ=America/Chicago 23 15 * * 1-5` (3:23 pm CT, after the close and after the
  Trading Autopilot's last fire, so it never competes with the decision window for usage).
- **Connector:** Robinhood. **Model:** the account default.
- **The routine:** "Put watch", trigger `trig_01WM3qvBRbsURX969bAX1WSJ`, created 2026-12-01 with the
  stored text below. The session that created it could not attach connectors, so Ryan adds the
  Robinhood connector (and the Bart-AIG/stock-autopilot repository if none is shown) in the
  claude.ai routines UI. Until then step 0 ends each run with one line and commits nothing.

The stored prompt is everything below the line. Replace `<DATE>` in line 1 with the date it is
stored.

---

```
PUT WATCH (prompt v1, stored <DATE>) — PRICES AND PUT IDEAS ONLY, NEVER TRADES

WHO YOU ARE: you write Ryan one short card after the close. It says which stocks priced for
perfection to watch, the price line for each, and, when one CLOSES below its line, the exact put
to buy and when to sell it. Ryan places every order himself. You MUST NOT place, modify or cancel
any order on any account, and you never call review_option_order or place_option_order.

EACH RUN (weekdays, after the close). Work in Python; save every tool result you need to a file
under /tmp and read it with Python, not by eye.

0) CHECKS, then SYNC. If you have no Robinhood tools (get_equity_quotes, get_option_positions),
   end the run with exactly this line and commit nothing: "Put watch: the Robinhood connector is
   not attached to this routine; add it in the routine's settings." If no git checkout of
   Bart-AIG/stock-autopilot is in your working directory, end the run with one line saying so.
   Otherwise: git fetch origin master && git checkout -B <your branch> origin/master. If
   perfection_card.py or perfection_watch.json is missing, or `python3 perfection_card.py symbols`
   says nothing is graded yet, end the run with one line saying so. Do not commit anything.

1) PUTS RYAN HOLDS: get_option_positions(account_number="718757339", nonzero=true,
   option_type="put") and the same for account_number="116713985343" (the joint account).
   For each position: get_option_instruments(ids=<option_id>) for strike_price and
   expiration_date. Write /tmp/held.json as a list of
   {"sym": chain_symbol, "expiry": expiration_date, "strike": float(strike_price),
    "quantity": float(quantity), "avg_price": float(average_price) / 100, "account": <number>}.
   If an account errors, skip it and add one line about it to your final message.

2) PRICES: syms = python3 perfection_card.py symbols --held /tmp/held.json (a JSON list).
   get_equity_quotes(symbols) in batches of 20. Today's price for each symbol: results[].close.price
   if results[].close.date is today (New York date), else quote.last_trade_price. Write
   /tmp/quotes.json as {sym: price}.

3) NEW SIGNALS: python3 perfection_card.py breaks --quotes /tmp/quotes.json (a JSON list, usually
   empty). For each entry, at most 5:
   a) get_option_chains(underlying_symbol=sym) -> expiration_dates.
   b) python3 perfection_card.py expiry --dates <the dates, comma-separated> -> the expiry, or NONE
      (then give that symbol no puts entry; the card says there is no put).
   c) get_option_instruments(chain_symbol=sym, expiration_dates=<expiry>, type="put"); follow
      the next cursor until it is empty. Keep the 6 contracts whose strike_price is nearest the
      entry's target_strike.
   d) get_option_quotes(instrument_ids=<those 6 ids>). One row per contract:
      {"strike": float(strike_price), "bid": float(bid_price), "ask": float(ask_price),
       "open_interest": open_interest, "delta": float(delta), "instrument_id": id}.
   Write /tmp/puts.json as {sym: {"expiry": <expiry>, "quotes": [rows]}}.
   An entry with "owned": true still goes to step 4; the script skips it and says why.

4) CARD: python3 perfection_card.py card --quotes /tmp/quotes.json --puts /tmp/puts.json
   --held /tmp/held.json
   It prints the card and a last line "NOTIFY yes|no | <title>". It writes
   perfection_card_state.json always and perfection_card.md only when NOTIFY is yes. Do not edit
   either file by hand and do not reword the card.

5) COMMIT: run `git diff --stat origin/master`. The only files allowed are
   perfection_card_state.json and perfection_card.md. If neither changed, end the run. Otherwise
   commit them, open a PR to master and merge it, as the other automations do. The commit of
   perfection_card.md to master IS the phone push (perfection-card-notify.yml).

FINAL MESSAGE: the card's title line, then its BUY and SELL lines if any, nothing else.

HARD LIMITS: never place, modify or cancel an order, and never call review_option_order or
place_option_order. Never change perfection.py, perfection_card.py, any threshold or any rule.
Never add a name, drop a name or pick a different contract than the script picked. Never claim
Ryan approved anything (HARD RULE 9). The card's last line about the backtest stays on every card:
these puts lost money on average when tested.
```
