# Daily report: trading day 2026-12-11 (Friday, session 9 of December)

*Written by the 15:16 ET run (20:17Z, prompt v21), broker figures at about 20:16Z. The 15:31 / 15:46 ET decision-window runs amend it with today's sleeve orders, if there are any. Every figure below is as of 20:16Z.*

**Today in one line:** a rebound. QQQ **+1.07%** at 639.34 (prior close 632.60), still under its 200-day average. SOXX **+3.24%** at 132.91. NVDL 9.74 (**+3.5%**). TQQQ 45.70 (+3.0%), SOXL 33.48 (+9.6%).

**Agent orders today (so far):** three: **BUY VLO $100.42** (SWING_M, 15:31 ET, 0.302324 sh @ 332.16, order 6b1c5db7) and two LEVX: **BUY TQQQ $335.30** at 11:01 ET (7.305806 sh @ 45.895, order 6b1c1e74), and **SELL 7.305806 TQQQ @ 45.953** at 15:02 ET (order 6b1c56b8). Result: **+$0.42 (+0.13%)**.

**Your own trades today:** none. No option is open in the account.

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **SWING_Q:** flat. QQQ is under its 200-day average, so neither the RSI2 leg nor the IBS leg can turn on. The turn-of-month leg is off until 12-31.
- **SWING_M** holds five names (prices at 20:16Z):
  - **TGT** 0.612243 sh, avg 177.32, now 164.69 (**−$7.73**). IBS leg, bought 12-04. Today is its 5th session, so the IBS leg ends at today's decision window unless another leg is on.
  - **CRWD** 0.214175 sh, avg 244.43, now 230.64 (**−$2.95**). IBS leg, bought 12-07; ends by 12-14.
  - **MPC** 0.141636 sh, avg 369.68, now 342.48 (**−$3.85**). RSI2 leg; exits on a close above its 5-day average.
  - **MRNA** 0.403208 sh, avg 249.97, now 235.82 (**−$5.71**). IBS leg, bought 12-09; ends by 12-16.
  - **PANW** 0.228912 sh, avg 439.12, now 441.35 (**+$0.51**). IBS leg, bought 12-10; ends by 12-17.
  - Unrealized across the five: **−$19.74**.
  - **VLO** 0.302324 sh @ 332.16, bought 12-11 at 15:31 ET. RSI2 leg; exits on a close above its 5-day average (344.42).
- **Decision window (15:31 ET run, amended 20:33Z):** `decide()` on prices at 20:31Z kept all five and turned **VLO** on (RSI(2) 3.0, above its 200-day). **BUY VLO $100.42**, filled 0.302324 sh @ 332.16 (order 6b1c5db7). TGT's IBS leg ended today but its RSI2 leg is on (RSI(2) 3.7), so it stays. MU, DELL, WDC and AMD are under their 200-day averages and stay out. SWING_Q stays flat (QQQ 639.77 against a 200-day of 686.11). The 15:46 ET run re-decides on fresher prices and corrects any difference.

## 2. BBW (NVDL, 20%)
- No signal on any candle through the 20:00Z candle (15:00-15:15 ET). Nothing is held. No BBW trade this week.
- **NVDU and NVDA are still proposed and waiting for your decision** (since 2026-11-02).

## 3. LEVX (10%, live, sleeve $334.69)
- **Morning:** nothing was held overnight, so there was nothing to sell.
- **DAY leg (TQQQ):** on at the 11:00 check (bar close 45.87 above the line; the reference is the larger of today's open, 44.51, and yesterday's close, 44.38). Bought $335.30 at 16:01Z. Held through the 11:30-14:30 checks. Off at the 15:00 check (close 46.07 below the hold line), sold at 20:02Z. **+$0.42.** The 15:16 ET catch-up run (this one) re-ran `levx.py decide`: TQQQ out, target $0; SOXL target $0.
- **NIGHT decision (15:46 ET run, 20:46Z):** no position tonight. QQQ 640.82 against its 200-day 686.11, SOXX 133.60 against 162.16: both under, so TQQQ and SOXL targets are $0 (sleeve $334.79). Nothing held, nothing placed.

## 4. Legacy book and options
- The legacy run-off has been closed since 2026-10-14. No option is open, agentic or yours.

## 5. Growth paper book (marked 20:01Z)
- Value **$229.83** on $252.17 of cost (**−8.86%**).

