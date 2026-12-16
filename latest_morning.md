# Strategy report - MORNING  (2026-12-16 06:33 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REGN | A+ | 12/12 | #1 | RSI2 dip | Other |  |  |  | 1010.46 | 8.1 | 1010.46 | 964.47 | 1060.48 | -4.6% |
| AMGN | A+ | 12/12 | #2 | 21 EMA pullback | Other |  |  |  | 464.08 | 11.4 | 464.08 | 440.48 | 485.35 | -5.1% |
| PG | A+ | 12/12 | #3 | RSI2 dip | Other |  |  |  | 171.84 | 2.3 | 171.84 | 168.37 | 177.05 | -2.0% |
| CME | A+ | 12/12 | #4 | RSI2 dip | Other |  |  |  | 313.01 | 8.5 | 313.01 | 304.05 | 323.63 | -2.9% |
| MA | A+ | 12/12 | #5 | RSI2 dip | Other |  |  |  | 639.88 | 1.0 | 639.88 | 617.6 | 673.3 | -3.5% |
| V | A+ | 12/12 | #6 | RSI2 dip | Other |  |  |  | 417.06 | 2.4 | 417.06 | 401.57 | 439.72 | -3.7% |
| DLTR | A+ | 11/12 | #8 | 21 EMA pullback | Other |  |  |  | 142.38 | 14.9 | 142.38 | 131.14 | 154.65 | -7.9% |
| LLY | A+ | 11/12 | #10 | RSI2 dip | Other |  |  |  | 1347.48 | 5.5 | 1347.48 | 1294.7 | 1426.64 | -3.9% |
| SPOT | A+ | 11/12 | #11 | RSI2 dip | Other |  |  |  | 612.82 | 3.1 | 612.82 | 588.5 | 648.36 | -4.0% |
| ASND | A+ | 11/12 | #13 | 21 EMA pullback | Other |  |  |  | 265.02 | 20.2 | 265.02 | 249.99 | 281.35 | -5.7% |
| LMT | A | 10/12 | #15 | RSI2 dip | Other |  |  |  | 588.22 | 1.1 | 588.22 | 564.88 | 623.22 | -4.0% |
| GD | A | 10/12 | #16 | RSI2 dip | Other |  |  |  | 363.65 | 5.8 | 363.65 | 351.79 | 379.42 | -3.3% |
| MAR | A | 9/12 | #20 | RSI2 dip | Other |  |  |  | 398.01 | 1.4 | 398.01 | 384.34 | 419.58 | -3.4% |
| COST | A | 9/12 | #22 | RSI2 dip | Other |  |  |  | 1011.81 | 0.3 | 1011.81 | 987.75 | 1082.59 | -2.4% |
| DG | A | 9/12 | #23 | 21 EMA pullback | Other |  |  |  | 137.2 | 38.8 | 137.2 | 131.17 | 139.56 | -4.4% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): HPQ (C 3/12), GILD (B 6/12), TGT (C 5/12), MRNA (B 8/12), MRK (C 4/12), VLO (C 3/12), SPGI (B 7/12), MPC (C 3/12), AAPL (C 6/12), CL (B 7/12), PSX (C 3/12), ACN (B 7/12), NUE (C 5/12), ABBV (B 9/12), KO (B 9/12)

