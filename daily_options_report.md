# Daily report: trading day 2026-12-10 (Thursday, session 8 of December)

*Written by the 15:16 ET run (20:17Z, prompt v21), broker figures at about 20:16Z. Amended by the 15:31 ET decision-window run (20:34Z) with today's sleeve order.*

**Today in one line:** a broad selloff. QQQ **−2.97%** at 634.26 (prior close 653.69), still under its 200-day average (about 685.8). SOXX **−3.88%** at 130.29 (200-day about 162.0). NVDL 9.52 (**−10.1%**). TQQQ 44.70 (−9.0%), SOXL 31.81 (−11.8%). QQQ rose into the first 15 minutes (TQQQ high 49.91 at 09:55 ET), then fell most of the day.

**Agent orders today:** one. **BUY PANW $100.52** (SWING_M), filled 0.228912 sh @ 439.1206 at 20:31:49Z (order 6b1b0c34).

**Your own trades today:** none. No option orders, and no option is open in the account.

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **SWING_Q:** flat. QQQ is under its 200-day average, so neither the RSI2 leg nor the IBS leg can turn on. The turn-of-month leg is off until 12-31.
- **SWING_M** holds four names. Prices are from 20:16Z:
  - **TGT** 0.612243 sh, avg 177.32, now 165.96 (**−$6.96**). IBS leg, bought 12-04; its 5-session limit ends it by 12-11 at the latest.
  - **CRWD** 0.214175 sh, avg 244.43, now 233.34 (**−$2.38**). IBS leg, bought 12-07; ends by 12-14.
  - **MPC** 0.141636 sh, avg 369.68, now 358.32 (**−$1.61**). RSI2 leg; exits on a close above its 5-day average.
  - **MRNA** 0.403208 sh, avg 249.97, now 236.58 (**−$5.40**). IBS leg, bought 12-09; ends by 12-16.
  - Unrealized across the four: **−$16.34**.
- **Decision window (15:31 ET, prices 20:31Z):** `sleeves.py decide` kept all four (MRNA RSI2+IBS, MPC RSI2, TGT RSI2+IBS, CRWD IBS) and turned PANW's IBS leg on (IBS 0.083, price 439.29 above its 200-day 298.15). **Bought PANW $100.52**: 0.228912 sh @ 439.1206, filled. QLD stays out (QQQ under its 200-day). MU, DELL, WDC and AMD are under their 200-day averages; VLO's IBS was 0.72. SWING_M now holds five names. Order sent and filled at 15:31 ET, inside the window.

## 2. BBW (NVDL, 20%)
- No signal on any candle through the 20:00Z candle (15:00-15:15 ET). Nothing is held.
- **NVDU and NVDA are still proposed and waiting for your decision** (since 2026-11-02).

## 3. LEVX (10%, live, sleeve $334.98)
- **Morning:** nothing was held overnight, so there was nothing to sell.
- **DAY leg (TQQQ):** not entered at any check from 10:00 through 15:00 ET (the reference price is yesterday's close, 49.12, and TQQQ has been under it since 10:00).
- **NIGHT decision (15:46 ET run, confirmed):** QQQ 634.88 vs its 200-day 685.97 and SOXX 130.50 vs 162.09, both below, so TQQQ and SOXL targets are $0. Nothing held tonight. The 15:46 ET decision-window re-run matched the 15:31 run: keep MRNA, MPC, TGT, CRWD, PANW; no orders.

## 4. Legacy book and options
- The legacy run-off has been closed since 2026-10-14. No option is open, agentic or yours.

## 5. Growth paper book (marked 20:01Z)
- Value **$236.91** on $252.17 of cost (**−6.05%**).

## 6. Money and drawdown (20:16Z)
- **Total $3,526.10**, cash $3,228.28. None of the positions are yours, so **sleeve money is the whole account, $3,526.10**: base $3,349.79, reserve $176.31, deployable **$3,051.98**.
- **Sleeves:** **−0.37% today**, **+3.32% month to date**, **−5.75% since 2026-09-30**. Over the same period QQQ is **−14.3%** (634.26 against its 739.71 close on 2026-09-30).
- **Drawdown:** **−7.78%** from the high-water mark set 2026-10-09. A further **$467.16** of sleeve loss reaches the −20% notice, and **$658.35** reaches the −25% halt. The check's action today is none.
- **Realized P/L on the agentic account:** +$143.72 all-time on equities; +$110.91 across 37 closes since 11-11.

## 7. Next session (Friday 2026-12-11)
- The turn-of-month leg stays off until 2026-12-31.
- TGT's IBS leg ends by 12-11, CRWD's by 12-14 and MRNA's by 12-16. MPC exits on a close above its 5-day average.
- Friday's review is taken by the run that writes Friday's daily report (first run at or after 15:15 ET).
- The next half day is 2026-12-24.
