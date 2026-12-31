# Strategy report - MORNING  (2026-12-31 15:14 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DLTR | A+ | 12/12 | #6 | 21 EMA pullback | Other |  |  |  | 148.2 | 23.7 | 148.2 | 140.47 | 153.58 | -5.2% |
| MA | A+ | 12/12 | #9 | 21 EMA pullback | Other |  |  |  | 671.8 | 14.2 | 671.8 | 653.57 | 685.49 | -2.7% |
| PG | A+ | 12/12 | #11 | RSI2 dip | Other |  |  |  | 173.02 | 7.8 | 173.02 | 170.06 | 177.08 | -1.7% |
| AMGN | A+ | 12/12 | #13 | 21 EMA pullback | Other |  |  |  | 473.04 | 31.6 | 473.04 | 460.8 | 485.35 | -2.6% |
| MO | A+ | 12/12 | #14 | 21 EMA pullback | Other |  |  |  | 77.09 | 24.2 | 77.09 | 74.59 | 79.28 | -3.2% |
| MMM | A+ | 12/12 | #15 | 21 EMA pullback | Other |  |  | 2027-01-19 | 187.22 | 24.5 | 187.22 | 180.35 | 192.73 | -3.7% |
| ABBV | A+ | 12/12 | #16 | 21 EMA pullback | Other |  |  |  | 292.05 | 35.0 | 292.05 | 285.75 | 295.04 | -2.2% |
| SPOT | A+ | 11/12 | #22 | 21 EMA pullback | Other |  |  |  | 622.07 | 48.3 | 622.07 | 595.94 | 648.36 | -4.2% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): ABNB (C 7/12), ASND (B 8/12), DE (C 3/12), VRTX (C 5/12), PYPL (C 7/12), BLK (B 8/12), MPWR (C 7/12), CL (C 6/12), AAPL (C 7/12)

## Quality ranking — top 25 of 236 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | ZS | A+ | 12/12 | +60.7% | 0.0% | FAIR +10% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | RBRK | A+ | 12/12 | +51.9% | 0.0% | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | REGN | A+ | 12/12 | +45.8% | -2.3% | RICH -18% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | MRNA | A+ | 12/12 | +41.7% | -3.9% | EXPENSIVE -50% (LOW) | BEING DISRUPTED (quant AT RISK) [research: disrupted] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | DIS | A+ | 12/12 | +37.2% | -1.6% | FAIR +3% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | DLTR | A+ | 12/12 | +34.4% | -4.2% | DEEP VALUE +35% (LOW) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | CME | A+ | 12/12 | +27.7% | -0.3% | FAIR +0% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | V | A+ | 12/12 | +27.2% | -1.6% | RICH -16% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | MA | A+ | 12/12 | +27.0% | -2.0% | FAIR +0% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | UPS | A+ | 12/12 | +26.4% | -4.9% | UNDERVALUED +12% (MED) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | PG | A+ | 12/12 | +25.1% | -2.3% | FAIR -6% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | NUE | A+ | 12/12 | +21.2% | -3.3% | EXPENSIVE -36% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | AMGN | A+ | 12/12 | +21.0% | -2.5% | EXPENSIVE -30% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | MO | A+ | 12/12 | +20.0% | -2.8% | RICH -16% (HIGH) | AT RISK [research: threatened] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | MMM | A+ | 12/12 | +19.7% | -3.5% | EXPENSIVE -41% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | ABBV | A+ | 12/12 | +17.2% | -2.7% | EXPENSIVE -41% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | TMO | A+ | 12/12 | +15.3% | -1.2% | RICH -22% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | ROKU | A+ | 12/12 | +10.6% | -1.4% | DEEP VALUE +100% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | RBLX | A+ | 11/12 | +89.4% | -9.1% | DEEP VALUE +100% (LOW) | DISRUPTOR | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | TLN | A+ | 11/12 | +39.8% | -2.0% | N/A | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | PANW | A+ | 11/12 | +38.8% | 0.0% | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 22 | SPOT | A+ | 11/12 | +31.5% | -4.1% | FAIR +6% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | CSCO | A+ | 11/12 | +30.8% | -0.3% | EXPENSIVE -49% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 24 | SPGI | B | 11/12 | +25.6% | -9.3% | UNDERVALUED +12% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | NET | B | 11/12 | +24.9% | 0.0% | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |

