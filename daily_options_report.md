# Daily report: trading day 2026-12-17 (Thursday, session 13 of December)

*Written by the 15:16 ET run (20:18Z, prompt v21), using broker figures from about 20:16Z. Amended by the 15:31 ET decision-window run (20:35Z) with the swing sleeve orders. Amended again by the 15:46 ET run (20:49Z): LEVX NIGHT decision and a swing re-run that sold TGT. Amended by the first post-bell run (16:01 ET, 21:02Z): BBW's last candle, your MUU option trades, and the post-bell drawdown reading.*

**Today in one line:** QQQ is up **+4.27%** at **666.20** (prior close 638.94), still under its 200-day average (about 686.8). SOXX is up **+7.89%** at 147.64, also under its 200-day (about 162.6). TQQQ is 51.27 (+12.8%), SOXL 44.61 (+24.0%), NVDL 11.18 (+24.4%).

**Agent orders today:** seven, all filled. LEVX DAY leg **bought TQQQ** $347.97 (7.051592 sh @ 49.3463) at 10:01 ET, order 6b23f958. The decision window (15:31 ET run) **sold PANW, VLO and MPC** and **bought TGT**; the 15:46 ET re-run **sold TGT** again and LEVX's NIGHT decision **sold TQQQ** (details below). **Your own trades today (found by the post-bell run):** you bought **2 MUU 2026-12-18 15.25 calls @ 2.05** ($410, 20:51Z), sold **1 @ 2.30** ($230, +$25, 20:59Z), and have an open order to buy **1 MUU 2026-12-24 19 call @ 0.95** (unfilled at 21:02Z). The one 12-18 call you still hold (mark 2.60, $260) **expires tomorrow**; Robinhood's sellout time is 3:30 pm ET. The agent records it and never closes it. Sleeve money now excludes it.

