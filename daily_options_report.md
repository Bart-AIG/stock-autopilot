# Daily report: trading day 2026-12-30 (Wednesday, session 21 of December)

*Written by the 15:16 ET run (prompt v22), before the 15:20-15:52 ET decision window. The decision run amends it with the swing orders. Prices are as of 15:16 ET.*

**Today in one line:** no trades so far, and the account has been all cash through a down day. QQQ **667.23, −1.11%** (prior close 674.72), further under its 200-day average (689.70). SPY 727.97, −1.13%. SOXX 137.28, −1.93%, also under its 200-day. The sleeves are **0.00%** on **$3,874.37**.

**About $2,098 of buying is due in the next half hour.** The turn-of-the-month rule starts with today's close, so the decision run should buy QLD and all 10 SWING_M picks.

## Orders today
None as of 15:16 ET.

Expected in the decision window (from a trial run of `sleeves.py decide` at 15:16 ET prices; nothing was sent):

| Order | Dollars | Why |
|---|---|---|
| Buy QLD | $1,214.61 | Turn of the month |
| Buy MRNA, MU, DELL, PANW, WDC, AMD, VLO, MPC, TGT, CRWD | $88.34 each, $883.40 in total | Turn of the month |

This rule buys whatever the 200-day averages say. That is how it was tested.

## Sleeves
- **SWING_Q (QLD, 33% of base):** flat until the decision window. QQQ's RSI(2) is 10.2, but it is under its 200-day, so neither dip rule can buy. Only the turn-of-the-month rule is on.
- **SWING_M (24%, 2.4% a pick):** flat until the decision window.
- **BBW (20%):** flat. No entry signal on any NVDL candle through 3:15 pm ET; NVDL is $10.42, −5.9% today. Three trades so far, none a winner, −$31.29 before the payout covered below.
- **LEVX (10%, live, sleeve $368.07):** nothing was held overnight. The TQQQ DAY check was off at every half hour from 10:00 to 15:00 ET (the 15:00 check read $51.32 against a $54.91 breakout line). The last DAY check is at 15:30 ET. The NIGHT decision is at 15:46 ET: with QQQ and SOXX both under their 200-day averages, both weights are 0 at these prices.
- **PCS (13%, live):** no position. Next entry 2027-01-19.
- **Legacy book:** closed 2026-10-14. **Options:** none open in the account.

## Capital and drawdown
- Total value **$3,874.37**, all cash. Ryan's own positions: **none**, so sleeve money is the same **$3,874.37**. Base $3,680.65, reserve $193.72, deployable $3,680.65.
- Sleeve index 0.944954 against a high-water mark of 1.022029 (2026-10-09): **−7.54%**. That is **$522.06** of further sleeve loss before the −20% notice and **$731.58** before the −25% halt. Action: none.
- Realized equity P/L, all time (broker): **+$137.07**.
- **NVDL payout:** the cash balance has not changed since yesterday's sales, so the likely payout of about $19.86 has not arrived.

| | Sleeves | QQQ |
|---|---|---|
| Today | 0.00% | −1.11% |
| December to date | +3.59% | +1.38% |
| Since 2026-09-30 | −5.50% | −9.80% |

## Growth paper (no real orders)
5 names, cost $252.17, value **$271.65 (+7.7%)**: ANET +28.3%, NET +14.4%, SNOW +3.6%, CRWD −0.4%, LLY −2.9%.

## What's next
- **Tomorrow, 12-31, is the last trading day of the month.** The turn-of-the-month rule stays on through the closes of 12-31 and 1-4 to 1-6.
- **First session of January (1-4):** new SWING_M picks, the BBW monthly review and the growth scorecard.
- **Waiting on Ryan (not urgent):** whether the BBW stop should adjust for fund payouts, and whether to add NVDU or NVDA, which passed the BBW search and have been proposed since 11-02. Both follow the same stock as NVDL.
