# Strategy report - INTRADAY  (2026-12-15 17:07 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AMGN | A+ | 12/12 | #2 | 21 EMA pullback | Other |  |  |  | 466.33 | 13.7 | 466.33 | 442.9 | 485.35 | -5.0% |
| PG | A+ | 12/12 | #3 | RSI2 dip | Other |  |  |  | 172.56 | 4.1 | 172.56 | 169.1 | 177.08 | -2.0% |
| CME | A+ | 12/12 | #4 | RSI2 dip | Other |  |  |  | 312.23 | 7.2 | 312.23 | 303.24 | 323.63 | -2.9% |
| V | A+ | 12/12 | #5 | RSI2 dip | Other |  |  |  | 421.59 | 3.5 | 421.59 | 406.75 | 439.72 | -3.5% |
| MA | A+ | 12/12 | #6 | RSI2 dip | Other |  |  |  | 646.18 | 1.5 | 646.18 | 624.78 | 677.43 | -3.3% |
| DLTR | A+ | 11/12 | #8 | 21 EMA pullback | Other |  |  |  | 144.83 | 25.5 | 144.83 | 133.57 | 154.65 | -7.8% |
| LLY | A+ | 11/12 | #10 | RSI2 dip | Other |  |  |  | 1353.17 | 6.9 | 1353.17 | 1300.48 | 1428.54 | -3.9% |
| SPOT | A+ | 11/12 | #11 | RSI2 dip | Other |  |  |  | 617.27 | 4.2 | 617.27 | 593.05 | 648.36 | -3.9% |
| LMT | A | 10/12 | #15 | RSI2 dip | Other |  |  |  | 599.5 | 2.1 | 599.5 | 578.29 | 627.11 | -3.5% |
| GD | A | 10/12 | #17 | RSI2 dip | Other |  |  |  | 367.78 | 9.0 | 367.78 | 356.59 | 379.42 | -3.0% |
| MRNA | A | 9/12 | #18 | RSI2 dip | Other |  | HELD |  | 220.52 | 1.3 | 220.52 | 197.52 | 255.03 | -10.4% |
| MAR | A | 9/12 | #22 | RSI2 dip | Other |  |  |  | 401.37 | 1.7 | 401.37 | 388.22 | 421.1 | -3.3% |

### How to read this (concentration & sizing)
- 📌 **Already held (marked HELD):** MRNA. A new buy ADDS to the existing position — skip unless you mean to add, and re-check the per-name cap on the combined size.
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): HPQ (C 3/12), GILD (B 6/12), COST (B 9/12), VLO (C 3/12), MRK (C 4/12), TGT (B 6/12), MDLZ (B 7/12), MPC (C 3/12), PSX (C 3/12), SPGI (B 7/12), ACN (B 7/12), AAPL (C 6/12), ABBV (B 9/12), NUE (C 5/12), CL (B 7/12)

