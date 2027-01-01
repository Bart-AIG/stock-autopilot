# Strategy report - MORNING  (2027-01-01 15:11 UTC)

## >>> ACTION <<<

## 📅 MONTHLY REBALANCE DUE (first trading day of the month)
Run the monthly portfolio review alongside today's signals:
- **Momentum rotate:** re-rank the 12-1 top decile (below); exit held momentum names that dropped out of the decile or broke the 200-day MA; weigh the better-play list.
- **Concentration check:** trim any position over the per-name cap (30% of account value) or the speculative sleeve over ~25%; confirm the operational reserve.
- **Cull the laggards:** this is the moment to sell underwater names whose thesis has weakened — they carry no price stop, so the monthly review is their exit gate.
- **Quarterly deep review:** re-confirm the thesis on every long-held position and re-sleeve (swing/momentum) anything that has drifted.

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REGN | A+ | 12/12 | #3 | 21 EMA pullback | Other |  |  |  | 1026.73 | 13.8 | 1026.73 | 996.76 | 1060.48 | -2.9% |
| DLTR | A+ | 12/12 | #5 | 21 EMA pullback | Other |  |  |  | 147.44 | 19.6 | 147.44 | 139.7 | 153.58 | -5.2% |
| V | A+ | 12/12 | #8 | RSI2 dip | Other |  |  |  | 434.24 | 5.5 | 434.24 | 421.72 | 447.41 | -2.9% |
| MA | A+ | 12/12 | #9 | RSI2 dip | Other |  |  |  | 663.6 | 7.8 | 663.6 | 644.44 | 685.49 | -2.9% |
| PG | A+ | 12/12 | #10 | RSI2 dip | Other |  |  | 2027-01-22 | 172.63 | 6.5 | 172.63 | 169.64 | 177.08 | -1.7% |
| AMGN | A+ | 12/12 | #12 | 21 EMA pullback | Other |  |  |  | 470.33 | 15.2 | 470.33 | 458.11 | 485.35 | -2.6% |
| MO | A+ | 12/12 | #13 | 21 EMA pullback | Other |  |  |  | 76.61 | 13.1 | 76.61 | 74.1 | 79.28 | -3.3% |
| MMM | A+ | 12/12 | #14 | 21 EMA pullback | Other |  |  | 2027-01-19 | 185.69 | 16.4 | 185.69 | 178.76 | 192.73 | -3.7% |
| ABBV | A+ | 12/12 | #15 | 21 EMA pullback | Other |  |  |  | 290.78 | 21.8 | 290.78 | 284.46 | 295.04 | -2.2% |
| SPGI | A+ | 11/12 | #22 | 21 EMA pullback | Other |  |  |  | 466.76 | 10.3 | 466.76 | 450.68 | 478.61 | -3.4% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): ABNB (C 7/12), ASND (B 8/12), EMR (B 8/12), PYPL (C 7/12), TXN (C 6/12), GE (B 9/12), BLK (B 8/12), VRTX (C 5/12), AAPL (C 6/12), MPWR (C 7/12), CL (C 6/12), NXPI (B 8/12)

