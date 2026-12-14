# Strategy report - MORNING  (2026-12-14 15:15 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAR | A+ | 12/12 | #2 | 21 EMA pullback | Other |  |  |  | 417.63 | 11.2 | 417.63 | 405.2 | 432.09 | -3.0% |
| PG | A+ | 12/12 | #3 | RSI2 dip | Other |  |  |  | 172.93 | 5.7 | 172.93 | 169.04 | 177.08 | -2.3% |
| MA | A+ | 12/12 | #4 | RSI2 dip | Other |  |  |  | 659.92 | 7.1 | 659.92 | 638.95 | 677.43 | -3.2% |
| CME | A+ | 12/12 | #6 | RSI2 dip | Other |  |  |  | 314.13 | 7.4 | 314.13 | 305.15 | 323.63 | -2.9% |
| MMM | A+ | 12/12 | #8 | 21 EMA pullback | Other |  |  |  | 182.48 | 16.8 | 182.48 | 175.42 | 192.73 | -3.9% |
| ABBV | A+ | 12/12 | #9 | 21 EMA pullback | Other |  |  |  | 290.4 | 28.7 | 290.4 | 280.48 | 300.28 | -3.4% |
| MRNA | A+ | 11/12 | #11 | RSI2 dip | Other |  | HELD |  | 234.61 | 5.4 | 234.61 | 210.42 | 258.39 | -10.3% |
| LLY | A+ | 11/12 | #14 | 21 EMA pullback | Other |  |  |  | 1365.76 | 13.3 | 1365.76 | 1312.63 | 1431.67 | -3.9% |
| AMGN | A | 10/12 | #21 | 21 EMA pullback | Other |  |  |  | 472.94 | 31.0 | 472.94 | 449.64 | 485.35 | -4.9% |
| COST | A | 10/12 | #22 | RSI2 dip | Other |  |  |  | 1039.26 | 1.0 | 1039.26 | 1016.81 | 1087.82 | -2.2% |
| WMT | A | 10/12 | #23 | RSI2 dip | Other |  |  |  | 123.04 | 2.6 | 123.04 | 119.66 | 128.11 | -2.7% |

### How to read this (concentration & sizing)
- 📌 **Already held (marked HELD):** MRNA. A new buy ADDS to the existing position — skip unless you mean to add, and re-check the per-name cap on the combined size.
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): HPQ (C 3/12), GILD (B 7/12), COP (C 6/12), MDLZ (C 7/12), TGT (B 7/12), MO (B 10/12), MRK (C 4/12), PFE (C 5/12), CL (B 8/12), KO (B 9/12), SPGI (B 10/12), CVX (C 5/12), ACN (B 9/12), NUE (B 9/12)