## 6. Money and drawdown (20:17Z)
- **Total $3,523.04**, cash $3,128.18. None of the positions are yours, so **sleeve money is the whole account, $3,523.04**: base $3,346.89, reserve $176.15, deployable **$2,952.03**.
- **Sleeves:** **−0.10% today**, **+3.23% month to date**, **−5.83% since 2026-09-30**. Over the same period QQQ is **−13.6%** (639.34 against its 739.71 close on 2026-09-30). Today the sleeves trailed QQQ's +1.07%: the five SWING_M names fell (MPC −4.4%, MRNA −1.2%, CRWD −1.7%) on a day QQQ rose.
- **Drawdown:** **−7.86%** from the high-water mark set 2026-10-09. A further **$464.17** of sleeve loss reaches the −20% notice, and **$655.35** reaches the −25% halt. The check's action is none.
- **Realized P/L on the agentic account:** +$144.14 all-time on equities.

## 7. Friday review: week of 2026-12-07 (CONFIRMED after the bell, broker figures at 21:03Z)
- *Confirmed 21:04Z by the first post-bell run: the broker's week trade history (get_pnl_trade_history) lists the same 8 closes as below, nothing after the 15:02 ET TQQQ sale, and realized P/L all-time is unchanged at +$144.14. Closes: QQQ 640.39 (week −2.1%, since 2026-09-30 −13.4%). Sleeves at the close: today −0.09%, week −0.53% (index 0.946728 to 0.941724), month to date +3.24%, since 2026-09-30 −5.83%. Drawdown −7.86% (action none; $464.22 of further sleeve loss to the −20% notice, $655.37 to the −25% halt). BBW's last candle (20:45Z) gave no signal. The week's execution record stands with every slot through 15:46 ET run; the post-bell slot ran at 16:01 ET.*
- *Amended 20:48Z: the 15:46 ET re-decide (prices at 20:46Z) printed the same six holds (MRNA, PANW, VLO, MPC, TGT, CRWD at $100.44 each; SWING_Q flat) and placed nothing. LEVX NIGHT $0 on both funds. Drawdown −7.83%. The week's closed-trade figures stand; the first post-bell run confirms them from the broker.*
- *Amended 20:33Z: the 15:31 ET window ran on time and bought VLO $100.42 exactly as `decide()` printed. No position closed, so the closed-trade figures below are unchanged. Drawdown at 20:32Z −7.85%.*
- **Agent trades closed this week (broker):** 5, net **−$2.89**. SWING_M: VLO −$0.69 (12-08), VLO +$0.73 and PANW +$0.07 (12-09, bought at 15:31 and sold at 15:46 when the re-decide turned their legs off). LEVX DAY: TQQQ −$3.42 (12-09), +$0.42 (12-11).
- **Your option trades closed this week (broker):** QQQ +$158 (12-07), ANT −$151 (12-08), APP −$370 (12-08, 2 contracts). Net **−$363**. None open now.
- **Sleeves vs QQQ, week:** sleeves about **−0.5%** (index 0.946728 at the 12-04 reading to 0.941695 now). QQQ **−2.3%** (654.27 to 639.34).
- **Since 2026-09-30:** sleeves −5.83%, QQQ −13.6%.
- **Drawdown this week:** between −7.2% (12-08 morning) and −7.86% (now, the low of the week).
- **Execution fidelity:**
  - **Swing decision windows:** runs at 15:31 and 15:46 ET on every day Mon-Thu. Each target executed as `decide()` printed it. On 12-09, MRNA, PANW and VLO were bought at 15:31; the 15:46 re-decide on fresher prices turned PANW and VLO off, so both were sold. That is the procedure working as written (the later run in the window corrects), at a cost of two spreads, +$0.80 net.
  - **15-minute slots:** no missed :01/:16/:31/:46 slot Mon-Fri through 15:16 ET today (journal, scheduled runs only).
  - **BBW:** no trade, no late exit, no missed candle.
  - **LEVX:** 2 DAY round trips (12-09 −1.02%, 12-11 +0.13%). No late exit, no stale DAY entry skipped, no null target, nothing carried overnight. NIGHT targets were $0 every day (both indexes under their 200-day averages).
- **Best execution:** 12-11 LEVX DAY leg. Entered at the 11:01 run one minute after the 11:00 check, exited at the 15:01 run one minute after the 15:00 check, slippage 6.5 bp in and 4.8 bp out.
- **Worst execution:** 12-09 PANW and VLO, bought at 15:31 and sold 15 minutes later. It was correct under the rules and roughly free (+$0.80), but it shows how close to the 0.2 / 10 lines those names closed that day.

## 8. Next session (Monday 2026-12-14)
- The turn-of-month leg stays off until 2026-12-31.
- CRWD's IBS leg ends by 12-14, MRNA's by 12-16, PANW's by 12-17. MPC exits on a close above its 5-day average.
- Monday's weekly check runs on the first market-hours run after 10:30 ET.
- The next half day is 2026-12-24.