## Quality ranking — top 25 of 235 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | ZS | A+ | 12/12 | +56.8% | -1.1% | UNDERVALUED +12% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | RBRK | A+ | 12/12 | +50.9% | 0.0% | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | REGN | A+ | 12/12 | +45.0% | -3.2% | RICH -18% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | DIS | A+ | 12/12 | +36.7% | -2.3% | FAIR +3% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | DLTR | A+ | 12/12 | +34.2% | -4.7% | DEEP VALUE +36% (LOW) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | CME | A+ | 12/12 | +27.5% | -0.8% | FAIR +1% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | UPS | A+ | 12/12 | +26.8% | -5.0% | UNDERVALUED +12% (MED) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | V | A+ | 12/12 | +26.0% | -2.9% | RICH -15% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | MA | A+ | 12/12 | +26.0% | -3.2% | FAIR +2% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | PG | A+ | 12/12 | +25.2% | -2.5% | FAIR -6% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | NUE | A+ | 12/12 | +21.4% | -3.5% | EXPENSIVE -36% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | AMGN | A+ | 12/12 | +20.8% | -3.1% | EXPENSIVE -30% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | MO | A+ | 12/12 | +19.7% | -3.4% | RICH -15% (HIGH) | AT RISK [research: threatened] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | MMM | A+ | 12/12 | +19.2% | -4.3% | EXPENSIVE -41% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | ABBV | A+ | 12/12 | +17.2% | -3.2% | EXPENSIVE -41% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | TMO | A+ | 12/12 | +15.7% | -1.3% | RICH -22% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | RBLX | A+ | 11/12 | +88.3% | -9.8% | DEEP VALUE +100% (LOW) | DISRUPTOR | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | TLN | A+ | 11/12 | +39.3% | -2.8% | N/A | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | PANW | A+ | 11/12 | +35.1% | -1.7% | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 20 | SPOT | A+ | 11/12 | +32.3% | -3.8% | FAIR +6% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | CSCO | A+ | 11/12 | +28.8% | -2.2% | EXPENSIVE -49% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 22 | SPGI | A+ | 11/12 | +25.6% | -9.7% | UNDERVALUED +12% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | NET | A+ | 11/12 | +22.2% | -1.6% | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 24 | GD | B | 11/12 | +19.8% | -3.8% | FAIR -6% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | GM | B | 11/12 | +19.2% | -2.3% | FAIR -6% (MED) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 22 of 221)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 950.2 | 56.8 | T |
| 2 **TOP** | SNDK | 250.9 | 39.8 | F |
| 3 **TOP** | MU | 200.4 | 41.5 | F |
| 4 **TOP** | DELL | 162.7 | 52.0 | F |
| 5 **TOP** | PANW | 113.1 | 71.5 | T |
| 6 **TOP** | AMD | 112.7 | 48.9 | T |
| 7 **TOP** | WDC | 102.0 | 52.7 | F |
| 8 **TOP** | VLO | 99.8 | 63.3 | T |
| 9 **TOP** | MPC | 96.5 | 56.0 | T |
| 10 **TOP** | TGT | 94.8 | 40.9 | T |
| 11 **TOP** | LITE | 94.0 | 47.2 | F |
| 12 **TOP** | CRWD | 85.3 | 62.3 | T |
| 13 **TOP** | PSX | 83.8 | 60.8 | T |
| 14 **TOP** | VIAV | 82.5 | 47.4 | F |
| 15 **TOP** | MRVL | 65.7 | 46.4 | F |
| 16 **TOP** | AAOI | 65.3 | 32.7 | F |
| 17 **TOP** | NET | 64.0 | 64.9 | T |
| 18 **TOP** | ROKU | 63.4 | 61.0 | T |
| 19 **TOP** | TXN | 62.5 | 48.5 | T |
| 20 **TOP** | NUE | 60.6 | 57.1 | T |
| 21 **TOP** | FCEL | 58.7 | 29.9 | F |
| 22 **TOP** | COHR | 58.1 | 46.6 | F |
| 23  | COP | 57.6 | 58.9 | T |
| 24  | ABNB | 55.5 | 44.1 | T |
| 25  | FDX | 48.8 | 50.1 | F |
| 26  | RBRK | 47.0 | 75.8 | T |
| 27  | MPWR | 44.0 | 49.9 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | ASND | Other | 256.65 | 38.6 | 3.9 | -4.3% | -2.5% | 38.8 | N/A | — | — | DISRUPTOR [research: innovating] | steady: not enough history for this industry's multiples | disruption: revenue +138%/yr over 3 yrs; analysts see revenue +98% next year; research 2026-10-05: Yorvipath (hypoparathyroidism) revenue ~EUR252M in Q2 2026, 6,300+ US patient enrollments, launches in 35+ countries; TransCon pipeline extends it. Single-product concentration is the risk. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | BLK | Other | 1104.59 | 43.3 | 4.7 | -1.0% | -3.7% | 12.4 | RICH -16% (LOW) | 933.28 | +22% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: its multiples disagree with each other; analysts disagree | disruption: revenue +11%/yr over 3 yrs; analysts see revenue +22% next year; research 2026-12-07: Leads the tokenization push (forecasts a $20T tokenized-asset market by 2030) and is digitizing private-markets processes; the risk is fee compression, not obsolescence, and AI is framed by management as a wealth-access theme it sells into. |
| 🟢 oversold | CL | Other | 94.06 | 40.0 | 7.8 | -2.3% | -2.8% | 25.1 | RICH -12% (HIGH) | 82.7 | +11% | STABLE [research: neutral] | steady | disruption: research 2026-12-31: Mature oral-care/personal-care/pet-nutrition staple; no named technology making its core products obsolete. Watch items: private-label and promotional competition (exited private-label pet food), category volatility; 2026 organic growth guide 1-4%, oral care leading. |
| 🟢 oversold | VRTX | Other | 512.51 | 41.7 | 5.7 | -2.7% | -3.9% | 24.6 | RICH -18% (HIGH) | 418.69 | +19% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady | disruption: revenue +10%/yr over 3 yrs; R&D 33% of revenue; research 2026-10-13: Cystic fibrosis franchise plus newer markets (non-opioid pain, gene editing); a 2025 phase-2 pain-drug failure cut the pain upside, so it gains from new therapies but has not yet proven a large new market. |
| 🟢 oversold | EMR | Other | 159.45 | 46.5 | 4.2 | -0.9% | -1.9% | 27.3 | RICH -21% (HIGH) | 125.85 | +8% | INNOVATING (quant STABLE) [research: innovating] | cyclical | disruption: gross margin up 4 pts (53%); cyclical: judged on 5-yr trends; research 2026-12-09: Industrial automation leader whose AI-enabled control software (DeltaV, Ovation, Nigel.ai) is a growth driver, not a threat: Software & Systems underlying sales +11% in FQ3 2026, software ACV +9% to $1.68B, Ovation orders +74% on data-center and utility wins. Risk is software-renewal timing, not obsolescence. |
| 🟢 oversold | AAPL | Other | 337.33 | 44.1 | 6.1 | -1.1% | -2.4% | 22.6 | EXPENSIVE -28% (HIGH) | 242.01 | +5% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | TXN | Semis | 283.62 | 48.5 | 4.6 | -0.1% | -1.9% | 62.5 | EXPENSIVE -29% (HIGH) | 200.73 | +16% | STABLE [research: neutral] | cyclical | disruption: analysts see revenue +27% next year; cyclical: judged on 5-yr trends; research 2026-11-06: Analog leader with a 300mm-fab cost edge; main risk is subsidized Chinese mature-node analog makers (e.g. Will Semi, 3Peak) pressuring price in cost-sensitive segments, plus fab under-utilization. Share loss not clearly visible yet; sources disagree on China exposure. |
| 🟢 oversold | ABNB | Other | 178.1 | 44.1 | 1.9 | -3.0% | -0.7% | 55.5 | FAIR -4% (LOW) | 171.2 | +12% | AT RISK [research: innovating] | steady: business changed (margin 27% vs 5% 10-yr median): its own history is a weak yardstick | disruption: revenue +13%/yr over 3 yrs; gross margin down 10 pts vs 5-yr median (72%); research 2026-10-28: AI concierge/agentic app and AI support (40%+ issues resolved) defend traffic; chatbot referrals convert better than Google. Services/experiences still tiny and growth slowed ~40% (2022) to ~10% (2025), so the new-market claim is unproven. |
| 🟡 dip | EOG | Energy | 149.2 | 54.6 | 50.2 | +2.6% | -0.9% | 40.7 | UNDERVALUED +12% (HIGH) | 167.77 | +11% | STABLE [research: neutral] | cyclical: analysts agree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Low-cost shale producer; gas demand from LNG and data-center power is a tailwind (management sees 3-5%/yr US gas demand growth), but it is a commodity producer riding a trend, not creating a market. |
| 🟡 dip | KO | Other | 93.24 | 43.2 | 10.9 | -1.1% | -2.0% | 33.8 | FAIR -1% (HIGH) | 91.98 | +7% | STABLE [research: neutral] | steady | disruption: research 2026-12-16: GLP-1 drugs (about 20% of US households have a user) shift demand from full-sugar to zero/diet; Coca-Cola is adapting via zero-sugar (mid-teens % of soda volume), smaller packs and Fairlife protein (new plant +30% capacity in 2026). A mix shift, not obsolescence. |
| 🟡 dip | LLY | Other | 1326.73 | 42.3 | 12.6 | -2.4% | -3.1% | 34.8 | RICH -17% (LOW) | 1097.08 | +13% | DISRUPTOR [research: disruptor] | steady: business changed (margin 52% vs 29% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: revenue +32%/yr over 3 yrs; analysts see revenue +41% next year; research 2026-12-16: Creating and leading the obesity-drug market: Zepbound held ~70% of new branded obesity scripts (Q4 2025), Lilly reportedly overtook Novo as market leader (Dec 2026), and oral orforglipron (Foundayo, launched Apr 2026, ~$1.6B 2026 consensus) widens it to pill users and a $50/mo Medicare pilot. |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | BEING DISRUPTED (quant AT RISK) [research: disrupted] | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +22% next year; research 2026-12-28: COVID vaccine revenue in structural decline (2025 $1.94B, -40%); new products (flu, norovirus) hit setbacks; cancer vaccine still pipeline-only. |
| DELL | yes | EXPENSIVE -44% (MED) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +79% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | yes | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| MU | yes | EXPENSIVE -37% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +111% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| MPC | yes | EXPENSIVE -33% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| VLO | yes | EXPENSIVE -45% (MED) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| CRWD | yes | EXPENSIVE -46% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |
| AMD | yes | EXPENSIVE -30% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| NET | no | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | revenue +31%/yr over 3 yrs; analysts see revenue +38% next year; research 2026-10-21: Moving from CDN/security into infrastructure for AI agents (agent runtime, Agent Memory, AI Search, Workers AI inference at the edge); revenue ~+34% YoY. Competes with AWS, Google, Akamai, Fastly, Vercel on this; gains from the shift. Sources are thin secondary coverage. |
| PSX | no | EXPENSIVE -30% (MED) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-06: Refiner + midstream; refining margins held up by tight supply (96% utilization Q2 2026) and midstream EBITDA targeted at $4.5B run rate by 2027. EV-driven gasoline decline is a long-run risk not yet visible in demand or results. |

## Theme watchlists — your picks, graded (display only)
Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, B holdable, C neither); value and disruption as above. Context, not signals.

