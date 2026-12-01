# Daily report: trading day 2026-12-01 (Tuesday, first session of December)

*Written by the 15:16 ET run (20:16Z, prompt v21). Figures are from the broker at about 20:17Z. The 15:20-15:52 ET decision-window run amends section 1 with the sleeve orders.*

**Today in one line:** a third straight up day. QQQ **+1.74%** at 669.57 (prior close 658.15), still under its 200-day average (about 684). SOXX **+5.14%** at 145.00, also under its 200-day (about 162). NVDL **+6.1%** at 14.93.

**Agent orders today (all filled):** LEVX bought TQQQ $265.47 at 51.745 (10:02 ET) and sold it at 51.745 (10:32 ET), a flat round trip. BBW bought NVDL $522.46 at 14.97 (10:17 ET) and sold it at 14.9245 (13:02 ET), **−0.30% / −$1.61**. No swing orders yet.

**Your own trades today (agentic account):** at 19:24Z you bought **2 TQQQ 2026-12-04 54C** ($218) and **MUU 2026-12-04 14C**, 2 at once and 4 more filled at 0.70 at 19:34Z (**6 contracts, $414**). You still hold **1 NFLX 2027-06-17 call**. Your options are marked at **$1,494**. They expire Friday; the agent never closes them.

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **Turn-of-month leg is ON** (sessions 1-3 of December). QQQ is below its 200-day, so SWING_Q's RSI2 and IBS legs are off; QLD is held on the TOM leg.
- **Held now:** QLD $1,079.84 (+3.2%); SWING_M: MRNA $78.25 (−0.3%), MU $82.27 (+4.8%), DELL $84.83 (+8.1%), WDC $80.92 (+3.1%), VLO $79.71 (+5.5%), MPC $80.12 (+6.0%), LITE $83.67 (+6.6%), MRVL $82.83 (+5.6%), VIAV $85.09 (+8.4%), ILMN $77.90 (+3.1%).
- **December picks** (from the November closes): MRNA, MU, DELL, PANW, WDC, AMD, VLO, MPC, TGT, CRWD. LITE, MRVL, VIAV and ILMN left the list, so the window sells them. PANW, AMD, TGT and CRWD are new and are buys while TOM is on.
- **First-session resize check:** your option buys cut sleeve money to $2,188, so targets are smaller than what is held. QLD is about 30% over its ~$832 target, and several SWING_M names are more than 25% over their ~$62 targets. Expect trims. `sleeves.py decide` in the window sets the exact orders, and deployable cash is only $183 before the sells.

## 2. BBW (NVDL, 20%)
- One trade today: entry on the 15:00Z candle, filled 14.97 (10:17 ET). It peaked at a 15.285 close, then exited on the 10-candle losing rule (17:45Z candle close 14.905, under entry). Filled 14.9245 at 13:02 ET: **−0.30%, −$1.61** with fees. Flat since; no signal through the 20:00Z candle.
- Monthly review (10:31 ET): NVDL **KEEP**. **NVDU and NVDA are still proposed and waiting for your decision** (proposed since 2026-11-02; both share NVDL's underlying).

## 3. LEVX (10%, live)
- Morning: nothing held overnight.
- DAY leg (TQQQ): entered at the 10:00 check, out at 10:30. Flat round trip (51.745 in and out; slippage −13.5 bp in, −38.7 bp out against the mid). Off at every check since.
- NIGHT decision at 15:46 ET: QQQ and SOXX are both under their 200-day averages, so **no night position is expected**. *The 15:46 run confirms it.*

## 4. Legacy book and options
- Legacy run-off: closed since 2026-10-14. No agentic options are open. Your TQQQ, MUU and NFLX calls are yours alone.

## 5. Growth paper book (marked 20:02Z)
- Value **$184.89** on $196.46 cost (**−5.9%**): NET −8.1%, CRWD −14.1%, LLY +0.3%, ANET +9.0%. One slot empty. December notional fixed today.
- **November scorecard:** paper −7.6% vs QQQ −4.7%; since 10-05, −14.9% vs QQQ −13.0% and QLD −26.5%. It has trailed QQQ in both months, so going live is **not recommended**.
- CRWD is now also a December SWING_M pick. The Monday research decides whether to swap it.

## 6. Money and drawdown
- Total **$3,682.32**. Your positions (options) **$1,494.00**. **Sleeve money $2,188.32**, down from $2,753 yesterday because your option buys moved cash into your own positions. Base $2,078.90; reserve $109.42; deployable $183.44.
- Sleeves: **+2.39% today** and month to date. **−6.60% since 2026-09-30**, against QQQ's −9.48% since its 739.71 close that day.
- Drawdown **−8.61%** from the high-water mark (2026-10-09). **$272.65** more sleeve loss to the −20% notice, **$392.38** to the −25% halt.

## 7. Next session (Wednesday 2026-12-02)
- Turn-of-month leg stays on (sessions 2-3 of December); it turns off after Thursday's close unless an RSI2 or IBS leg is on.
- Your TQQQ and MUU calls expire Friday 2026-12-04.
- Next half day: 2026-12-24.
