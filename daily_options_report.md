# Daily report: trading day 2026-12-14 (Monday, session 10 of December)

*Written by the 15:16 ET run (20:17Z, prompt v21), broker figures at about 20:16Z. **Amended by the 15:31 ET decision-window run (20:31Z)** with the sleeve order below; the 15:46 ET run re-checks. Other figures are as of 20:16Z.*

**Today in one line:** a down day. QQQ **−0.71%** at 636.05 (prior close 640.57), still under its 200-day average (about 686.3). SOXX **−1.60%** at 131.61. NVDL 9.385 (**−3.1%**). TQQQ 44.96 (−2.1%), SOXL 32.43 (−3.9%).

**Agent orders today (so far):** three. Swing decision window: **SELL 0.214175 CRWD @ 228.57** at 15:31 ET (order 6b205235), **−$3.40**. LEVX: **BUY TQQQ $344.35** at 10:01 ET (7.261703 sh @ 47.42, order 6b2004dc) and **SELL 7.261703 TQQQ @ 46.865** at 11:01 ET (order 6b2012ee). Result: **−$4.03 (−1.17%)**.

**Your own trades today:** you bought **1 QQQ 2026-12-18 636 put** in the app at 12:19 ET for **$970**. At 20:16Z it is worth **$912 (−$58, −6.0%)**. It is yours: the agent records it and never closes it. It is subtracted from sleeve money (section 6).

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **SWING_Q:** flat. QQQ is under its 200-day average, so neither the RSI2 leg nor the IBS leg can turn on. The turn-of-month leg is off until 12-31.
- **SWING_M** holds six names (prices at 20:16Z):
  - **TGT** 0.612243 sh, avg 177.32, now 162.19 (**−$9.27**). Bought 12-04.
  - **CRWD** 0.214175 sh, avg 244.43, now 228.07 (**−$3.50**). IBS leg, bought 12-07; today is its 5th session, so its IBS leg ends at today's window unless another leg is on.
  - **MPC** 0.141636 sh, avg 369.68, now 346.55 (**−$3.28**). RSI2 leg; exits on a close above its 5-day average.
  - **MRNA** 0.403208 sh, avg 249.97, now 232.34 (**−$7.11**). IBS leg, bought 12-09; ends by 12-16.
  - **PANW** 0.228912 sh, avg 439.12, now 430.66 (**−$1.94**). IBS leg, bought 12-10; ends by 12-17.
  - **VLO** 0.302324 sh, avg 332.16, now 330.12 (**−$0.62**). RSI2 leg, bought 12-11.
  - Unrealized across the six: **−$25.71**.
- **Decision window, 15:31 ET run (prices 20:31Z):** `sleeves.py decide` (sleeve money $2,643.29):
  - **CRWD: SOLD** 0.214175 sh @ 228.57 (order 6b205235, filled 20:31:49Z), proceeds $48.95, **−$3.40**. Its IBS leg ended at its 5th session and RSI(2) was 10.1, just above the 10 entry line, so no leg was on.
  - **Kept** (a leg on, each target $75.33): MRNA (RSI2 3.9 + IBS), MPC (RSI2 5.1 + IBS), TGT (RSI2 2.0 + IBS), VLO (RSI2 2.4), PANW (IBS 0.209 carried, day 3).
  - **No buys:** MU, DELL, WDC and AMD are under their 200-day averages; QQQ (QLD) too, so SWING_Q stays flat.
  - The 15:46 ET run re-runs the decision on fresher prices.

## 2. BBW (NVDL, 20%)
- No signal on any candle through the 20:00Z candle (15:00-15:15 ET). Nothing is held.
- **Monday search (15:37Z run):** NVDL passes again; **NVDU and NVDA are still proposed and waiting for your decision** (since 2026-11-02). SOXL fails (in-sample 11.1% against buy-and-hold 90.8%).

## 3. LEVX (10%, live, sleeve $251.09)
- **Morning:** nothing was held overnight.
- **DAY leg (TQQQ):** on at the 10:00 check (bar close 47.31 above the line; reference = the larger of today's open, 46.16, and Friday's close, 45.92). Bought $344.35 at 15:01Z. Off at the 11:00 check (close 47.00 below the hold line), sold at 16:01Z. **−$4.03.** No re-entry at any check through 15:00 (TQQQ fell to about 44.9). The 15:16 ET run (this one) re-ran `levx.py decide`: TQQQ and SOXL targets $0.
- **NIGHT decision (15:46 ET run):** at 20:16Z both indexes are under their 200-day averages (QQQ 636.05 against about 686.3, SOXX 131.61 against about 162.2), so tonight's targets would be $0. The 15:46 ET run decides on its own prices.
- `levx.py score` (09:31 ET): live DAY leg 5 round trips counting today; the cost check needs 20.

## 4. Legacy book and options
- The legacy run-off has been closed since 2026-10-14. The only open option is your QQQ 636 put (section above).

## 5. Growth paper book (marked 20:01Z)
- Value **$231.50** on $252.17 of cost (**−8.20%**). Monday exit check done at 15:31Z; no change.

## 6. Money and drawdown (20:17Z)
- **Total $3,555.03**, cash $2,153.71 (plus a $100 deposit pending). **Your put: $912.** **Sleeve money $2,643.03**: base $2,510.88, reserve $132.15, deployable **$2,021.56**.
- **Sleeves:** **−0.27% today**, **+2.96% month to date**, **−6.08% since 2026-09-30**. QQQ over the same period: **−14.0%** (636.05 against its 739.71 close on 2026-09-30).
- **Drawdown −8.11%** from the 2026-10-09 high. A further **$342** of sleeve loss reaches the −20% notice, **$486** the −25% halt. Action: none.

## 7. This week's scorecard (Monday check, from the broker)
- Last week (12-08..12-11): SWING_M 3 closes, 2 wins, +$0.11. SWING_Q no trade. BBW no trade. LEVX 2 DAY round trips (−$3.42, +$0.42). Realized −$2.89. Under 3 months of the current split, so no escalation test applies.

## 8. Tomorrow and what is due
- LEVX morning: nothing to sell unless the 15:46 ET run opens a night position.
- MRNA's IBS leg ends by 12-16, PANW's by 12-17.
- **Early close 2026-12-24:** the swing decision window that day is 12:20-12:52 ET.
- Turn of the month: the TOM leg turns on at the 12-31 window.