| List | Ticker | Quality | Value | Disruption |
|---|---|---|---|---|
| Drones | EH | C 1/12 #167 | DEEP VALUE +100% (LOW) | INNOVATING |
| Drones | ZENA | C 0/12 #234 | N/A | INNOVATING |
| Drones | UMAC | C 1/12 #176 | N/A | N/A |
| Drones | UAVS | C 0/12 #232 | N/A | AT RISK |
| Drones | ONDS | C 1/12 #169 | DEEP VALUE +100% (LOW) | DISRUPTOR [research: innovating] |
| Drones | DPRO | C 0/12 #228 | N/A | BEING DISRUPTED |
| Drones | KTOS | C 0/12 #203 | FAIR -4% (MED) | INNOVATING |
| Drones | AVAV | C 4/12 #102 | N/A | AT RISK |
| Drones | RCAT | C 0/12 #230 | DEEP VALUE +100% (LOW) | AT RISK |
| Raw materials | RIO | C 0/12 #196 | FAIR +5% (HIGH) | STABLE |
| Raw materials | SCCO | C 2/12 #140 | EXPENSIVE -26% (HIGH) | INNOVATING (quant STABLE) [research: innovating] |
| Raw materials | BHP | C 2/12 #132 | RICH -17% (HIGH) | STABLE |
| Raw materials | CENX | C 0/12 #201 | FAIR -0% (MED) | STABLE |
| Raw materials | FCX | C 4/12 #104 | RICH -24% (MED) | STABLE |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| ZS | 13.4 | 66.7 |  |
| REGN | 26.3 | 55.7 |  |
| DIS | 14.1 | 59.2 |  |
| DLTR | 15.0 | 51.5 |  |
| CME | 15.6 | 62.4 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| SOXL | 4.6 | 41.2 |  |
| IREN | -58.8 | 41.0 | SPEC |
| CRDO | -19.3 | 39.0 |  |
| INOD | -35.5 | 41.9 | SPEC |
| ASTS | -60.4 | 41.5 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._