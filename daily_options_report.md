# Daily report: trading day 2026-12-09 (Wednesday, session 7 of December)

*Written by the 15:16 ET run (20:17Z, prompt v21), broker figures at about 20:16Z. **Amended by the 15:31 ET decision-window run (20:31Z)** with today's sleeve orders, and again by the **15:46 ET run (20:46Z)**: it sold PANW and VLO and took the LEVX night decision.*

**Today in one line:** QQQ **−0.42%** at 647.03 (prior close 649.73), still under its 200-day average (about 685.8). SOXX **+0.88%** at 132.10 (200-day about 162.0). NVDL 10.24 (+1.5%). TQQQ 47.61 (−1.2%), SOXL 33.48 (+2.5%). QQQ dropped sharply after 14:00 ET (TQQQ 48.69 to 47.19 in 20 minutes) and has not recovered that drop.

**Agent orders today (all filled):**
- **BUY TQQQ $336.61** at 10:01 ET (15:01:41Z): 6.86417 sh @ 49.0387, the DAY leg. The 10:00 bar closed at 49.02, above its trigger.
- **SELL TQQQ 6.86417 sh @ 48.5403** at 10:31 ET (15:31:42Z). The 10:30 bar closed at 48.755, which failed the hold test. **Loss on the DAY leg: −1.02%, −$3.42.**
- **BUY MRNA $100.79** at 15:31 ET: 0.403208 sh @ 249.97 (SWING_M, IBS leg; IBS 0.07).
- **BUY PANW $100.79** at 15:31 ET: 0.22196 sh @ 454.0895 (SWING_M, IBS leg; IBS 0.13).
- **BUY VLO $100.79** at 15:32 ET: 0.29296 sh @ 344.04 (SWING_M, RSI2 leg; RSI(2) 7.0).
- **SELL PANW 0.22196 sh @ 454.4254** at 15:46 ET (20:46:46Z): **+$0.07**. Its IBS had risen to 0.248, so the IBS leg was off at the later decision price.
- **SELL VLO 0.29296 sh @ 346.54** at 15:46 ET (20:46:48Z): **+$0.73**. Its RSI(2) had risen to 15.7, so the RSI2 leg was off.

**Your own trades today:** none. No option orders, and no option is open in the account.

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **SWING_Q:** flat. QQQ is under its 200-day average, so neither the RSI2 leg nor the IBS leg can turn on. The turn-of-month leg is off until 12-31.
- **SWING_M** holds three names. Prices are from 20:16Z:
  - **TGT** 0.612243 sh, avg 177.32, now 170.44 (**−$4.21**). It is on the IBS leg, bought 12-04, and must exit by 12-11 at the latest.
  - **CRWD** 0.214175 sh, avg 244.43, now 248.70 (**+$0.91**). It is on the IBS leg, bought 12-07, and must exit by 12-14.
  - **MPC** 0.141636 sh, avg 369.68, now 361.92 (**−$1.10**). It is on the RSI2 leg and exits on a close above its 5-day average.
  - Unrealized across the three: **−$4.40**.
- **Decision window (15:31 ET run, prices at 20:31Z):** `sleeves.py decide` (sleeve money $3,536.59) turned on three new SWING_M names, each sized $100.79 (3% of the $3,359.76 base): **MRNA** and **PANW** on the IBS leg (each closed near its low of the day), **VLO** on the RSI2 leg (RSI(2) 7.0, above its 200-day). All three filled within 4 seconds. TGT and CRWD stay on the IBS leg; MPC now has both the RSI2 and IBS legs on; all three are kept. MU, DELL, WDC and AMD are off and not held. QLD stays out (QQQ 644.82, under its 200-day). Six SWING_M names are now held, $604.74 of the $1,007.93 SWING_M target.
- **Decision re-run (15:46 ET, prices at 20:46Z, sleeve money $3,539.03):** the window's rule is that a later run re-decides on fresher prices and corrects any difference. PANW (IBS 0.248) and VLO (RSI(2) 15.7) had bounced off their lows, so neither had a leg on at this price, and both were **sold** within 15 minutes of being bought (+$0.80 together). MRNA (IBS 0.098), TGT and CRWD (IBS leg) and MPC (RSI2 leg; its IBS leg went off at 0.833) are kept. **Four SWING_M names are held into the close.** This is how the tested rule works: only the price nearest the close decides.

## 2. BBW (NVDL, 20%)
- No signal on any candle through the 20:30Z candle. Nothing is held.
- **NVDU and NVDA are still proposed and waiting for your decision** (since 2026-11-02).

## 3. LEVX (10%, live, sleeve $336.03)
- **Morning:** nothing was held overnight, so there was nothing to sell.
- **DAY leg (TQQQ):** in at 10:00 and out at 10:30 (above). It did not re-enter at any check from 11:00 through 15:00.
- **NIGHT decision (15:46 ET):** both indexes are under their 200-day averages, QQQ 648.97 against 685.85 and SOXX 132.57 against 162.04. Target 0 for TQQQ and SOXL; **nothing is held overnight**.

## 4. Legacy book and options
- The legacy run-off has been closed since 2026-10-14. No option is open, agentic or yours.

## 5. Growth paper book (marked 20:01Z)
- Value **$246.82** on $252.17 of cost (**−2.12%**).

## 6. Money and drawdown (20:16Z)
- **Total $3,537.15**, cash $3,328.27. None of the positions are yours, so **sleeve money is the whole account, $3,537.15**: base $3,360.29, reserve $176.86, deployable **$3,151.41**.
- **Sleeves:** **−0.20% today**, **+3.65% month to date**, **−5.45% since 2026-09-30**. Over the same period QQQ is **−12.5%** (647.03 against its 739.71 close on 2026-09-30).
- **Drawdown:** **−7.49%** from the high-water mark set 2026-10-09. A further **$478.29** of sleeve loss reaches the −20% notice, and **$669.47** reaches the −25% halt. The check's action today is none.
- **Realized P/L on the agentic account:** +$142.92 all-time on equities. This month: +$110.11 across 35 closes, counted from 11-10.

## 7. Next session (Thursday 2026-12-10)
- The turn-of-month leg stays off until 2026-12-31.
- TGT's IBS leg ends by 12-11 at the latest, and CRWD's by 12-14. MPC exits when both legs are off (a close above its 5-day average and IBS > 0.8 or 5 sessions).
- MRNA (IBS leg) exits at IBS > 0.8 or by 12-16. PANW and VLO were sold today.
- The next half day is 2026-12-24.
