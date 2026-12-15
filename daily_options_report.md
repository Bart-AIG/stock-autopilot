# Daily report: trading day 2026-12-15 (Tuesday, session 11 of December)

*Written by the 15:16 ET run (20:17Z, prompt v21), using broker figures from about 20:16Z. Amended by the 15:31 ET decision-window run (20:34Z) with the sleeve decision and its order. The 15:46 ET run checks again.*

**Today in one line:** QQQ was flat at **631.89**, up 0.01% from its prior close of 631.80, and is still under its 200-day average (about 686). SOXX rose **+0.84%** to 130.25. NVDL is 8.62 (**−5.1%**). TQQQ is 44.04 (−0.05%) and SOXL 31.47 (+2.5%).

**Agent orders today (so far):** one. The decision window **bought CRWD for $103.65** (SWING_M): 0.442863 sh at **234.0451**, filled 20:31:51Z, order 6b21a3b7.

**Your own trades today:** you sold your **QQQ 2026-12-18 636 put** in the app at **10.00**. It filled at 15:00:07Z. On the $970 basis that is **+$30.00**. The agent did not touch it. Because it is closed, sleeve money now equals total value (section 6).

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **SWING_Q** holds nothing. QQQ is under its 200-day average, so neither the RSI2 leg nor the IBS leg can turn on. The turn-of-month leg stays off until the 12-31 window.
- **SWING_M** holds five names. Prices are as of 20:16Z:
  - **TGT** 0.612243 sh, avg 177.32, now 159.49 (**−$10.92**). Bought 12-04.
  - **MRNA** 0.403208 sh, avg 249.97, now 218.99 (**−$12.49**). Its IBS leg ends by 12-16.
  - **MPC** 0.141636 sh, avg 369.68, now 336.53 (**−$4.70**). RSI2 leg: it exits on a close above its 5-day average.
  - **VLO** 0.302324 sh, avg 332.16, now 327.83 (**−$1.31**). RSI2 leg, bought 12-11.
  - **PANW** 0.228912 sh, avg 439.12, now 441.42 (**+$0.53**). Its IBS leg ends by 12-17.
  - Together the five are down **$28.89** unrealized.
- **Decision window (15:31 ET run, prices at 20:31Z):** `sleeves.py decide` on a fresh state file (decision_session 2026-12-15). Targets $103.65 each (3% of the $3,454.94 base).
  - **BUY CRWD $103.65.** CRWD's RSI(2) closed under 10 on 12-14 (the live reading at yesterday's window was 10.1, which is why it was sold then when its IBS leg ended). The RSI2 leg turned on at that close and is still on: 233.98 is under its 5-day average of 234.73. Filled 0.442863 sh at 234.0451.
  - **KEEP** MRNA (RSI2 + IBS), TGT (RSI2 + IBS), MPC (RSI2 + IBS), VLO (RSI2), PANW (IBS). Not the first session of the month, so no resizing.
  - **Off:** SWING_Q (QQQ 631.81 under its 200-day 686.35); MU, DELL, WDC and AMD (each under its 200-day).
  - Trade approvals are off; CRWD was tradable and fractional. No sells were due.

## 2. BBW (NVDL, 20%)
- No candle through the 20:00Z candle (15:00-15:15 ET) gave a signal, and nothing is held.
- **NVDU and NVDA are still waiting for your decision.** They have been proposed since 2026-11-02.

## 3. LEVX (10%, live, sleeve $345.45)
- **Morning:** nothing was held overnight, so there was nothing to sell.
- **DAY leg (TQQQ):** it was off at every check from 10:00 to 15:00. The reference price is 45.19 (today's open). TQQQ traded between about 43.6 and 45.6 and never closed above its hold line. The 15:16 ET run (this one) ran `levx.py decide` again: the TQQQ and SOXL targets are $0.
- **NIGHT decision:** the 15:46 ET run makes it. QQQ (631.89) is under its 200-day average (about 686) and so is SOXX (130.25, against about 162), so tonight's targets will be $0 unless the rule says otherwise at 15:46.

## 4. Legacy book and options
- The legacy run-off was closed on 2026-10-14. There are no open options: your QQQ put was sold today.

## 5. Growth paper book (marked 20:01Z)
- It is worth **$239.47** against $252.17 of cost (**−5.04%**). Paper only: no orders.

## 6. Money and drawdown (20:17Z)
- **Total $3,636.35**, of which $3,202.61 is cash. **Your own positions: $0.** **Sleeve money is $3,636.35**: base $3,454.53, reserve $181.82, deployable **$3,020.79**.
- **Sleeves:** **−0.15% today**, **+2.74% month to date** and **−6.28% since 2026-09-30**. QQQ over the same periods: today +0.01%, month to date **−3.99%** (631.89 against 658.15 on 11-30), and **−14.58%** since 2026-09-30 (its close that day was 739.71).
- **Drawdown −8.30%** from the 2026-10-09 high. Another **$464** of sleeve loss would reach the −20% notice and **$662** the −25% halt. Action: none.

## 7. Tomorrow and what is due
- LEVX morning: whatever tonight's NIGHT decision sets (currently $0).
- MRNA's IBS leg ends by 12-16 and PANW's by 12-17.
- **Early close 2026-12-24:** that day's swing decision window is 12:20-12:52 ET.
- Turn of the month: the TOM leg turns on at the 12-31 window.
