# Daily report: trading day 2026-12-18 (Friday, session 14 of December)

*Written by the 15:16 ET run (20:18Z, prompt v21). **Amended by the 15:46 ET run (20:46Z)**: the swing window placed no order, and the LEVX NIGHT decision sold the TQQQ DAY position (below).*

**Today in one line:** QQQ is **676.25, +1.33%** (prior close 667.39), still under its 200-day average. SOXX is 148.13, **−0.44%**, also under its 200-day. TQQQ 53.52 (+3.9%), SOXL 44.87 (−0.5%), NVDL 11.48 (+3.3%), MRNA 241.53 (−0.2%).

**Agent orders today (three, all filled):** LEVX DAY leg **bought TQQQ** $331.98 (6.25669 sh @ 53.06) at the 11:30 ET check, order 6b255ff6. At 13:01 ET it **sold 2.15558 sh @ 53.205** ($114.72, +$0.31), order 6b257517, because your SOXX put purchase cut sleeve money and the TQQQ target with it. At 15:46 ET the NIGHT decision **sold the remaining 4.10111 sh @ 53.595** ($219.80, **+$2.19**), order 6b259baa. **Your own trades today:** you bought **2 SOXX 2026-12-31 147 puts** for $1,000 (17:49Z, @ 5.50 and 4.50), and sold your **26 MUU 2026-12-18 15.25 calls @ 0.15** at 18:17Z (−$15 on the 26; +$10 with yesterday's partial sale).

## 1. Sleeves (SWING_Q 33% / SWING_M 24%, 2.4% a pick)
- Window runs at 15:31 and 15:46 ET: `sleeves.py decide` kept MRNA (IBS leg on) and turned every other target off. **No swing orders today.**
- **SWING_Q** holds nothing. QQQ is under its 200-day, so the RSI2 and IBS legs cannot turn on. Target $0 unless that changes.
- **SWING_M** holds **MRNA** 0.403208 sh (avg 249.97, now 241.53, **−$3.41**), bought 2026-12-09. Nothing else held.

## 2. BBW (NVDL, 20%)
- No candle through 20:00Z (15:00-15:15 ET) gave a signal. Nothing held.
- **NVDU and NVDA are still waiting for your decision** (proposed since 2026-11-02).

## 3. LEVX (10%, live, sleeve $255.13 at sleeve money $2,685.61)
- **Morning:** nothing held overnight. `levx_inputs.json` was stale at the open (its GitHub-cron builds all ran before yesterday's close); the 09:31 ET run started the build by hand and fresh inputs were on master at 14:32Z, so no decision used stale inputs.
- **DAY leg (TQQQ):** off at the 10:00-11:00 checks, **ON from the 11:30 check** (close 52.9561 above the reference 51.51 plus its usual move). Bought $331.98 @ 53.06. Trimmed $114.72 @ 53.205 at 13:01 ET when the target fell to $218.10. Every check through 15:00 held. Now 4.10111 sh worth **$219.49** (+$1.89) against a target of $255.13: under 0.9x, but a top-up needs a fresh entry signal (buy_ok false), so none.
- **NIGHT decision (15:46 ET):** QQQ 676.47 vs its 200-day 687.13, SOXX 148.11 vs 162.75: both under, so tonight's target is **$0 for TQQQ and SOXL**. The TQQQ DAY position was sold at 53.595 (mid 53.575, −3.7 bp slippage); the day's TQQQ trades made **+$2.50** in total. Nothing held overnight.

## 4. Legacy book and options
- Legacy run-off closed 2026-10-14. No open agentic options.
- **Your own:** 2 SOXX 2026-12-31 147P, cost $1,000, mark 4.05 (bid 3.90 / ask 4.20) = **$810, −$190**, delta −0.44, theta −$17/day per contract. The agent records it and never closes it. Your MUU 12-18 calls are all sold.
- **PCS:** the first entry is due **Monday 2026-12-21** in the decision window. It needs **prompt v22 pasted before 15:20 ET Monday**; a v21 run takes no PCS action.

## 5. Growth paper book (marked 20:17Z)
- Worth **$256.98** against $252.17 of cost (**+1.91%**). ANET +24.7%, NET +3.2%, SNOW +0.4%, LLY −4.7%, CRWD −6.1%. Paper only.

## 6. Money and drawdown (20:17Z)
- **Total $3,495.61**, cash $2,368.65. **Your own positions: $810** (the SOXX puts), so **sleeve money is $2,685.61**: base $2,551.33, reserve $134.28, deployable $2,234.37.
- **Sleeves:** **+0.07% today**, **+3.89% month to date**, **−5.23% since 2026-09-30**. QQQ: **+1.33% today**, **+2.75% month to date** (658.15 on 11-30), **−8.58% since 2026-09-30** (739.71).
- **Drawdown −7.27%** from the 2026-10-09 high. Another **$369** of sleeve loss reaches the −20% notice and **$513** the −25% halt (smaller than yesterday because the SOXX puts moved $810 out of sleeve money). Action: none.
- Realized equity P/L today on agent trades: **+$2.50** (TQQQ +$0.31 trim, +$2.19 NIGHT sell). Drawdown at 20:47Z: −7.26%, action none.

## 7. Week ending 2026-12-18 (Friday review, amended 15:46 ET with the last trade of the week)
- **Agent equity closes this week: 12, net +$7.68** (8 wins, 4 losses; the 15:46 ET TQQQ sale added +$2.19 from its fill, P/L to be confirmed on the broker's trade history). SWING_M: CRWD −3.40 / +0.98, PANW +3.78 / +2.38, TGT −8.96 / +0.18, VLO +4.82, MPC −2.34. LEVX: TQQQ −4.03 (12-14), +11.77 (12-17), +0.31 (12-18 trim), +2.19 (12-18 NIGHT sell). BBW: no trades.
- **Week:** sleeves index 0.94198 (12-11, 15:46 ET reading) to 0.94768, **about +0.6%**; QQQ 640.57 to 676.25, **+5.57%**. SWING_Q held nothing all week (QQQ under its 200-day), which is most of the gap.
- **Execution:** every decision-window run fired (15:31 and 15:46 ET, Mon-Thu) and traded what `sleeves.py decide` printed. One missed slot: **12-17 11:01 ET** (no run landed); the 11:16 run applied the 11:00 LEVX check with no exit due, so nothing was lost. No late exits, no stale DAY entries, no null targets, no DAY position carried overnight. Best execution: the 12-17 LEVX DAY trade (in at 49.35 with −1.8 bp slippage, out at 51.02, +3.4%). Worst: TGT flipping across the IBS 0.8 line between the 15:31 and 15:46 runs on 12-16 and 12-17 (−$8.96 then +$0.18); no rule changed (standing ban).

## 8. Monday and what is due
- LEVX morning: nothing held overnight (NIGHT target $0).
- **PCS entry Monday 2026-12-21** (needs v22 pasted before 15:20 ET).
- **Monday weekly check** (after 10:30 ET) and the BBW weekly search.
- **Early close 2026-12-24:** that day's swing decision window is 12:20-12:52 ET.
- Turn of the month: the TOM leg turns on at the 12-31 window.