## 12-1 momentum ranking (top decile = 22 of 221)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 887.3 | 58.6 | T |
| 2 **TOP** | SNDK | 257.3 | 41.5 | F |
| 3 **TOP** | MU | 204.2 | 42.8 | F |
| 4 **TOP** | DELL | 167.2 | 52.9 | F |
| 5 **TOP** | PANW | 111.8 | 77.4 | T |
| 6 **TOP** | AMD | 111.0 | 49.4 | T |
| 7 **TOP** | WDC | 106.2 | 54.8 | F |
| 8 **TOP** | VLO | 94.7 | 64.5 | T |
| 9 **TOP** | MPC | 93.7 | 57.7 | T |
| 10 **TOP** | TGT | 87.5 | 40.7 | T |
| 11 **TOP** | VIAV | 85.7 | 48.0 | F |
| 12 **TOP** | CRWD | 84.9 | 66.3 | T |
| 13 **TOP** | LITE | 82.5 | 48.6 | F |
| 14 **TOP** | PSX | 79.5 | 62.2 | T |
| 15 **TOP** | TXN | 75.4 | 49.4 | T |
| 16 **TOP** | MRVL | 68.7 | 46.8 | F |
| 17 **TOP** | NET | 68.6 | 68.3 | T |
| 18 **TOP** | NUE | 67.3 | 57.6 | T |
| 19 **TOP** | ROKU | 66.3 | 61.0 | T |
| 20 **TOP** | AAOI | 65.1 | 33.0 | F |
| 21 **TOP** | COHR | 62.6 | 47.5 | F |
| 22 **TOP** | FCEL | 61.8 | 29.9 | F |
| 23  | INTC | 56.3 | 45.0 | F |
| 24  | ABNB | 55.3 | 45.1 | T |
| 25  | COP | 55.1 | 57.8 | T |
| 26  | MPWR | 53.6 | 50.5 | T |
| 27  | RBRK | 47.0 | 76.3 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | ASND | Other | 256.04 | 38.0 | 3.4 | -4.5% | -2.8% | 28.4 | N/A | — | — | DISRUPTOR [research: innovating] | steady: not enough history for this industry's multiples | disruption: revenue +138%/yr over 3 yrs; analysts see revenue +98% next year; research 2026-10-05: Yorvipath (hypoparathyroidism) revenue ~EUR252M in Q2 2026, 6,300+ US patient enrollments, launches in 35+ countries; TransCon pipeline extends it. Single-product concentration is the risk. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | BLK | Other | 1114.74 | 46.0 | 7.4 | -0.2% | -2.8% | 12.2 | RICH -16% (LOW) | 933.28 | +21% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: its multiples disagree with each other; analysts disagree | disruption: revenue +11%/yr over 3 yrs; analysts see revenue +22% next year; research 2026-12-07: Leads the tokenization push (forecasts a $20T tokenized-asset market by 2030) and is digitizing private-markets processes; the risk is fee compression, not obsolescence, and AI is framed by management as a wealth-access theme it sells into. |
| 🟢 oversold | CL | Other | 94.08 | 40.1 | 7.9 | -2.3% | -2.8% | 21.5 | RICH -12% (HIGH) | 82.7 | +10% | STABLE | steady |
| 🟢 oversold | VRTX | Other | 511.67 | 41.3 | 5.1 | -2.8% | -4.0% | 22.1 | RICH -18% (HIGH) | 418.69 | +19% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady | disruption: revenue +10%/yr over 3 yrs; R&D 33% of revenue; research 2026-10-13: Cystic fibrosis franchise plus newer markets (non-opioid pain, gene editing); a 2025 phase-2 pain-drug failure cut the pain upside, so it gains from new therapies but has not yet proven a large new market. |
| 🟢 oversold | EMR | Other | 161.27 | 49.3 | 6.9 | +0.1% | -0.8% | 29.0 | RICH -22% (HIGH) | 125.82 | +7% | INNOVATING (quant STABLE) [research: innovating] | cyclical | disruption: gross margin up 4 pts (53%); cyclical: judged on 5-yr trends; research 2026-12-09: Industrial automation leader whose AI-enabled control software (DeltaV, Ovation, Nigel.ai) is a growth driver, not a threat: Software & Systems underlying sales +11% in FQ3 2026, software ACV +9% to $1.68B, Ovation orders +74% on data-center and utility wins. Risk is software-renewal timing, not obsolescence. |
| 🟢 oversold | AAPL | Other | 338.53 | 45.3 | 8.0 | -0.7% | -2.1% | 24.1 | EXPENSIVE -29% (HIGH) | 242.02 | +5% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | TXN | Semis | 285.52 | 49.4 | 6.3 | +0.5% | -1.3% | 75.4 | EXPENSIVE -30% (HIGH) | 200.85 | +15% | STABLE [research: neutral] | cyclical | disruption: analysts see revenue +27% next year; cyclical: judged on 5-yr trends; research 2026-11-06: Analog leader with a 300mm-fab cost edge; main risk is subsidized Chinese mature-node analog makers (e.g. Will Semi, 3Peak) pressuring price in cost-sensitive segments, plus fab under-utilization. Share loss not clearly visible yet; sources disagree on China exposure. |
| 🟢 oversold | ABNB | Other | 178.84 | 45.1 | 2.3 | -2.6% | -0.3% | 55.3 | FAIR -4% (LOW) | 171.2 | +12% | AT RISK [research: innovating] | steady: business changed (margin 27% vs 5% 10-yr median): its own history is a weak yardstick | disruption: revenue +13%/yr over 3 yrs; gross margin down 10 pts vs 5-yr median (72%); research 2026-10-28: AI concierge/agentic app and AI support (40%+ issues resolved) defend traffic; chatbot referrals convert better than Google. Services/experiences still tiny and growth slowed ~40% (2022) to ~10% (2025), so the new-market claim is unproven. |
| 🟢 oversold | DE | Other | 620.86 | 42.6 | 4.5 | -2.4% | -4.0% | 39.5 | EXPENSIVE -36% (HIGH) | 399.86 | +17% | AT RISK [research: innovating] | cyclical | disruption: revenue flat (+2%/yr over 5 yrs); analysts expect revenue -7% next year; research 2026-11-16: Deere is the one driving ag automation (See & Spray Gen 2 consolidated and expanded to ~2x crops for MY2027, autonomy-ready tillage, goal of an autonomy kit on every large tractor, full autonomy for corn/soy by 2030); tech options support margins while base equipment volume is cyclical-down. No rival shown taking share. |
| 🟡 dip | EOG | Energy | 149.64 | 55.5 | 65.5 | +2.9% | -0.6% | 39.1 | UNDERVALUED +12% (HIGH) | 167.71 | +10% | STABLE [research: neutral] | cyclical: analysts agree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Low-cost shale producer; gas demand from LNG and data-center power is a tailwind (management sees 3-5%/yr US gas demand growth), but it is a commodity producer riding a trend, not creating a market. |
| 🟡 dip | KO | Other | 93.76 | 45.8 | 17.7 | -0.6% | -1.5% | 30.6 | FAIR -2% (HIGH) | 91.98 | +6% | STABLE [research: neutral] | steady | disruption: research 2026-12-16: GLP-1 drugs (about 20% of US households have a user) shift demand from full-sugar to zero/diet; Coca-Cola is adapting via zero-sugar (mid-teens % of soda volume), smaller packs and Fairlife protein (new plant +30% capacity in 2026). A mix shift, not obsolescence. |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | BEING DISRUPTED (quant AT RISK) [research: disrupted] | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +22% next year; research 2026-12-28: COVID vaccine revenue in structural decline (2025 $1.94B, -40%); new products (flu, norovirus) hit setbacks; cancer vaccine still pipeline-only. |
| MU | yes | EXPENSIVE -38% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +111% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| DELL | yes | EXPENSIVE -45% (MED) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +79% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | yes | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| WDC | yes | EXPENSIVE -46% (LOW) | DISRUPTOR [research: innovating] | revenue +27%/yr over 3 yrs; analysts see revenue +65% next year; research 2026-10-06: AI data-lake build-out made nearline HDDs scarce: sold out for 2026, LTAs into 2027-28, 26TB CMR/32TB UltraSMR ramp, HAMR in hyperscale qualification for 2027; flash substitution is a long-run risk but SSDs cost ~16x per TB. |
| AMD | yes | EXPENSIVE -30% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | yes | EXPENSIVE -46% (MED) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -34% (MED) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | yes | FAIR -0% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | yes | EXPENSIVE -48% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Theme watchlists — your picks, graded (display only)
Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, B holdable, C neither); value and disruption as above. Context, not signals.

