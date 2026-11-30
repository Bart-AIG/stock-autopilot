# Daily report: trading day 2026-11-30 (Monday, last session of November)

*Written by the 15:16 ET run (20:16Z, prompt v20). Figures are from the broker at about 20:16Z. Section 1 amended by the 15:31 ET decision-window run (20:31Z) with the sleeve orders.*

**Today in one line:** a second up day after the holiday. QQQ **+1.12%** at 658.30 (prior close 650.99), still under its 200-day average (about 683). SOXX **+3.07%** at 138.18. NVDL **−0.76%** at 13.695.

**Agent orders today:** 8 sleeve buys in the decision window (20:31:53-20:32:05Z), all filled: QLD $1,046.23 and $78.47 each of MRNA, LITE, MU, DELL, WDC, MRVL, VIAV. $1,595.52 in total.

**Your own trades today (agentic account):** you bought **1 SOXL 2026-12-04 40P** at 3.22 (18:48Z) and your 3.50 sell limit filled at **20:11Z**: **+$28.00** realized. You still hold **1 NFLX 2027-06-17 call** (mark about $878). The agent never closes your positions.

## 1. Sleeves (SWING_Q 40% / SWING_M 30%)
- **Turn-of-month leg is ON** (last trading day of November, and the first 3 sessions of December). `sleeves.py decide` at 20:31:28Z on sleeve money $2,753.23: all 11 targets in, on the TOM leg only. QQQ 658.86 is below its 200-day (683.98), so the RSI2 and IBS legs are off for SWING_Q.
- **Bought (all filled):**

  | Name | Sleeve | $ | Fill | Shares | Order |
  |---|---|---|---|---|---|
  | QLD | SWING_Q (40%) | 1,046.23 | 73.53 | 14.228614 | 6b0ddd38 |
  | MRNA | SWING_M | 78.47 | 242.08 | 0.324149 | 6b0ddd3b |
  | LITE | SWING_M | 78.47 | 547.4778 | 0.143330 | 6b0ddd3c |
  | MU | SWING_M | 78.47 | 697.69 | 0.112471 | 6b0ddd3e |
  | DELL | SWING_M | 78.47 | 326.336 | 0.240457 | 6b0ddd40 |
  | WDC | SWING_M | 78.47 | 321.8273 | 0.243826 | 6b0ddd41 |
  | MRVL | SWING_M | 78.47 | 145.99 | 0.537502 | 6b0ddd43 |
  | VIAV | SWING_M | 78.47 | 30.295 | 2.590196 | 6b0ddd44 |

- **Kept** (held, TOM on): ILMN 0.368508 (cost 205.07, 212.50 now), VLO 0.228449 (330.80, 338.26), MPC 0.210889 (358.34, 370.34). No resize: this is not the first session of a month.
- Trade approvals are off; every symbol was tradable and fractional. No order deviated from decide().

## 2. BBW (NVDL, 20%)
- No position. Every candle through 15:00-15:15 ET: **no signal**. The weekly search ran at the 10:31 ET run (results in `bbw_state.json` `last_search`); NVDU and NVDA remain proposed and waiting for your decision; nothing new was added.

## 3. LEVX (10%, live)
- Morning: nothing held from Friday (half day, no night position).
- DAY leg (TQQQ): not in at any check from 10:00 to 15:00 ET (reference 49.95; TQQQ 50.51 now). No DAY trades.
- NIGHT decision at 15:46 ET: QQQ and SOXX are both under their 200-day averages, so **no night position is expected**. *The 15:46 run confirms it.*

## 4. Legacy book and options
- Legacy run-off: closed since 2026-10-14. No agentic options are open.

## 5. Growth paper book (marked 20:17Z)
- Value **$181.44** on $196.46 cost (**−7.6%**). NET −9.5% (328.62), CRWD −14.2% (233.66), LLY +1.7% (1,401.83), ANET +0.2% (181.51, added today at 181.24). One slot empty. All above rising 200-day averages; none near the −25% line.

## 6. Money and drawdown
- Total **$3,630.25**. Your positions (NFLX call) **$878.00**. **Sleeve money $2,752.25** (up from $2,402 at 15:01 ET because your SOXL put sale returned $350 to cash); base $2,614.64; reserve $137.61; deployable $2,381.92.
- Sleeves: **+0.22% today**, −0.18% month to date, **−8.75% since 2026-09-30** (QQQ −11.01% since its 739.71 close that day).
- Drawdown **−10.72%** from the high-water mark (2026-10-09). **$286.03** more sleeve loss to the −20% notice, **$440.17** to the −25% halt.

## 7. Next session (Tuesday 2026-12-01, first session of December)
- Turn-of-month leg stays on (first 3 sessions of December).
- New SWING_M picks from the November closes, the first-session resize check, the BBW monthly review and the growth scorecard; the December growth notional is fixed.
- Next half day: 2026-12-24.
