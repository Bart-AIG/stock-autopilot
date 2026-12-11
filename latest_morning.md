# Strategy report - MORNING  (2026-12-11 15:08 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAR | A+ | 12/12 | #3 | 21 EMA pullback | Other |  |  |  | 422.5 | 35.2 | 422.5 | 410.01 | 432.09 | -3.0% |
| LLY | A+ | 12/12 | #4 | 21 EMA pullback | Other |  |  |  | 1377.76 | 28.2 | 1377.76 | 1323.11 | 1443.5 | -4.0% |
| MMM | A+ | 12/12 | #6 | 21 EMA pullback | Other |  |  |  | 187.39 | 44.2 | 187.39 | 180.26 | 192.73 | -3.8% |
| MA | A+ | 12/12 | #7 | RSI2 dip | Other |  |  |  | 661.92 | 9.7 | 661.92 | 640.39 | 677.43 | -3.3% |
| CME | A+ | 12/12 | #9 | 21 EMA pullback | Other |  |  |  | 316.41 | 10.7 | 316.41 | 307.56 | 323.63 | -2.8% |
| MO | A+ | 12/12 | #11 | RSI2 dip | Other |  |  |  | 77.12 | 7.9 | 77.12 | 74.51 | 79.28 | -3.4% |
| KO | A+ | 12/12 | #12 | 21 EMA pullback | Other |  |  |  | 95.15 | 18.3 | 95.15 | 92.52 | 99.1 | -2.8% |
| ASND | A+ | 12/12 | #14 | 21 EMA pullback | Other |  |  |  | 267.76 | 26.3 | 267.76 | 252.0 | 281.35 | -5.9% |
| MRNA | A+ | 11/12 | #15 | RSI2 dip | Other |  | HELD |  | 235.02 | 5.8 | 235.02 | 210.31 | 258.39 | -10.5% |
| COST | A+ | 11/12 | #20 | RSI2 dip | Other |  |  |  | 1062.24 | 3.3 | 1062.24 | 1039.46 | 1096.42 | -2.1% |
| UPS | A+ | 11/12 | #22 | RSI2 dip | Other |  |  |  | 109.12 | 1.7 | 109.12 | 104.39 | 116.22 | -4.3% |

### How to read this (concentration & sizing)
- 📌 **Already held (marked HELD):** MRNA. A new buy ADDS to the existing position — skip unless you mean to add, and re-check the per-name cap on the combined size.
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): CVX (C 6/12), HPQ (C 4/12), EMR (C 5/12), COP (C 7/12), VLO (C 3/12), BLK (B 8/12), PSX (C 3/12), MPC (C 3/12), TMO (B 9/12), DHR (B 8/12), UNP (B 8/12), ACN (B 9/12), PFE (C 5/12), BMY (C 6/12)