| List | Ticker | Quality | Value | Disruption |
|---|---|---|---|---|
| Drones | EH | C 1/12 #169 | DEEP VALUE +100% (LOW) | INNOVATING |
| Drones | ZENA | C 0/12 #234 | N/A | INNOVATING |
| Drones | UMAC | C 1/12 #181 | N/A | N/A |
| Drones | UAVS | C 0/12 #235 | N/A | AT RISK |
| Drones | ONDS | C 1/12 #173 | DEEP VALUE +100% (LOW) | DISRUPTOR [research: innovating] |
| Drones | DPRO | C 0/12 #229 | N/A | BEING DISRUPTED |
| Drones | KTOS | C 0/12 #205 | FAIR -3% (MED) | INNOVATING |
| Drones | AVAV | C 4/12 #103 | N/A | AT RISK |
| Drones | RCAT | C 0/12 #231 | DEEP VALUE +100% (LOW) | AT RISK |
| Raw materials | RIO | C 0/12 #198 | FAIR +5% (HIGH) | STABLE |
| Raw materials | SCCO | C 2/12 #141 | EXPENSIVE -27% (HIGH) | INNOVATING (quant STABLE) [research: innovating] |
| Raw materials | BHP | C 2/12 #133 | RICH -17% (HIGH) | STABLE |
| Raw materials | CENX | C 0/12 #204 | FAIR +0% (MED) | STABLE |
| Raw materials | FCX | C 2/12 #136 | RICH -25% (MED) | STABLE |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| ZS | 13.4 | 70.6 |  |
| REGN | 26.3 | 59.1 |  |
| MRNA | 684.4 | 58.6 |  |
| DIS | 14.1 | 62.2 |  |
| DLTR | 15.0 | 52.5 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| SOXL | 4.6 | 41.9 |  |
| IREN | -58.8 | 41.4 | SPEC |
| INOD | -35.5 | 40.2 | SPEC |
| CRDO | -19.3 | 38.8 |  |
| ASTS | -60.4 | 41.4 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._