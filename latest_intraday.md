# Strategy report - INTRADAY  (2026-12-31 18:08 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REGN | A+ | 12/12 | #3 | 21 EMA pullback | Other |  |  |  | 1025.78 | 13.2 | 1025.78 | 995.7 | 1060.48 | -2.9% |
| DIS | A+ | 12/12 | #5 | RSI2 dip | Other |  |  |  | 132.29 | 8.1 | 132.29 | 127.92 | 136.27 | -3.3% |
| DLTR | A+ | 12/12 | #6 | 21 EMA pullback | Other |  |  |  | 147.17 | 18.5 | 147.17 | 139.42 | 153.58 | -5.3% |
| UPS | A+ | 12/12 | #8 | 21 EMA pullback | Other |  |  |  | 113.57 | 15.2 | 113.57 | 109.55 | 119.13 | -3.5% |
| V | A+ | 12/12 | #9 | RSI2 dip | Other |  |  |  | 435.12 | 6.0 | 435.12 | 422.76 | 447.41 | -2.8% |
| MA | A+ | 12/12 | #10 | RSI2 dip | Other |  |  |  | 665.05 | 8.4 | 665.05 | 646.13 | 685.49 | -2.8% |
| PG | A+ | 12/12 | #11 | RSI2 dip | Other |  |  |  | 172.23 | 5.5 | 172.23 | 169.19 | 176.79 | -1.8% |
| AMGN | A+ | 12/12 | #13 | 21 EMA pullback | Other |  |  |  | 469.5 | 13.2 | 469.5 | 457.25 | 485.35 | -2.6% |
| MMM | A+ | 12/12 | #14 | 21 EMA pullback | Other |  |  | 2027-01-19 | 185.28 | 15.1 | 185.28 | 178.32 | 192.73 | -3.8% |
| ABBV | A+ | 12/12 | #15 | 21 EMA pullback | Other |  |  |  | 290.58 | 20.7 | 290.58 | 284.25 | 295.04 | -2.2% |
| SPOT | A+ | 11/12 | #20 | 21 EMA pullback | Other |  |  |  | 621.69 | 44.5 | 621.69 | 595.57 | 648.36 | -4.2% |
| SPGI | A+ | 11/12 | #22 | RSI2 dip | Other |  |  |  | 465.7 | 8.2 | 465.7 | 449.59 | 478.61 | -3.5% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): ABNB (C 7/12), PYPL (C 6/12), TXN (C 6/12), ASND (B 8/12), EMR (B 8/12), GE (B 9/12), BLK (B 8/12), MPWR (C 7/12), VRTX (C 6/12), AAPL (C 6/12), CL (C 6/12), NXPI (B 8/12), MRK (C 4/12), SBUX (B 10/12)