## Quality ranking — top 25 of 234 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | A+ | 12/12 | +39.4% | -1.4% | RICH -18% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | DLTR | A+ | 12/12 | +33.0% | -3.5% | DEEP VALUE +38% (LOW) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | MAR | A+ | 12/12 | +31.8% | -2.2% | EXPENSIVE -31% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | LLY | A+ | 12/12 | +28.8% | -4.6% | RICH -20% (LOW) | DISRUPTOR | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | PG | A+ | 12/12 | +27.3% | -1.3% | FAIR -6% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | MMM | A+ | 12/12 | +23.4% | -3.4% | EXPENSIVE -41% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | MA | A+ | 12/12 | +22.9% | -2.3% | FAIR +2% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | V | A+ | 12/12 | +22.6% | -2.0% | RICH -14% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | CME | A+ | 12/12 | +20.5% | -3.1% | FAIR +2% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | ABBV | A+ | 12/12 | +20.1% | -2.1% | EXPENSIVE -41% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | MO | A+ | 12/12 | +16.9% | -2.7% | RICH -16% (HIGH) | AT RISK [research: threatened] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | KO | A+ | 12/12 | +14.2% | -4.4% | FAIR -3% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | ROKU | A+ | 12/12 | +13.4% | -1.4% | DEEP VALUE +100% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | ASND | A+ | 12/12 | +8.8% | -4.8% | N/A | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | MRNA | A+ | 11/12 | +67.9% | -12.6% | EXPENSIVE -50% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | DIS | A+ | 11/12 | +29.5% | -0.7% | FAIR +4% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | PANW | A+ | 11/12 | +26.1% | -6.1% | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 18 | LMT | A+ | 11/12 | +23.8% | -9.2% | RICH -10% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | WMT | A+ | 11/12 | +23.7% | -5.8% | EXPENSIVE -44% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | COST | A+ | 11/12 | +23.3% | -4.6% | EXPENSIVE -31% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | SPOT | A+ | 11/12 | +22.2% | -1.7% | FAIR +6% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 22 | UPS | A+ | 11/12 | +14.2% | -9.1% | UNDERVALUED +17% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | MDLZ | A+ | 11/12 | +14.0% | -2.2% | UNDERVALUED +21% (HIGH) | AT RISK | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | SBUX | B | 11/12 | +13.6% | -4.7% | RICH -23% (HIGH) | AT RISK | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | KHC | B | 11/12 | +12.7% | -7.7% | DEEP VALUE +63% (LOW) | BEING DISRUPTED | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 21 of 219)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 841.7 | 50.7 | T |
| 2 **TOP** | SNDK | 260.0 | 37.8 | F |
| 3 **TOP** | MU | 236.5 | 48.5 | F |
| 4 **TOP** | DELL | 169.3 | 39.9 | F |
| 5 **TOP** | LITE | 156.7 | 43.2 | F |
| 6 **TOP** | AAOI | 135.2 | 33.3 | F |
| 7 **TOP** | AMD | 132.8 | 40.8 | F |
| 8 **TOP** | MPC | 101.3 | 32.7 | T |
| 9 **TOP** | VLO | 101.1 | 36.4 | T |
| 10 **TOP** | TXN | 94.0 | 44.2 | F |
| 11 **TOP** | MRVL | 89.0 | 42.0 | F |
| 12 **TOP** | VIAV | 84.3 | 47.0 | F |
| 13 **TOP** | PSX | 83.7 | 34.2 | T |
| 14 **TOP** | NUE | 81.5 | 45.0 | T |
| 15 **TOP** | TGT | 77.7 | 48.7 | T |
| 16 **TOP** | ADI | 75.3 | 40.6 | F |
| 17 **TOP** | AMAT | 72.8 | 39.1 | F |
| 18 **TOP** | INTC | 65.0 | 38.5 | F |
| 19 **TOP** | CRWD | 64.6 | 48.0 | T |
| 20 **TOP** | MRK | 61.8 | 44.5 | T |
| 21 **TOP** | SOXL | 57.9 | 37.1 | F |
| 22  | MPWR | 54.9 | 49.2 | F |
| 23  | PANW | 53.2 | 62.3 | T |
| 24  | ON | 52.0 | 41.6 | F |
| 25  | COP | 52.0 | 33.5 | T |
| 26  | FCX | 51.3 | 37.8 | F |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | AMZN | Other | 250.84 | 45.4 | 25.7 | -2.2% | -2.2% | 6.9 | DEEP VALUE +100% (LOW) | 499.78 | +32% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: business changed (margin 32% vs 13% 10-yr median): its own history is a weak yardstick; far from its own history: the market has re-rated it, find out why; analysts agree | disruption: revenue +12%/yr over 3 yrs; gross margin up 6 pts (50%); research 2026-10-12: AWS grew 28% last quarter and Trainium is reported at a ~$20B annual pace with large Anthropic/OpenAI commitments; Amazon gains from the AI-compute shift rather than being displaced by it. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | COP | Energy | 128.29 | 33.5 | 1.4 | -6.1% | -7.8% | 52.0 | FAIR -6% (HIGH) | 126.45 | +15% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Pure upstream producer, most exposed to a post-2030 oil demand peak (IEA ~2029); demand still rising this decade, so the EV threat is not visible in its volumes yet. |
| 🟢 oversold | PSX | Energy | 233.52 | 34.2 | 4.5 | -5.5% | -11.4% | 83.7 | EXPENSIVE -26% (LOW) | 182.77 | +22% | STABLE [research: neutral] | cyclical: PEAK-CYCLE margins (12% vs 6% normal): earnings multiples ignored; analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-06: Refiner + midstream; refining margins held up by tight supply (96% utilization Q2 2026) and midstream EBITDA targeted at $4.5B run rate by 2027. EV-driven gasoline decline is a long-run risk not yet visible in demand or results. |
| 🟢 oversold | BLK | Other | 1087.78 | 35.3 | 4.3 | -5.4% | -4.7% | 12.9 | RICH -14% (LOW) | 933.28 | +23% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: its multiples disagree with each other; analysts disagree | disruption: revenue +11%/yr over 3 yrs; analysts see revenue +22% next year; research 2026-12-07: Leads the tokenization push (forecasts a $20T tokenized-asset market by 2030) and is digitizing private-markets processes; the risk is fee compression, not obsolescence, and AI is framed by management as a wealth-access theme it sells into. |
| 🟢 oversold | CVX | Energy | 199.46 | 30.7 | 0.7 | -5.6% | -7.8% | 36.5 | RICH -13% (HIGH) | 183.53 | +11% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Same oil-demand-peak risk as the majors (IEA peak ~2029, EVs displacing ~5.4 mb/d by 2030); slower US EV adoption pushes it out. A risk, not yet showing in demand or pricing. |
| 🟢 oversold | EMR | Other | 152.39 | 38.0 | 1.2 | -5.4% | -6.3% | 29.0 | RICH -18% (HIGH) | 125.85 | +13% | INNOVATING (quant STABLE) [research: innovating] | cyclical | disruption: gross margin up 4 pts (53%); cyclical: judged on 5-yr trends; research 2026-12-09: Industrial automation leader whose AI-enabled control software (DeltaV, Ovation, Nigel.ai) is a growth driver, not a threat: Software & Systems underlying sales +11% in FQ3 2026, software ACV +9% to $1.68B, Ovation orders +74% on data-center and utility wins. Risk is software-renewal timing, not obsolescence. |
| 🟢 oversold | BMY | Other | 60.71 | 45.0 | 9.5 | -1.7% | -0.9% | 29.1 | UNDERVALUED +24% (MED) | 75.69 | +8% | AT RISK [research: threatened] | **VALUE TRAP?** steady: its multiples disagree with each other | disruption: revenue flat (+1%/yr over 3 yrs); gross margin down 5 pts vs 5-yr median (71%); research 2026-10-29: Not tech obsolescence: Opdivo and Eliquis (~45-50% of revenue) lose US exclusivity around 2028; the bridge depends on Cobenfy, milvexian and ~10 launches by 2030, so revenue erosion is scheduled but not yet showing. |
| 🟢 oversold | UNP | Other | 284.97 | 37.7 | 7.4 | -3.8% | -2.9% | 34.4 | FAIR -6% (HIGH) | 266.75 | +17% | AT RISK | steady | disruption: revenue shrinking -0%/yr over 3 yrs; analysts see revenue +12% next year |
| 🟢 oversold | DHR | Other | 221.4 | 41.7 | 7.4 | -3.0% | -2.9% | 9.0 | FAIR -6% (HIGH) | 209.86 | +12% | AT RISK | steady | disruption: revenue shrinking -3%/yr over 3 yrs |
| 🟢 oversold | HPQ | Other | 29.12 | 43.7 | 1.1 | -2.8% | -4.3% | 17.1 | FAIR +7% (HIGH) | 31.33 | +5% | AT RISK (quant STABLE) [research: threatened] | growth | disruption: research 2026-10-30: Printing (its high-margin profit pool) is in structural decline (supplies and hardware volumes falling); the AI-PC refresh helps the PC side but memory costs have roughly doubled in the bill of materials. Not yet collapsing: tank printers +42%. |
| 🟢 oversold | VLO | Energy | 330.12 | 36.4 | 2.6 | -4.5% | -13.7% | 101.1 | EXPENSIVE -42% (LOW) | 200.46 | +28% | AT RISK (quant STABLE) [research: threatened] | cyclical: PEAK-CYCLE margins (14% vs 6% normal): earnings multiples ignored; analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | AT RISK | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +21% next year |
| MU | no | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +108% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| DELL | no | EXPENSIVE -43% (MED) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +79% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | yes | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| WDC | no | EXPENSIVE -40% (LOW) | DISRUPTOR [research: innovating] | revenue +27%/yr over 3 yrs; analysts see revenue +65% next year; research 2026-10-06: AI data-lake build-out made nearline HDDs scarce: sold out for 2026, LTAs into 2027-28, 26TB CMR/32TB UltraSMR ramp, HAMR in hyperscale qualification for 2027; flash substitution is a long-run risk but SSDs cost ~16x per TB. |
| AMD | no | EXPENSIVE -26% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | no | EXPENSIVE -42% (LOW) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -31% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | yes | FAIR -5% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | yes | EXPENSIVE -38% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Theme watchlists — your picks, graded (display only)
Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, B holdable, C neither); value and disruption as above. Context, not signals.

