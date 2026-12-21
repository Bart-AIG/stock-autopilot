# Daily report: trading day 2026-12-21 (Monday, session 15 of December)

*Written by the 15:16 ET run (20:17Z, prompt v21). Amended by the 15:31 ET decision-window run (20:31Z) with the swing orders. Amended again by the 15:46 ET run (20:47Z) with the LEVX NIGHT decision and a final window check.*

**Today in one line:** QQQ **677.16, +0.06%** (adjusted prior close 676.72; QQQ went ex-dividend today, unadjusted close 677.90). It is still under its 200-day average. SOXX 145.66, **−2.07%**, also under its 200-day. TQQQ 54.00 (+0.2%), SOXL 42.60 (−5.9%), NVDL 11.635 (−0.2%), MRNA 246.43 (+2.4%).

**Agent orders today (three, all filled):**
- **BBW NVDL bought** $719.09 = 61.565924 sh @ 11.68 at 15:01:49Z (entry on the 14:45Z candle; target 20% of base). Order 6b293f5d.
- **BBW NVDL sold** 61.565924 sh @ 11.615 at 19:16:32Z, **−$4.02 (−0.56%)** including a $0.02 fee. The exit was `loss_time`: after 17 candles the close (11.6199) was below entry, so the 10-candles-if-losing rule closed it. The peak close was 12.015 (+2.9%) at 15:30Z. Not late. Order 6b297b10.
- **SWING_M TGT bought** $86.26 = 0.540408 sh @ 159.62 at 20:31:49Z (decision window). IBS leg on: IBS 0.137 with TGT 159.63 above its 200-day 143.39. Order 6b298cb5.

## Sleeves
- **SWING_Q (QLD, 33% of base):** **flat tonight.** At 15:31 ET QQQ 676.79 was under its 200-day average (687.53), so neither the RSI(2) leg (88.1) nor the IBS leg (0.445) can enter, and today is not TOM.
- **SWING_M (24% of base, 2.4% a pick, $86.26 each):** holding **MRNA 0.403208 sh** (cost 249.97, 245.66 at 15:31, **−$1.74**; kept, IBS leg still on: it exits at IBS > 0.8 or 5 sessions, today 0.741) and **TGT 0.540408 sh** (bought today, IBS 0.137). MU, DELL, PANW, WDC, AMD, VLO, MPC, CRWD: no leg on (MU, DELL, WDC under their 200-day averages; the rest RSI(2) 61-98 and IBS above 0.2).
- **BBW (20%):** NVDL flat after the round trip above. 20:00Z candle: no signal. Strategy return since start is in `bbw_state.json`; no pause condition.
- **LEVX (10%, live):** nothing held overnight (morning: nothing to sell). DAY leg (TQQQ) was **off at every check** from 10:00 to 15:00 ET: reference 54.67, and TQQQ never closed a :00/:30 bar above it (high close of the day about 53.99). **NIGHT (15:46 ET): nothing held tonight.** QQQ 676.24 vs its 200-day 687.52, SOXX 145.65 vs 162.95: both under, so both weights are 0 (sleeve $359.33). No order.
- **PCS (13%): not traded today.** Today was the first entry day (the session after the 12-18 monthly expiration). Every run today was invoked with **prompt v21**, and the rule is that no PCS spread opens from a v21 run. The notice went to Ryan at 09:31 ET. If v22 is not pasted before 15:52 ET, **the January cycle is missed** (a missed entry day is a missed month). The 13% sits in cash.
- **Legacy book:** closed 2026-10-14. **Options:** none open. Ryan sold his own SOXX 12-31 147P x2 @ 5.00 at 14:56Z ($1,000, flat against his $1,000 basis).

## Capital and drawdown (20:16Z)
- Total value **$3,783.71**; cash $3,684.35, with a **$100 deposit pending**. Ryan's own positions: **none**, so sleeve money = **$3,783.71**. Base $3,594.52, reserve $189.19, deployable **$3,495.16**.
- Sleeve index 0.947222 against a high-water mark of 1.022029 (2026-10-09): **−7.32%**. That is **$517.69** of further sleeve loss before the −20% notice and **$721.81** before the −25% halt. Action: none.
- **Sleeves vs QQQ:** today −0.05% vs QQQ +0.06%; month to date **+3.84%**; since 2026-09-30 **−5.28%** vs QQQ **−8.46%** (739.71 → 677.16).

## Growth paper (no real orders)
5 names, cost $252.17, value **$262.19 (+3.97%)**: ANET +27.5%, NET +8.9%, SNOW +0.9%, LLY −5.0%, CRWD −5.5%. Monday exit check was done at 10:31 ET; no exit.

## Monday duties (done by the 10:31 ET run)
BBW weekly search, growth paper exit check and the weekly scorecard are in the 15:32Z journal entry.

## Tomorrow and what's due
- **12-22 (Tue):** ordinary session. Not TOM.
- **12-24 (Thu): early close at 1:00 pm ET.** The swing window moves to **12:20-12:52 ET**. LEVX runs a morning exit only.
- **TOM** starts on the last trading day of December (12-31) and runs through the first 3 sessions of January.
- **PCS:** if v22 is pasted after today, the next entry day is the session after the January monthly expiration (2027-01-15), so 2027-01-19.

**15:46 ET re-check (20:47Z):** `sleeves.py decide` on fresh prices printed the same book as 15:31: MRNA (IBS 0.601) and TGT (IBS 0.131) held through the close at $86.24 target each, QLD and the other 8 picks off. BBW NVDL no signal on the 20:30Z candle. Drawdown -7.35% from the high-water mark (index 0.946889; $516 of further sleeve loss to the -20% notice, $720 to the -25% halt). Today -0.08%, month to date +3.80%, since 2026-09-30 -5.31%. No orders.