## Quality ranking — top 25 of 235 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | A+ | 12/12 | +40.5% | -2.1% | RICH -18% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | MAR | A+ | 12/12 | +30.2% | -3.3% | EXPENSIVE -30% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | PG | A+ | 12/12 | +24.3% | -2.3% | FAIR -6% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | MA | A+ | 12/12 | +21.5% | -2.6% | FAIR +2% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | V | A+ | 12/12 | +21.1% | -2.0% | RICH -14% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | CME | A+ | 12/12 | +20.6% | -3.8% | FAIR +4% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | ASND | A+ | 12/12 | +19.7% | -3.4% | N/A | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | MMM | A+ | 12/12 | +17.2% | -5.9% | EXPENSIVE -40% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | ABBV | A+ | 12/12 | +16.8% | -3.3% | EXPENSIVE -41% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | ROKU | A+ | 12/12 | +12.1% | -1.4% | DEEP VALUE +100% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | MRNA | A+ | 11/12 | +69.6% | -12.8% | EXPENSIVE -50% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | DLTR | A+ | 11/12 | +37.6% | -4.3% | DEEP VALUE +35% (LOW) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | DIS | A+ | 11/12 | +30.7% | -0.6% | FAIR +4% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | LLY | A+ | 11/12 | +26.6% | -5.4% | RICH -19% (LOW) | DISRUPTOR | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | PANW | A+ | 11/12 | +24.9% | -5.6% | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 16 | SPOT | A+ | 11/12 | +19.6% | -2.5% | FAIR +7% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | CSCO | A+ | 11/12 | +16.9% | -6.4% | EXPENSIVE -46% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 18 | RTX | A+ | 11/12 | +11.2% | -9.1% | RICH -13% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 19 | ZS | A | 10/12 | +42.3% | -13.0% | DEEP VALUE +28% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | TLN | A | 10/12 | +38.7% | -14.8% | N/A | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | AMGN | A | 10/12 | +32.3% | -2.6% | EXPENSIVE -30% (HIGH) | DISRUPTOR (quant INNOVATING) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, HH/HL |
| 22 | COST | A | 10/12 | +21.7% | -6.7% | RICH -21% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | WMT | A | 10/12 | +20.2% | -8.3% | EXPENSIVE -43% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | LMT | B | 10/12 | +19.5% | -10.9% | FAIR -8% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | SPGI | B | 10/12 | +16.6% | -12.0% | UNDERVALUED +15% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 22 of 220)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 801.8 | 50.5 | T |
| 2 **TOP** | SNDK | 248.2 | 43.5 | F |
| 3 **TOP** | MU | 215.3 | 55.0 | T |
| 4 **TOP** | DELL | 157.6 | 41.4 | F |
| 5 **TOP** | LITE | 157.0 | 50.6 | F |
| 6 **TOP** | AAOI | 132.4 | 36.4 | F |
| 7 **TOP** | AMD | 116.4 | 45.3 | F |
| 8 **TOP** | VLO | 109.0 | 37.9 | T |
| 9 **TOP** | MPC | 107.3 | 34.5 | T |
| 10 **TOP** | TXN | 90.5 | 45.3 | T |
| 11 **TOP** | PSX | 86.1 | 37.7 | T |
| 12 **TOP** | VIAV | 81.9 | 54.1 | F |
| 13 **TOP** | MRVL | 81.3 | 49.1 | F |
| 14 **TOP** | TGT | 79.6 | 43.4 | T |
| 15 **TOP** | NUE | 70.3 | 44.9 | T |
| 16 **TOP** | ADI | 69.4 | 42.7 | F |
| 17 **TOP** | CRWD | 68.6 | 49.3 | T |
| 18 **TOP** | INTC | 68.0 | 40.7 | F |
| 19 **TOP** | AMAT | 63.9 | 41.1 | F |
| 20 **TOP** | ROKU | 60.9 | 61.0 | T |
| 21 **TOP** | MRK | 59.0 | 40.5 | T |
| 22 **TOP** | PANW | 57.0 | 62.8 | T |
| 23  | COHR | 56.6 | 59.8 | F |
| 24  | COP | 55.7 | 33.1 | T |
| 25  | RBRK | 53.6 | 47.2 | T |
| 26  | ABNB | 53.1 | 58.5 | T |
| 27  | LRCX | 52.4 | 39.5 | F |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | AMZN | Other | 255.76 | 49.5 | 68.6 | -0.1% | -0.3% | 13.6 | DEEP VALUE +100% (LOW) | 512.4 | +28% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: business changed (margin 32% vs 13% 10-yr median): its own history is a weak yardstick; far from its own history: the market has re-rated it, find out why; analysts agree | disruption: revenue +12%/yr over 3 yrs; gross margin up 6 pts (50%); research 2026-10-12: AWS grew 28% last quarter and Trainium is reported at a ~$20B annual pace with large Anthropic/OpenAI commitments; Amazon gains from the AI-compute shift rather than being displaced by it. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | CVX | Energy | 199.05 | 31.1 | 8.8 | -5.3% | -7.9% | 39.5 | FAIR -8% (HIGH) | 183.5 | +16% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Same oil-demand-peak risk as the majors (IEA peak ~2029, EVs displacing ~5.4 mb/d by 2030); slower US EV adoption pushes it out. A risk, not yet showing in demand or pricing. |
| 🟢 oversold | COP | Energy | 127.97 | 33.1 | 1.3 | -5.9% | -8.1% | 55.7 | FAIR -2% (HIGH) | 126.45 | +22% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Pure upstream producer, most exposed to a post-2030 oil demand peak (IEA ~2029); demand still rising this decade, so the EV threat is not visible in its volumes yet. |
| 🟢 oversold | KO | Other | 93.41 | 41.3 | 4.8 | -3.0% | -0.9% | 39.5 | FAIR -2% (HIGH) | 91.98 | +6% | STABLE | steady |
| 🟢 oversold | GILD | Other | 161.18 | 36.9 | 0.7 | -5.9% | -1.8% | 34.4 | EXPENSIVE -28% (LOW) | 115.43 | +9% | STABLE | steady: business changed (margin 4% vs 40% 10-yr median): its own history is a weak yardstick | disruption: revenue flat (+3%/yr over 3 yrs); R&D 20% of revenue |
| 🟢 oversold | MRK | Other | 137.54 | 40.5 | 3.1 | -2.1% | -4.2% | 59.0 | EXPENSIVE -38% (LOW) | 85.14 | +20% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |
| 🟢 oversold | COST | Other | 1039.26 | 39.1 | 1.0 | -4.5% | +0.0% | 19.9 | RICH -21% (HIGH) | 826.7 | +4% | STABLE | steady |
| 🟢 oversold | CL | Other | 95.7 | 42.9 | 4.2 | -2.9% | +0.0% | 27.7 | RICH -14% (HIGH) | 82.7 | +8% | STABLE | steady |
| 🟢 oversold | WMT | Other | 123.04 | 41.8 | 2.6 | -3.5% | +0.3% | 25.0 | EXPENSIVE -43% (HIGH) | 70.07 | +8% | STABLE | steady |
| 🟢 oversold | NUE | Other | 250.77 | 44.9 | 9.5 | -2.0% | -2.6% | 70.3 | EXPENSIVE -30% (MED) | 174.55 | +21% | STABLE | cyclical: analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors |
| 🟢 oversold | MDLZ | Other | 62.99 | 34.2 | 1.7 | -5.1% | -2.7% | 18.8 | DEEP VALUE +26% (HIGH) | 79.44 | +14% | AT RISK | **VALUE TRAP?** steady: analysts agree | disruption: gross margin down 11 pts vs 5-yr median (28%) |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | AT RISK | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +21% next year |
| MU | no | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +108% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| DELL | no | EXPENSIVE -41% (MED) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +79% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | yes | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| WDC | no | EXPENSIVE -44% (LOW) | DISRUPTOR [research: innovating] | revenue +27%/yr over 3 yrs; analysts see revenue +65% next year; research 2026-10-06: AI data-lake build-out made nearline HDDs scarce: sold out for 2026, LTAs into 2027-28, 26TB CMR/32TB UltraSMR ramp, HAMR in hyperscale qualification for 2027; flash substitution is a long-run risk but SSDs cost ~16x per TB. |
| AMD | no | EXPENSIVE -29% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | yes | EXPENSIVE -41% (LOW) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -30% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | yes | FAIR -4% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | yes | EXPENSIVE -39% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Theme watchlists — your picks, graded (display only)
Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, B holdable, C neither); value and disruption as above. Context, not signals.

