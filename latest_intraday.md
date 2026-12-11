# Strategy report - INTRADAY  (2026-12-11 17:06 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LLY | A+ | 12/12 | #5 | 21 EMA pullback | Other |  |  |  | 1384.04 | 39.6 | 1384.04 | 1328.67 | 1443.5 | -4.0% |
| MA | A+ | 12/12 | #8 | 21 EMA pullback | Other |  |  |  | 665.42 | 30.0 | 665.42 | 643.79 | 677.43 | -3.3% |
| CME | A+ | 12/12 | #10 | RSI2 dip | Other |  |  |  | 315.94 | 9.9 | 315.94 | 307.04 | 323.63 | -2.8% |
| CL | A+ | 12/12 | #12 | 21 EMA pullback | Other |  |  |  | 98.28 | 28.9 | 98.28 | 95.46 | 100.99 | -2.9% |
| MO | A+ | 12/12 | #13 | RSI2 dip | Other |  |  |  | 76.32 | 4.4 | 76.32 | 73.69 | 79.28 | -3.5% |
| COST | A+ | 11/12 | #20 | RSI2 dip | Other |  |  |  | 1061.44 | 3.1 | 1061.44 | 1038.64 | 1095.64 | -2.1% |
| WMT | A+ | 11/12 | #21 | 21 EMA pullback | Other |  |  |  | 125.34 | 47.0 | 125.34 | 121.73 | 130.75 | -2.9% |
| UPS | A+ | 11/12 | #23 | 21 EMA pullback | Other |  |  |  | 111.39 | 43.7 | 111.39 | 106.41 | 118.86 | -4.5% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): CVX (C 6/12), HPQ (C 3/12), COP (C 7/12), VLO (C 3/12), PSX (C 3/12), MPC (C 3/12), TMO (B 9/12), SNOW (C 3/12), AAPL (C 7/12)