## 1. Sleeves (SWING_Q 33% / SWING_M 24%, 2.4% a pick) — decision window amended 20:35Z
*Decided by the 15:31 ET run on prices at 20:31Z: sleeve money $3,678.12, base $3,494.21, per-pick target $83.86.*
- **SWING_Q** holds nothing and stays flat. QQQ 665.87 is under its 200-day average (686.79), so the RSI2 and IBS legs cannot turn on (RSI2 91.5, IBS 0.958 anyway). Target $0.
- **SWING_M orders (all filled 20:31-20:32Z):**
  - **Sold PANW** 0.228301 sh @ 465.425 = $106.26, **+$2.38**. IBS leg off (0.975 > 0.8). Order 6b2446bd.
  - **Sold VLO** 0.302324 sh @ 348.0885 = $105.24, **+$4.82**. RSI2 leg off (348.18 above its 5-day average 334.48), IBS 0.949. Order 6b2446bf.
  - **Sold MPC** 0.141636 sh @ 353.1924 = $50.02, **−$2.34**. RSI2 leg off (353.31 above its 5-day average 344.20), IBS 0.943. Order 6b2446c0.
  - **Bought TGT** $83.86 = 0.5162 sh @ 162.4561. Its IBS leg is still on from the 12-16 close (yesterday's 15:46 run sold it at an intraday IBS of 0.833; the close put it back in). Order 6b2446c5.
  - **Kept MRNA** 0.403208 sh (avg 249.97, now 247.75, **−$0.90**). IBS leg on (0.151).
  - MU, DELL, WDC, AMD, CRWD: no leg on (DELL and WDC are under their 200-day averages). Nothing held.
- **15:46 ET re-run (prices at 20:46Z):** decide() turned **TGT off**: its intraday IBS rose to **0.897** (> 0.8) as it traded up to 162.78. **Sold TGT** 0.5162 sh @ 162.80 = $84.04, **+$0.18**, order 6b244a2e, 14 minutes after the 15:31 run bought it. MRNA still on (IBS 0.154), kept. Every other target unchanged at $0.
- **Execution note:** TGT has now flipped across the IBS 0.8 line between the 15:31 and 15:46 runs on two sessions in a row (sold at 0.833 on 12-16, back in at the close; bought 12-17 at 15:31, sold at 0.897 at 15:46). The cost so far is pennies. No rule was changed (standing ban); it is reported so you can see it.
- Realized today on the four swing sales: **+$5.04**.

## 2. BBW (NVDL, 20%)
- No candle through the day's last candle (20:45Z, 15:45-16:00 ET, NVDL closed 11.13) gave a signal, and nothing is held.
- **NVDU and NVDA are still waiting for your decision.** They have been proposed since 2026-11-02.

## 3. LEVX (10%, live, sleeve $349.64)
- **Morning:** nothing was held overnight, so there was nothing to sell.
- **DAY leg (TQQQ):** **ON since the 10:00 check** (reference 47.97, today's open; bought at 49.3463). Every check through 15:00 held. Held 7.051592 sh worth **$361.50** at 51.265, **+$13.53** (+3.9%), against a target of $349.64 (1.03x, inside the band, no trim). The 15:46 ET run cuts the DAY position to the NIGHT target.
- **NIGHT decision (15:46 ET, 20:47Z):** QQQ 665.21 is under its 200-day (686.79) and SOXX 147.37 under its own (162.57), so the target is **$0 for both funds**. **Sold the TQQQ DAY position** 7.051592 sh @ 51.015 = $359.74, **+$11.77 (+3.38%)**, order 6b244a2c (slippage 7.8 bp against the 51.055 mid). Nothing is held tonight.

## 4. Legacy book and options
- The legacy run-off closed on 2026-10-14. No open agentic options. **Your own:** 1 MUU 2026-12-18 15.25C (bought 2 @ 2.05, sold 1 @ 2.30), mark 2.60 = $260, expires tomorrow; plus an open buy order for 1 MUU 2026-12-24 19C @ 0.95.
- **PCS:** the first entry is due Monday 2026-12-21 and needs prompt v22 pasted before 15:20 ET that day. This run is on v21, so it takes no PCS action.

## 5. Growth paper book (marked 20:17Z)
- It is worth **$249.32** against $252.17 of cost (**−1.13%**). ANET +21.1%, NET +0.6%, SNOW −2.5%, LLY −3.8%, CRWD −11.4%. Paper only: no orders.

## 6. Money and drawdown
- **Post-bell reading (21:02Z, official closes):** total **$3,754.67**, cash $3,397.01, buying power $3,301.99 (your pending $95 MUU order holds the difference). MRNA 0.403208 sh @ 242.06 ($97.60, −$3.19 unrealized). **Your own positions $260.00** (the MUU call), so sleeve money is **$3,494.67** (base $3,319.94, reserve $174.73, deployable $3,127.26). Sleeves **+0.80% today**, **+3.82% month to date**, **−5.29% since 2026-09-30**; QQQ closed 667.51, **+4.47% today**, +1.42% month to date, −9.76% since 2026-09-30. Drawdown **−7.34%** from the 2026-10-09 high; $478 of further sleeve loss to the −20% notice and $666 to the −25% halt (smaller than at 20:48Z because sleeve money shrank by the $180 you put into options). Action: none.
- **After the 15:46 ET orders (20:48Z):** total **$3,677.03**, cash $3,577.08; only MRNA ($99.95) is held. Your own positions $0, so sleeve money is **$3,677.03** (base $3,493.18, deployable $3,393.23). Sleeves **+0.86% today**, **+3.89% month to date**, **−5.23% since 2026-09-30**; drawdown **−7.28%** from the 2026-10-09 high, $505 of further sleeve loss to the −20% notice and $703 to the −25% halt. Action: none. Realized equity P/L today **+$16.81** across five closing trades.
- *Earlier reading (20:17Z), kept for the record:*
- **Total $3,680.38**, of which $2,955.64 is cash. **Your own positions: $0.** **Sleeve money is $3,680.38**: base $3,496.36, reserve $184.02, deployable **$2,771.62**.
- **Sleeves:** **+0.96% today**, **+3.98% month to date** and **−5.15% since 2026-09-30**. QQQ over the same periods: today **+4.27%**, month to date **+1.22%** (666.20 against 658.15 on 11-30), and **−9.94%** since 2026-09-30 (739.71 that day).
- **Drawdown −7.19%** from the 2026-10-09 high. Another **$508** of sleeve loss would reach the −20% notice and **$706** the −25% halt. Action: none.

## 7. Tomorrow and what is due
- LEVX morning: nothing held overnight, nothing to sell.
- **PCS entry Monday 2026-12-21** (needs v22 pasted before 15:20 ET).
- **Early close 2026-12-24:** that day's swing decision window is 12:20-12:52 ET.
- Turn of the month: the TOM leg turns on at the 12-31 window.
