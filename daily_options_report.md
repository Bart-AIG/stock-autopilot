# Daily report: trading day 2026-12-29 (Tuesday, session 20 of December)

*Written by the 15:16 ET run and amended by the 15:31 ET decision run (prompt v22) with the swing orders. Prices are as of 15:31 ET.*

**Today in one line:** all four stock holdings were sold at 15:32 ET because their rules turned off, for a combined **+$13.95**. The account is now all cash. QQQ **674.71, −0.58%** (prior close 678.67), still under its 200-day average (689.36). SPY 736.36, −0.30%. SOXX 139.97, −1.85%, also under its 200-day (163.70). The sleeves are **−0.34%** on **$3,874.37**.

## Orders today
| Order | Shares | Price | Dollars | Why |
|---|---|---|---|---|
| Sell NVDL (09:46 ET) | 63.179640 | $11.28 | $712.87 (−$25.70) | BBW 2.5% stop: the 9:30-9:45 candle closed at $11.35, below the $11.40 stop line |
| Sell MRNA (15:32 ET) | 0.379986 | $252.73 | $96.03 (+$7.40) | RSI(2) leg off: price above its 5-day average |
| Sell VLO (15:32 ET) | 0.235340 | $377.35 | $88.81 (+$2.48) | IBS leg off: 0.93, above 0.8 |
| Sell MPC (15:32 ET) | 0.243185 | $376.18 | $91.48 (+$2.85) | IBS leg off: 0.92, above 0.8 |
| Sell TGT (15:32 ET) | 0.540408 | $161.88 | $87.48 (+$1.22) | IBS leg off: 0.80, and its 5th session |

No buys. Every target was executed as `sleeves.py decide` printed it.

**Most of the NVDL drop was probably a cash distribution, not a fall in the fund.** Robinhood cut NVDL's previous close from $11.67 to $11.36 this morning, which looks like a payout of about $0.31 a share. I have not confirmed it with a second source. If it is right:
- About **$19.86** is still due in cash, so the trade really lost about $6 (−0.8%), not $25.70 (−3.5%).
- Allowing for the payout, the 9:45 price was still above the stop line, so the stop would not have fired then. NVDL has since slipped to $11.06, so selling did not cost money.
- The figures below leave the payout out, so they read about 0.5% low.

**A decision for Ryan (not urgent):** the BBW rule reads raw prices, so any large payout can set off the stop. Adjusting the stop for payouts would be a rule change, and no scheduled run may make one. To change it, raise it in a live session.

## Sleeves
- **SWING_Q (QLD, 33% of base):** flat, no rule on. RSI(2) 29.5, IBS 0.23, and QQQ is under its 200-day, so neither dip rule can buy.
- **SWING_M (24%, 2.4% a pick):** flat after the four sales. No other pick had a rule on: MU (RSI(2) 1.5, IBS 0.05) and WDC (IBS 0.13) are oversold but sit under their 200-day averages. DELL, PANW, AMD and CRWD had no dip signal.
- **BBW (20%):** flat since the NVDL sale. No new entry signal on any candle through 3:30 pm ET. Three trades so far, none a winner: −$31.29 before the payout. The strategy is about 4% below its high; it pauses itself at 20%.
- **LEVX (10%, live, sleeve $368.00):** nothing was held overnight, so there was nothing to sell this morning. The TQQQ DAY check was off every half hour from 10:00 to 15:30 ET (the 15:30 check read $52.98, below the $54.01 prior close). The NIGHT decision is at 15:46 ET. With QQQ and SOXX both under their 200-day averages, both NIGHT weights are 0 at these prices.
- **PCS (13%, live):** no position. Next entry 2027-01-19. The 13% is in cash.
- **Legacy book:** closed 2026-10-14. **Options:** none open in the account.

## Capital and drawdown (after the sales)
- Total value **$3,874.37**, all cash. Ryan's own positions: **none**, so sleeve money is the same **$3,874.37**. Base $3,680.65, reserve $193.72, deployable $3,680.65.
- Sleeve index 0.944890 against a high-water mark of 1.022029 (2026-10-09), read just before the sales: **−7.55%**. That is **$521.80** of further sleeve loss before the −20% notice and **$731.31** before the −25% halt. Action: none.
- Realized equity P/L, all time (broker): **+$123.13** before today's four stock sales, which add about $13.95.

| | Sleeves | QQQ |
|---|---|---|
| Today | −0.34% | −0.58% |
| December to date | +3.58% | +2.52% |
| Since 2026-09-30 | −5.51% | −8.79% |

## Growth paper (no real orders)
5 names, cost $252.17, value **$266.61 (+5.7%)**: ANET +29.0%, NET +9.6%, SNOW +3.0%, LLY −1.8%, CRWD −3.5%.

## What's next
- **Tomorrow, 12-30, is a big buying day.** The turn-of-the-month rule holds through the closes of 12-31 and 1-4 to 1-6, so it buys in the 12-30 decision window (15:20-15:52 ET), whatever the 200-day averages say. At today's sizes that is about **$1,215 of QLD and $88 of each of the 10 SWING_M picks, about $2,098 in total**. The 15:16 version of this report gave the start as 12-31; the buying is on 12-30.
- **First session of January:** new SWING_M picks, the BBW monthly review and the growth scorecard.
- **Still waiting on Ryan:** NVDU and NVDA passed the BBW search and have been proposed since 11-02. Both follow the same stock as NVDL.