## Quality ranking — top 25 of 234 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | A+ | 12/12 | +40.1% | -3.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | AMGN | A+ | 12/12 | +32.0% | -3.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | PG | A+ | 12/12 | +25.3% | -2.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | CME | A+ | 12/12 | +22.7% | -4.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | V | A+ | 12/12 | +21.7% | -4.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | MA | A+ | 12/12 | +21.7% | -4.6% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | ROKU | A+ | 12/12 | +13.6% | -1.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | DLTR | A+ | 11/12 | +36.7% | -6.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | DIS | A+ | 11/12 | +30.3% | -1.6% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | LLY | A+ | 11/12 | +26.7% | -6.3% | RICH -20% (LOW) | DISRUPTOR | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | SPOT | A+ | 11/12 | +20.3% | -5.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | CSCO | A+ | 11/12 | +18.3% | -8.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 13 | ASND | A+ | 11/12 | +16.1% | -4.7% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | ZS | A | 10/12 | +44.3% | -13.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | LMT | A | 10/12 | +19.4% | -11.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | MO | A | 10/12 | +15.1% | -5.1% | RICH -15% (HIGH) | AT RISK [research: threatened] | MA STACK, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | GD | A | 10/12 | +10.0% | -7.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 18 | MRNA | A | 9/12 | +59.6% | -17.9% | EXPENSIVE -50% (LOW) | AT RISK | MA STACK, 200 UP, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | RBLX | A | 9/12 | +58.5% | -18.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | SHOP | A | 9/12 | +39.3% | -4.7% | — | — | 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 21 | TLN | A | 9/12 | +38.7% | -14.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, U/D VOL, OBV UP, HH/HL |
| 22 | MAR | A | 9/12 | +27.6% | -7.2% | EXPENSIVE -29% (HIGH) | STABLE | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | PANW | A | 9/12 | +26.6% | -5.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M |
| 24 | COST | B | 9/12 | +22.1% | -8.3% | RICH -20% (HIGH) | STABLE | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | DG | B | 9/12 | +20.7% | -11.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 21 of 219)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 801.8 | 44.9 | T |
| 2 **TOP** | SNDK | 248.2 | 38.4 | F |
| 3 **TOP** | MU | 215.3 | 52.8 | F |
| 4 **TOP** | DELL | 157.6 | 39.6 | F |
| 5 **TOP** | LITE | 157.0 | 49.7 | F |
| 6 **TOP** | AAOI | 132.4 | 32.3 | F |
| 7 **TOP** | AMD | 116.4 | 43.0 | F |
| 8 **TOP** | VLO | 109.0 | 33.7 | T |
| 9 **TOP** | MPC | 107.3 | 29.4 | T |
| 10 **TOP** | TXN | 90.5 | 42.6 | F |
| 11 **TOP** | PSX | 86.1 | 30.4 | T |
| 12 **TOP** | VIAV | 81.9 | 52.9 | F |
| 13 **TOP** | MRVL | 81.3 | 47.5 | F |
| 14 **TOP** | TGT | 79.6 | 41.6 | T |
| 15 **TOP** | NUE | 70.3 | 40.4 | T |
| 16 **TOP** | ADI | 69.4 | 42.0 | F |
| 17 **TOP** | CRWD | 68.6 | 48.8 | T |
| 18 **TOP** | INTC | 68.0 | 38.8 | F |
| 19 **TOP** | AMAT | 63.9 | 39.2 | F |
| 20 **TOP** | ROKU | 60.9 | 61.0 | T |
| 21 **TOP** | MRK | 59.0 | 37.5 | T |
| 22  | PANW | 57.0 | 62.0 | T |
| 23  | COHR | 56.6 | 54.0 | F |
| 24  | COP | 55.7 | 29.0 | F |
| 25  | RBRK | 53.6 | 48.4 | T |
| 26  | ABNB | 53.1 | 50.4 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | AMZN | Other | 254.51 | 48.6 | 68.6 | -0.5% | -0.8% | 13.6 | DEEP VALUE +100% (LOW) | 506.56 | +30% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: business changed (margin 32% vs 13% 10-yr median): its own history is a weak yardstick; far from its own history: the market has re-rated it, find out why; analysts agree | disruption: revenue +12%/yr over 3 yrs; gross margin up 6 pts (50%); research 2026-10-12: AWS grew 28% last quarter and Trainium is reported at a ~$20B annual pace with large Anthropic/OpenAI commitments; Amazon gains from the AI-compute shift rather than being displaced by it. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | SPGI | Other | 442.69 | 39.9 | 2.0 | -3.4% | -1.8% | 1.4 | UNDERVALUED +18% (HIGH) | 524.96 | +15% | STABLE | steady: analysts agree | disruption: revenue +11%/yr over 3 yrs; analysts expect revenue -3% next year |
| 🟢 oversold | KO | Other | 93.27 | 40.8 | 4.5 | -2.8% | -1.2% | 39.5 | FAIR -2% (HIGH) | 91.98 | +6% | STABLE | steady |
| 🟢 oversold | PSX | Energy | 227.4 | 30.4 | 1.6 | -6.8% | -13.3% | 86.1 | RICH -22% (LOW) | 182.77 | +28% | STABLE [research: neutral] | cyclical: PEAK-CYCLE margins (12% vs 6% normal): earnings multiples ignored; analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-06: Refiner + midstream; refining margins held up by tight supply (96% utilization Q2 2026) and midstream EBITDA targeted at $4.5B run rate by 2027. EV-driven gasoline decline is a long-run risk not yet visible in demand or results. |
| 🟢 oversold | GILD | Other | 156.24 | 31.7 | 0.3 | -8.4% | -4.9% | 34.4 | EXPENSIVE -28% (LOW) | 115.43 | +10% | STABLE | steady: business changed (margin 4% vs 40% 10-yr median): its own history is a weak yardstick | disruption: revenue flat (+3%/yr over 3 yrs); R&D 20% of revenue |
| 🟢 oversold | MRK | Other | 135.75 | 37.5 | 1.1 | -3.1% | -5.4% | 59.0 | EXPENSIVE -38% (LOW) | 85.73 | +19% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |
| 🟢 oversold | LLY | Other | 1352.27 | 44.5 | 6.9 | -2.6% | +0.8% | 40.8 | RICH -20% (LOW) | 1097.08 | +10% | DISRUPTOR | steady: business changed (margin 52% vs 29% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: revenue +32%/yr over 3 yrs; analysts see revenue +41% next year |
| 🟢 oversold | COST | Other | 1020.98 | 34.4 | 0.4 | -5.7% | -1.9% | 19.9 | RICH -20% (HIGH) | 826.63 | +10% | STABLE | steady |
| 🟢 oversold | CL | Other | 95.79 | 43.2 | 4.2 | -2.6% | -0.1% | 27.7 | RICH -14% (HIGH) | 82.7 | +8% | STABLE | steady |
| 🟢 oversold | AAPL | Other | 329.87 | 34.4 | 2.4 | -5.2% | -4.6% | 30.8 | EXPENSIVE -27% (HIGH) | 242.68 | +7% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | MAR | Other | 401.12 | 38.2 | 1.7 | -4.4% | -1.3% | 48.1 | EXPENSIVE -29% (HIGH) | 291.81 | -4% | STABLE | cyclical: analysts agree | disruption: revenue +20%/yr over 5 yrs; cyclical: judged on 5-yr trends |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | AT RISK | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +21% next year |
| MU | no | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +108% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| DELL | no | EXPENSIVE -39% (LOW) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +79% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | yes | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| WDC | no | EXPENSIVE -42% (LOW) | DISRUPTOR [research: innovating] | revenue +27%/yr over 3 yrs; analysts see revenue +65% next year; research 2026-10-06: AI data-lake build-out made nearline HDDs scarce: sold out for 2026, LTAs into 2027-28, 26TB CMR/32TB UltraSMR ramp, HAMR in hyperscale qualification for 2027; flash substitution is a long-run risk but SSDs cost ~16x per TB. |
| AMD | no | EXPENSIVE -26% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | yes | EXPENSIVE -40% (LOW) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -29% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | yes | FAIR -4% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | no | EXPENSIVE -35% (HIGH) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| REGN | 28.9 | 62.1 |  |
| AMGN | 46.6 | 50.5 |  |
| PG | 18.9 | 55.6 |  |
| CME | 16.2 | 50.2 |  |
| V | 22.4 | 49.1 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -54.7 | 35.0 | SPEC |
| ASTS | -57.5 | 32.9 | SPEC |
| APLD | -42.7 | 34.5 | SPEC |
| NNE | -68.6 | 27.0 | SPEC |
| UUUU | -54.8 | 37.6 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._