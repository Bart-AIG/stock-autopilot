# Daily report: trading day 2026-12-16 (Wednesday, session 12 of December)

*Written by the 15:16 ET run (20:17Z, prompt v21), using broker figures from about 20:16Z. The 15:20-15:52 ET decision-window run will add the sleeve decision and any orders below.*

**Today in one line:** QQQ is up **+2.27%** at **640.75** (prior close 626.53), still under its 200-day average (about 686.5). SOXX is up **+6.85%** at 137.20, also under its 200-day (about 162.4). NVDL is 8.96 (**+6.4%**). TQQQ is 45.82 (+6.7%) and SOXL 36.35 (+20.6%).

**Agent orders today (so far):** none. **Your own trades today:** none. You hold no positions of your own, so sleeve money equals total value.

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **SWING_Q** holds nothing. QQQ is under its 200-day average, so neither the RSI2 leg nor the IBS leg can turn on. The turn-of-month leg stays off until the 12-31 window.
- **SWING_M** holds six names. Prices are as of 20:16Z:
  - **TGT** 0.612243 sh, avg 177.32, now 162.72 (**−$8.94**).
  - **MRNA** 0.403208 sh, avg 249.97, now 221.08 (**−$11.65**). Its IBS leg reaches 5 sessions today.
  - **MPC** 0.141636 sh, avg 369.68, now 338.25 (**−$4.45**).
  - **VLO** 0.302324 sh, avg 332.16, now 332.37 (**+$0.06**).
  - **PANW** 0.228912 sh, avg 439.12, now 456.42 (**+$3.96**). Its IBS leg ends by 12-17.
  - **CRWD** 0.442863 sh, avg 234.05, now 237.52 (**+$1.54**). Bought yesterday on its RSI2 leg, which exits on a close above the 5-day average.
  - Together the six are down **$19.48** unrealized.
- **Decision window:** today's state file is fresh (decision_session 2026-12-16). With today's strong rally, several RSI2 legs may exit on a close above their 5-day averages. `sleeves.py decide` at 15:20-15:52 ET decides; this section is amended with what it did.

## 2. BBW (NVDL, 20%)
- No candle through the 20:00Z candle (15:00-15:15 ET) gave a signal, and nothing is held.
- **NVDU and NVDA are still waiting for your decision.** They have been proposed since 2026-11-02.

## 3. LEVX (10%, live, sleeve $346.35)
- **Morning:** nothing was held overnight, so there was nothing to sell.
- **DAY leg (TQQQ):** off at every check from 10:00 to 15:00 (reference price 44.73, today's open). TQQQ rallied from about 43.2 to 45.96 in the afternoon but did not close a check above its hold line. No DAY trade today.
- **NIGHT decision:** the 15:46 ET run makes it. QQQ (640.75) is under its 200-day (about 686.5) and SOXX (137.20) under its own (about 162.4), so tonight's targets will be $0 unless that changes by 15:46.

## 4. Legacy book and options
- The legacy run-off closed on 2026-10-14. No open options in the account.

## 5. Growth paper book (marked 20:16Z)
- It is worth **$241.78** against $252.17 of cost (**−4.12%**). ANET +13.3%, NET −4.0%, LLY −3.5%, SNOW −4.6%, CRWD −12.7%. Paper only: no orders.

## 6. Money and drawdown (20:17Z)
- **Total $3,645.80**, of which $3,098.96 is cash. **Your own positions: $0.** **Sleeve money is $3,645.80**: base $3,463.51, reserve $182.29, deployable **$2,916.67**.
- **Sleeves:** **+0.33% today**, **+3.00% month to date** and **−6.04% since 2026-09-30**. QQQ over the same periods: today **+2.27%**, month to date **−2.64%** (640.75 against 658.15 on 11-30), and **−13.38%** since 2026-09-30 (739.71 that day).
- **Drawdown −8.06%** from the 2026-10-09 high. Another **$473** of sleeve loss would reach the −20% notice and **$672** the −25% halt. Action: none.

## 7. Tomorrow and what is due
- LEVX morning: whatever tonight's NIGHT decision sets (currently $0).
- PANW's IBS leg ends by 12-17.
- **Early close 2026-12-24:** that day's swing decision window is 12:20-12:52 ET.
- Turn of the month: the TOM leg turns on at the 12-31 window.