| List | Ticker | Quality | Value | Disruption |
|---|---|---|---|---|
| Drones | EH | C 0/12 #210 | DEEP VALUE +100% (LOW) | INNOVATING |
| Drones | ZENA | C 0/12 #234 | N/A | INNOVATING |
| Drones | UMAC | C 0/12 #225 | N/A | N/A |
| Drones | UAVS | C 0/12 #231 | N/A | AT RISK |
| Drones | ONDS | C 0/12 #218 | DEEP VALUE +100% (LOW) | DISRUPTOR |
| Drones | DPRO | C 0/12 #228 | DEEP VALUE +53% (LOW) | BEING DISRUPTED |
| Drones | KTOS | C 1/12 #158 | FAIR -6% (MED) | INNOVATING |
| Drones | AVAV | C 2/12 #118 | N/A | AT RISK |
| Drones | RCAT | C 0/12 #235 | DEEP VALUE +100% (LOW) | AT RISK |
| Raw materials | RIO | C 0/12 #191 | FAIR +7% (HIGH) | STABLE |
| Raw materials | SCCO | C 1/12 #150 | RICH -23% (HIGH) | INNOVATING (quant STABLE) [research: innovating] |
| Raw materials | BHP | C 1/12 #139 | RICH -13% (MED) | STABLE |
| Raw materials | CENX | C 0/12 #199 | FAIR -1% (MED) | STABLE |
| Raw materials | FCX | C 1/12 #154 | RICH -14% (MED) | STABLE |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| REGN | 27.4 | 66.7 |  |
| MAR | 43.2 | 50.3 |  |
| PG | 19.4 | 56.4 |  |
| MA | 15.8 | 53.1 |  |
| V | 21.6 | 56.7 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -55.7 | 34.7 | SPEC |
| ASTS | -59.3 | 34.1 | SPEC |
| NNE | -71.5 | 29.7 | SPEC |
| UMAC | 8.7 | 42.9 |  |
| UUUU | -57.8 | 39.5 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._