| List | Ticker | Quality | Value | Disruption |
|---|---|---|---|---|
| Drones | EH | C 0/12 #201 | DEEP VALUE +100% (LOW) | INNOVATING |
| Drones | ZENA | C 0/12 #234 | N/A | INNOVATING |
| Drones | UMAC | C 1/12 #168 | N/A | N/A |
| Drones | UAVS | C 0/12 #230 | N/A | AT RISK |
| Drones | ONDS | C 0/12 #212 | DEEP VALUE +100% (LOW) | DISRUPTOR |
| Drones | DPRO | C 0/12 #225 | DEEP VALUE +40% (LOW) | BEING DISRUPTED |
| Drones | KTOS | C 0/12 #196 | FAIR -7% (MED) | INNOVATING |
| Drones | AVAV | C 2/12 #115 | N/A | AT RISK |
| Drones | RCAT | C 0/12 #232 | DEEP VALUE +100% (LOW) | AT RISK |
| Raw materials | RIO | C 2/12 #123 | FAIR +3% (HIGH) | STABLE |
| Raw materials | SCCO | C 1/12 #151 | EXPENSIVE -26% (HIGH) | INNOVATING (quant STABLE) [research: innovating] |
| Raw materials | BHP | C 1/12 #137 | RICH -13% (HIGH) | STABLE |
| Raw materials | CENX | C 1/12 #157 | FAIR -3% (MED) | STABLE |
| Raw materials | FCX | C 1/12 #154 | RICH -16% (MED) | STABLE |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| REGN | 32.1 | 68.3 |  |
| DLTR | 15.0 | 57.1 |  |
| MAR | 49.6 | 54.7 |  |
| LLY | 44.6 | 49.4 |  |
| PG | 19.9 | 61.3 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -52.6 | 34.8 | SPEC |
| ASTS | -53.7 | 34.2 | SPEC |
| UUUU | -53.4 | 32.6 | SPEC |
| NNE | -68.2 | 27.3 | SPEC |
| APLD | -42.2 | 34.4 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._