## Quality ranking — top 25 of 235 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | MRNA | A+ | 12/12 | +73.2% | -9.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | REGN | A+ | 12/12 | +39.2% | -0.9% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | MAR | A+ | 12/12 | +31.8% | -1.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | DLTR | A+ | 12/12 | +31.8% | -3.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | LLY | A+ | 12/12 | +28.4% | -4.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | PG | A+ | 12/12 | +26.4% | -1.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | MMM | A+ | 12/12 | +23.7% | -2.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | MA | A+ | 12/12 | +22.6% | -1.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | V | A+ | 12/12 | +22.0% | -1.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | CME | A+ | 12/12 | +19.4% | -3.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | ABBV | A+ | 12/12 | +18.9% | -2.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | CL | A+ | 12/12 | +18.6% | -2.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | MO | A+ | 12/12 | +14.9% | -3.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | ROKU | A+ | 12/12 | +12.5% | -1.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | ASND | A+ | 12/12 | +9.7% | -3.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | DIS | A+ | 11/12 | +29.1% | -0.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | PANW | A+ | 11/12 | +29.0% | -3.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 18 | LMT | A+ | 11/12 | +22.8% | -9.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | SPOT | A+ | 11/12 | +22.5% | -0.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | COST | A+ | 11/12 | +22.3% | -4.7% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | WMT | A+ | 11/12 | +21.7% | -6.6% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 22 | CSCO | A+ | 11/12 | +15.7% | -7.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 23 | UPS | A+ | 11/12 | +15.5% | -7.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | KO | B | 11/12 | +12.8% | -4.8% | FAIR -3% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | MDLZ | B | 11/12 | +12.1% | -3.1% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 22 of 220)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 841.7 | 54.4 | T |
| 2 **TOP** | SNDK | 260.0 | 39.3 | F |
| 3 **TOP** | MU | 236.5 | 51.7 | F |
| 4 **TOP** | DELL | 169.3 | 40.8 | F |
| 5 **TOP** | LITE | 156.7 | 46.3 | F |
| 6 **TOP** | AAOI | 135.2 | 35.1 | F |
| 7 **TOP** | AMD | 132.8 | 43.2 | F |
| 8 **TOP** | MPC | 101.3 | 33.6 | T |
| 9 **TOP** | VLO | 101.1 | 37.2 | T |
| 10 **TOP** | TXN | 94.0 | 47.8 | T |
| 11 **TOP** | MRVL | 89.0 | 45.2 | F |
| 12 **TOP** | VIAV | 84.3 | 50.7 | F |
| 13 **TOP** | PSX | 83.7 | 35.6 | T |
| 14 **TOP** | NUE | 81.5 | 45.6 | T |
| 15 **TOP** | TGT | 77.7 | 49.1 | T |
| 16 **TOP** | ADI | 75.3 | 43.3 | F |
| 17 **TOP** | AMAT | 72.8 | 41.7 | F |
| 18 **TOP** | INTC | 65.0 | 41.0 | F |
| 19 **TOP** | CRWD | 64.6 | 49.2 | T |
| 20 **TOP** | MRK | 61.8 | 46.0 | T |
| 21 **TOP** | SOXL | 57.9 | 39.7 | F |
| 22 **TOP** | MPWR | 54.9 | 52.2 | T |
| 23  | PANW | 53.2 | 64.9 | T |
| 24  | ON | 52.0 | 44.6 | F |
| 25  | COP | 52.0 | 34.7 | T |
| 26  | FCX | 51.3 | 40.0 | F |
| 27  | NBIS | 51.3 | 38.1 | F |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | AMZN | Other | 253.71 | 47.7 | 49.6 | -1.1% | -1.1% | 6.9 | DEEP VALUE +100% (LOW) | 499.78 | +32% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: business changed (margin 32% vs 13% 10-yr median): its own history is a weak yardstick; far from its own history: the market has re-rated it, find out why; analysts agree | disruption: revenue +12%/yr over 3 yrs; gross margin up 6 pts (50%); research 2026-10-12: AWS grew 28% last quarter and Trainium is reported at a ~$20B annual pace with large Anthropic/OpenAI commitments; Amazon gains from the AI-compute shift rather than being displaced by it. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | COP | Energy | 129.27 | 34.7 | 1.6 | -5.4% | -7.1% | 52.0 | FAIR -6% (HIGH) | 126.45 | +15% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Pure upstream producer, most exposed to a post-2030 oil demand peak (IEA ~2029); demand still rising this decade, so the EV threat is not visible in its volumes yet. |
| 🟢 oversold | PSX | Energy | 235.92 | 35.6 | 5.4 | -4.6% | -10.5% | 83.7 | EXPENSIVE -26% (LOW) | 182.77 | +22% | STABLE [research: neutral] | cyclical: PEAK-CYCLE margins (12% vs 6% normal): earnings multiples ignored; analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-06: Refiner + midstream; refining margins held up by tight supply (96% utilization Q2 2026) and midstream EBITDA targeted at $4.5B run rate by 2027. EV-driven gasoline decline is a long-run risk not yet visible in demand or results. |
| 🟢 oversold | SNOW | AI-software | 265.18 | 40.8 | 8.7 | -5.6% | -12.9% | 11.0 | DEEP VALUE +32% (LOW) | 368.25 | +54% | INNOVATING (quant DISRUPTOR) [research: threatened] | preprofit: analysts agree | disruption: revenue +31%/yr over 3 yrs; analysts see revenue +38% next year; research 2026-10-21: Databricks is pulling ahead in the AI data-platform race (~$6.9B ARR +80% vs Snowflake ~$5.3B +34%, mid-2026, Tunguz), with ~25% of Databricks ARR from AI; Snowflake product revenue still +31% (Q2 FY27) and its AI layer (Cortex, Snowflake Intelligence) is small. Share loss, not yet shrinking. |
| 🟢 oversold | CVX | Energy | 199.53 | 30.8 | 0.7 | -5.5% | -7.7% | 36.5 | RICH -13% (HIGH) | 183.53 | +11% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Same oil-demand-peak risk as the majors (IEA peak ~2029, EVs displacing ~5.4 mb/d by 2030); slower US EV adoption pushes it out. A risk, not yet showing in demand or pricing. |
| 🟢 oversold | AAPL | Other | 340.33 | 41.9 | 9.9 | -2.9% | -1.6% | 29.2 | EXPENSIVE -29% (HIGH) | 242.68 | +4% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | HPQ | Other | 28.82 | 42.3 | 0.8 | -3.7% | -5.3% | 17.1 | FAIR +7% (HIGH) | 31.33 | +5% | AT RISK (quant STABLE) [research: threatened] | growth | disruption: research 2026-10-30: Printing (its high-margin profit pool) is in structural decline (supplies and hardware volumes falling); the AI-PC refresh helps the PC side but memory costs have roughly doubled in the bill of materials. Not yet collapsing: tank printers +42%. |
| 🟢 oversold | VLO | Energy | 332.3 | 37.2 | 3.1 | -4.0% | -13.1% | 101.1 | EXPENSIVE -42% (LOW) | 200.46 | +28% | AT RISK (quant STABLE) [research: threatened] | cyclical: PEAK-CYCLE margins (14% vs 6% normal): earnings multiples ignored; analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| 🟢 oversold | TMO | Other | 673.02 | 43.6 | 7.5 | -2.6% | -2.1% | 22.4 | RICH -16% (HIGH) | 564.5 | +10% | AT RISK | steady | disruption: revenue shrinking -0%/yr over 3 yrs |
| 🟡 dip | KO | Other | 94.74 | 46.2 | 13.0 | -1.9% | +0.7% | 36.3 | FAIR -3% (HIGH) | 91.98 | +4% | STABLE | steady |
| 🟡 dip | BLK | Other | 1098.77 | 38.2 | 26.1 | -4.5% | -3.8% | 12.9 | RICH -14% (LOW) | 933.28 | +23% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: its multiples disagree with each other; analysts disagree | disruption: revenue +11%/yr over 3 yrs; analysts see revenue +22% next year; research 2026-12-07: Leads the tokenization push (forecasts a $20T tokenized-asset market by 2030) and is digitizing private-markets processes; the risk is fee compression, not obsolescence, and AI is framed by management as a wealth-access theme it sells into. |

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

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| MRNA | 756.7 | 54.4 |  |
| REGN | 32.1 | 69.1 |  |
| MAR | 49.6 | 57.0 |  |
| DLTR | 15.0 | 56.7 |  |
| LLY | 44.6 | 50.5 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -52.6 | 35.1 | SPEC |
| ASTS | -53.7 | 34.8 | SPEC |
| UUUU | -53.4 | 35.0 | SPEC |
| NNE | -68.2 | 28.8 | SPEC |
| APLD | -42.2 | 35.3 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._