## Quality ranking — top 25 of 234 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | A+ | 12/12 | +39.1% | -4.7% | RICH -16% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | AMGN | A+ | 12/12 | +32.0% | -4.4% | EXPENSIVE -29% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | PG | A+ | 12/12 | +25.6% | -3.0% | FAIR -5% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | CME | A+ | 12/12 | +23.6% | -4.1% | FAIR +4% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | MA | A+ | 12/12 | +21.4% | -5.5% | FAIR +5% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | V | A+ | 12/12 | +21.1% | -5.2% | RICH -11% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | ROKU | A+ | 12/12 | +14.4% | -1.4% | DEEP VALUE +100% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | DLTR | A+ | 11/12 | +35.4% | -7.9% | DEEP VALUE +40% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | DIS | A+ | 11/12 | +29.9% | -2.6% | FAIR +6% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | LLY | A+ | 11/12 | +27.1% | -6.7% | RICH -19% (LOW) | DISRUPTOR | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | SPOT | A+ | 11/12 | +20.6% | -5.5% | FAIR +10% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | CSCO | A+ | 11/12 | +18.6% | -8.9% | EXPENSIVE -44% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 13 | ASND | A+ | 11/12 | +15.7% | -5.8% | N/A | DISRUPTOR [research: innovating] | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | ZS | A | 10/12 | +43.6% | -14.6% | DEEP VALUE +30% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | LMT | A | 10/12 | +18.2% | -13.1% | FAIR -6% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | GD | A | 10/12 | +9.7% | -8.2% | FAIR -2% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 17 | RBLX | A | 9/12 | +59.7% | -18.1% | DEEP VALUE +100% (LOW) | DISRUPTOR | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | SHOP | A | 9/12 | +38.4% | -6.0% | FAIR -2% (MED) | DISRUPTOR (quant INNOVATING) [research: innovating] | 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 19 | TLN | A | 9/12 | +38.2% | -15.0% | N/A | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, U/D VOL, OBV UP, HH/HL |
| 20 | MAR | A | 9/12 | +27.5% | -7.9% | EXPENSIVE -27% (HIGH) | STABLE | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | PANW | A | 9/12 | +25.7% | -6.7% | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M |
| 22 | COST | A | 9/12 | +21.9% | -9.2% | RICH -18% (HIGH) | STABLE | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | DG | A | 9/12 | +20.2% | -12.2% | UNDERVALUED +14% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | CMG | B | 9/12 | +18.8% | -9.2% | DEEP VALUE +62% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 25 | ABNB | B | 9/12 | +16.2% | -5.4% | FAIR -5% (LOW) | AT RISK [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M |

## 12-1 momentum ranking (top decile = 21 of 219)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 769.1 | 44.0 | T |
| 2 **TOP** | SNDK | 218.4 | 37.5 | F |
| 3 **TOP** | MU | 191.3 | 50.4 | F |
| 4 **TOP** | DELL | 139.6 | 39.3 | F |
| 5 **TOP** | LITE | 135.2 | 48.2 | F |
| 6 **TOP** | AAOI | 110.3 | 32.0 | F |
| 7 **TOP** | AMD | 104.3 | 43.0 | F |
| 8 **TOP** | VLO | 103.4 | 35.1 | T |
| 9 **TOP** | MPC | 101.1 | 30.1 | T |
| 10 **TOP** | TXN | 84.7 | 41.2 | F |
| 11 **TOP** | PSX | 83.1 | 31.8 | T |
| 12 **TOP** | TGT | 78.3 | 38.7 | T |
| 13 **TOP** | NUE | 71.0 | 39.2 | T |
| 14 **TOP** | VIAV | 70.1 | 50.5 | F |
| 15 **TOP** | MRVL | 68.1 | 45.3 | F |
| 16 **TOP** | CRWD | 66.1 | 47.6 | T |
| 17 **TOP** | ADI | 63.1 | 40.1 | F |
| 18 **TOP** | ROKU | 60.9 | 61.0 | T |
| 19 **TOP** | INTC | 56.2 | 37.4 | F |
| 20 **TOP** | MRK | 55.5 | 37.7 | T |
| 21 **TOP** | AMAT | 55.0 | 38.1 | F |
| 22  | PANW | 54.0 | 60.7 | T |
| 23  | COP | 53.8 | 27.8 | F |
| 24  | ABNB | 52.6 | 49.4 | T |
| 25  | FDX | 52.1 | 32.4 | F |
| 26  | MAR | 49.0 | 36.5 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | AMZN | Other | 250.87 | 45.5 | 25.7 | -1.8% | -2.2% | 9.8 | DEEP VALUE +100% (LOW) | 501.74 | +31% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: business changed (margin 32% vs 13% 10-yr median): its own history is a weak yardstick; far from its own history: the market has re-rated it, find out why; analysts agree | disruption: revenue +12%/yr over 3 yrs; gross margin up 6 pts (50%); research 2026-10-12: AWS grew 28% last quarter and Trainium is reported at a ~$20B annual pace with large Anthropic/OpenAI commitments; Amazon gains from the AI-compute shift rather than being displaced by it. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | SPGI | Other | 439.46 | 38.4 | 1.7 | -4.1% | -2.5% | 0.9 | UNDERVALUED +20% (HIGH) | 524.96 | +17% | STABLE | steady: analysts agree | disruption: revenue +11%/yr over 3 yrs; analysts expect revenue -3% next year |
| 🟢 oversold | KO | Other | 93.33 | 41.0 | 4.4 | -2.7% | -1.1% | 39.8 | FAIR -1% (HIGH) | 91.98 | +6% | STABLE | steady |
| 🟢 oversold | MA | Other | 639.88 | 42.6 | 1.0 | -2.6% | +0.2% | 21.3 | FAIR +5% (HIGH) | 673.95 | +9% | INNOVATING (quant STABLE) [research: innovating] | steady | disruption: revenue +14%/yr over 3 yrs; research 2026-10-28: Positioning to own agentic and stablecoin rails rather than be bypassed: Agent Pay / Agent Pay for Machines (June 2026, cards + A2A + stablecoins), BVNK stablecoin infrastructure deal (~$1.8B, Mar 2026), instant clearing. Open stablecoin protocols (x402) are the bypass risk; card volumes still rising. |
| 🟢 oversold | GILD | Other | 154.43 | 30.1 | 0.3 | -9.5% | -6.0% | 34.0 | EXPENSIVE -25% (LOW) | 115.43 | +13% | STABLE | steady: business changed (margin 4% vs 40% 10-yr median): its own history is a weak yardstick | disruption: revenue flat (+3%/yr over 3 yrs); R&D 20% of revenue |
| 🟢 oversold | PSX | Energy | 229.95 | 31.8 | 2.1 | -5.8% | -12.3% | 83.1 | RICH -20% (LOW) | 182.77 | +30% | STABLE [research: neutral] | cyclical: PEAK-CYCLE margins (12% vs 6% normal): earnings multiples ignored; analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-06: Refiner + midstream; refining margins held up by tight supply (96% utilization Q2 2026) and midstream EBITDA targeted at $4.5B run rate by 2027. EV-driven gasoline decline is a long-run risk not yet visible in demand or results. |
| 🟢 oversold | MRK | Other | 135.94 | 37.7 | 1.2 | -3.0% | -5.3% | 55.5 | EXPENSIVE -38% (LOW) | 84.47 | +21% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other; analysts disagree | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |
| 🟢 oversold | LLY | Other | 1347.48 | 43.6 | 5.5 | -2.9% | +0.4% | 39.6 | RICH -19% (LOW) | 1097.08 | +11% | DISRUPTOR | steady: business changed (margin 52% vs 29% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: revenue +32%/yr over 3 yrs; analysts see revenue +41% next year |
| 🟢 oversold | COST | Other | 1011.81 | 32.4 | 0.3 | -6.5% | -2.8% | 20.7 | RICH -18% (HIGH) | 826.63 | +13% | STABLE | steady |
| 🟢 oversold | EMR | Other | 150.35 | 36.7 | 7.3 | -6.0% | -7.4% | 25.9 | RICH -16% (HIGH) | 125.85 | +15% | INNOVATING (quant STABLE) [research: innovating] | cyclical | disruption: gross margin up 4 pts (53%); cyclical: judged on 5-yr trends; research 2026-12-09: Industrial automation leader whose AI-enabled control software (DeltaV, Ovation, Nigel.ai) is a growth driver, not a threat: Software & Systems underlying sales +11% in FQ3 2026, software ACV +9% to $1.68B, Ovation orders +74% on data-center and utility wins. Risk is software-renewal timing, not obsolescence. |
| 🟢 oversold | CL | Other | 94.74 | 39.9 | 2.1 | -3.6% | -1.2% | 29.4 | RICH -13% (HIGH) | 82.7 | +10% | STABLE | steady |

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
| AMD | no | EXPENSIVE -27% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | yes | EXPENSIVE -39% (LOW) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -27% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | yes | FAIR -2% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | yes | EXPENSIVE -38% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Theme watchlists — your picks, graded (display only)
Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, B holdable, C neither); value and disruption as above. Context, not signals.

| List | Ticker | Quality | Value | Disruption |
|---|---|---|---|---|
| Drones | EH | C 0/12 #216 | DEEP VALUE +100% (LOW) | INNOVATING |
| Drones | ZENA | C 0/12 #233 | N/A | INNOVATING |
| Drones | UMAC | C 1/12 #162 | N/A | N/A |
| Drones | UAVS | C 0/12 #231 | N/A | AT RISK |
| Drones | ONDS | C 0/12 #219 | DEEP VALUE +100% (LOW) | DISRUPTOR |
| Drones | DPRO | C 0/12 #226 | N/A | BEING DISRUPTED |
| Drones | KTOS | C 1/12 #153 | FAIR -6% (MED) | INNOVATING |
| Drones | AVAV | C 2/12 #117 | N/A | AT RISK |
| Drones | RCAT | C 0/12 #232 | DEEP VALUE +100% (LOW) | AT RISK |
| Raw materials | RIO | C 0/12 #183 | FAIR +9% (HIGH) | STABLE |
| Raw materials | SCCO | C 1/12 #149 | RICH -19% (MED) | INNOVATING (quant STABLE) [research: innovating] |
| Raw materials | BHP | C 1/12 #137 | RICH -11% (MED) | STABLE |
| Raw materials | CENX | C 0/12 #200 | FAIR +6% (MED) | STABLE |
| Raw materials | FCX | C 1/12 #152 | FAIR -10% (HIGH) | STABLE |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| REGN | 28.9 | 58.0 |  |
| AMGN | 46.6 | 48.7 |  |
| PG | 18.9 | 52.8 |  |
| CME | 16.2 | 50.3 |  |
| MA | 15.6 | 42.6 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -54.7 | 34.2 | SPEC |
| ASTS | -57.5 | 33.0 | SPEC |
| NNE | -68.6 | 26.2 | SPEC |
| APLD | -42.7 | 33.7 | SPEC |
| UUUU | -54.8 | 35.0 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._