## Quality ranking — top 25 of 236 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | ZS | A+ | 12/12 | +56.6% | -1.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | RBRK | A+ | 12/12 | +49.2% | 0.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | REGN | A+ | 12/12 | +45.4% | -3.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | MRNA | A+ | 12/12 | +38.2% | -6.9% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | DIS | A+ | 12/12 | +36.3% | -2.9% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | DLTR | A+ | 12/12 | +34.4% | -4.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | CME | A+ | 12/12 | +27.8% | -0.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | UPS | A+ | 12/12 | +26.8% | -5.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | V | A+ | 12/12 | +26.5% | -2.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | MA | A+ | 12/12 | +26.4% | -3.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | PG | A+ | 12/12 | +25.4% | -2.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | NUE | A+ | 12/12 | +21.5% | -3.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | AMGN | A+ | 12/12 | +21.1% | -3.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | MMM | A+ | 12/12 | +19.5% | -4.3% | EXPENSIVE -41% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | ABBV | A+ | 12/12 | +17.5% | -3.2% | EXPENSIVE -41% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | TMO | A+ | 12/12 | +15.7% | -1.6% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | ROKU | A+ | 12/12 | +11.4% | -1.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | TLN | A+ | 11/12 | +38.7% | -3.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | PANW | A+ | 11/12 | +34.7% | -2.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 20 | SPOT | A+ | 11/12 | +32.2% | -4.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | CSCO | A+ | 11/12 | +28.9% | -2.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 22 | SPGI | A+ | 11/12 | +25.8% | -9.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | NET | A+ | 11/12 | +21.9% | -2.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 24 | MO | B | 11/12 | +19.8% | -3.7% | RICH -16% (HIGH) | AT RISK [research: threatened] | MA STACK, 21 EMA UP, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | GD | B | 11/12 | +19.5% | -4.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 22 of 221)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 887.3 | 54.6 | T |
| 2 **TOP** | SNDK | 257.3 | 39.8 | F |
| 3 **TOP** | MU | 204.2 | 41.6 | F |
| 4 **TOP** | DELL | 167.2 | 51.4 | F |
| 5 **TOP** | PANW | 111.8 | 70.1 | T |
| 6 **TOP** | AMD | 111.0 | 48.3 | F |
| 7 **TOP** | WDC | 106.2 | 53.0 | F |
| 8 **TOP** | VLO | 94.7 | 62.9 | T |
| 9 **TOP** | MPC | 93.7 | 56.0 | T |
| 10 **TOP** | TGT | 87.5 | 39.1 | T |
| 11 **TOP** | VIAV | 85.7 | 47.3 | F |
| 12 **TOP** | CRWD | 84.9 | 61.1 | T |
| 13 **TOP** | LITE | 82.5 | 47.5 | F |
| 14 **TOP** | PSX | 79.5 | 60.7 | T |
| 15 **TOP** | TXN | 75.4 | 47.8 | T |
| 16 **TOP** | MRVL | 68.7 | 45.9 | F |
| 17 **TOP** | NET | 68.6 | 64.0 | T |
| 18 **TOP** | NUE | 67.3 | 56.6 | T |
| 19 **TOP** | ROKU | 66.3 | 61.0 | T |
| 20 **TOP** | AAOI | 65.1 | 32.7 | F |
| 21 **TOP** | COHR | 62.6 | 46.7 | F |
| 22 **TOP** | FCEL | 61.8 | 29.4 | F |
| 23  | INTC | 56.3 | 43.8 | F |
| 24  | ABNB | 55.3 | 43.0 | T |
| 25  | COP | 55.1 | 57.4 | T |
| 26  | MPWR | 53.6 | 49.2 | T |
| 27  | RBRK | 47.0 | 75.0 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | ASND | Other | 256.48 | 38.4 | 3.5 | -4.3% | -2.6% | 28.4 | N/A | — | — | DISRUPTOR [research: innovating] | steady: not enough history for this industry's multiples | disruption: revenue +138%/yr over 3 yrs; analysts see revenue +98% next year; research 2026-10-05: Yorvipath (hypoparathyroidism) revenue ~EUR252M in Q2 2026, 6,300+ US patient enrollments, launches in 35+ countries; TransCon pipeline extends it. Single-product concentration is the risk. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | MRK | Other | 136.63 | 42.8 | 8.8 | -1.6% | -3.7% | 38.6 | EXPENSIVE -38% (LOW) | 84.96 | +20% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other; analysts disagree | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |
| 🟢 oversold | BLK | Other | 1103.68 | 43.1 | 4.3 | -1.1% | -3.8% | 12.2 | RICH -16% (LOW) | 933.28 | +21% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: its multiples disagree with each other; analysts disagree | disruption: revenue +11%/yr over 3 yrs; analysts see revenue +22% next year; research 2026-12-07: Leads the tokenization push (forecasts a $20T tokenized-asset market by 2030) and is digitizing private-markets processes; the risk is fee compression, not obsolescence, and AI is framed by management as a wealth-access theme it sells into. |
| 🟢 oversold | CL | Other | 93.85 | 39.2 | 6.2 | -2.5% | -3.0% | 21.5 | RICH -12% (HIGH) | 82.7 | +10% | STABLE | steady |
| 🟢 oversold | VRTX | Other | 511.24 | 41.1 | 4.4 | -2.9% | -4.1% | 22.1 | RICH -18% (HIGH) | 418.69 | +19% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady | disruption: revenue +10%/yr over 3 yrs; R&D 33% of revenue; research 2026-10-13: Cystic fibrosis franchise plus newer markets (non-opioid pain, gene editing); a 2025 phase-2 pain-drug failure cut the pain upside, so it gains from new therapies but has not yet proven a large new market. |
| 🟢 oversold | EMR | Other | 159.02 | 45.9 | 3.6 | -1.2% | -2.2% | 29.0 | RICH -22% (HIGH) | 125.82 | +7% | INNOVATING (quant STABLE) [research: innovating] | cyclical | disruption: gross margin up 4 pts (53%); cyclical: judged on 5-yr trends; research 2026-12-09: Industrial automation leader whose AI-enabled control software (DeltaV, Ovation, Nigel.ai) is a growth driver, not a threat: Software & Systems underlying sales +11% in FQ3 2026, software ACV +9% to $1.68B, Ovation orders +74% on data-center and utility wins. Risk is software-renewal timing, not obsolescence. |
| 🟢 oversold | AAPL | Other | 335.69 | 42.5 | 4.7 | -1.5% | -2.9% | 24.1 | EXPENSIVE -29% (HIGH) | 242.02 | +5% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | TXN | Semis | 282.3 | 47.8 | 3.5 | -0.5% | -2.4% | 75.4 | EXPENSIVE -30% (HIGH) | 200.85 | +15% | STABLE [research: neutral] | cyclical | disruption: analysts see revenue +27% next year; cyclical: judged on 5-yr trends; research 2026-11-06: Analog leader with a 300mm-fab cost edge; main risk is subsidized Chinese mature-node analog makers (e.g. Will Semi, 3Peak) pressuring price in cost-sensitive segments, plus fab under-utilization. Share loss not clearly visible yet; sources disagree on China exposure. |
| 🟢 oversold | ABNB | Other | 177.22 | 43.0 | 1.5 | -3.5% | -1.2% | 55.3 | FAIR -4% (LOW) | 171.2 | +12% | AT RISK [research: innovating] | steady: business changed (margin 27% vs 5% 10-yr median): its own history is a weak yardstick | disruption: revenue +13%/yr over 3 yrs; gross margin down 10 pts vs 5-yr median (72%); research 2026-10-28: AI concierge/agentic app and AI support (40%+ issues resolved) defend traffic; chatbot referrals convert better than Google. Services/experiences still tiny and growth slowed ~40% (2022) to ~10% (2025), so the new-market claim is unproven. |
| 🟢 oversold | SBUX | Other | 104.81 | 47.3 | 9.4 | -0.9% | -1.1% | 28.9 | RICH -24% (HIGH) | 80.54 | +10% | AT RISK | steady | disruption: revenue flat (+2%/yr over 3 yrs); analysts expect revenue -0% next year |
| 🟡 dip | EOG | Energy | 149.07 | 54.3 | 46.4 | +2.6% | -0.9% | 39.1 | UNDERVALUED +12% (HIGH) | 167.71 | +10% | STABLE [research: neutral] | cyclical: analysts agree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Low-cost shale producer; gas demand from LNG and data-center power is a tailwind (management sees 3-5%/yr US gas demand growth), but it is a commodity producer riding a trend, not creating a market. |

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

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| ZS | 13.4 | 65.9 |  |
| REGN | 26.3 | 55.8 |  |
| MRNA | 684.4 | 54.6 |  |
| DIS | 14.1 | 57.0 |  |
| DLTR | 15.0 | 51.3 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| SOXL | 4.6 | 40.9 |  |
| IREN | -58.8 | 41.0 | SPEC |
| CRDO | -19.3 | 38.4 |  |
| INOD | -35.5 | 40.9 | SPEC |
| ASTS | -60.4 | 40.5 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._