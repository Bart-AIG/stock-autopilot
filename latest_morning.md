# Strategy report - MORNING  (2026-12-01 15:10 UTC)

## >>> ACTION <<<

## 📅 MONTHLY REBALANCE DUE (first trading day of the month)
Run the monthly portfolio review alongside today's signals:
- **Momentum rotate:** re-rank the 12-1 top decile (below); exit held momentum names that dropped out of the decile or broke the 200-day MA; weigh the better-play list.
- **Concentration check:** trim any position over the per-name cap (30% of account value) or the speculative sleeve over ~25%; confirm the operational reserve.
- **Cull the laggards:** this is the moment to sell underwater names whose thesis has weakened — they carry no price stop, so the monthly review is their exit gate.

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WMT | A+ | 12/12 | #4 | 21 EMA pullback | Other |  |  |  | 128.23 | 13.9 | 128.23 | 123.6 | 133.13 | -3.6% |
| COST | A+ | 12/12 | #7 | 21 EMA pullback | Other |  |  | ⚠️ 2026-12-10 | 1074.23 | 15.5 | 1074.23 | 1041.32 | 1113.74 | -3.1% |
| ABBV | A+ | 12/12 | #9 | 21 EMA pullback | Other |  |  |  | 288.75 | 17.0 | 288.75 | 277.64 | 300.28 | -3.8% |
| MDLZ | A+ | 12/12 | #12 | 21 EMA pullback | Other |  |  |  | 66.68 | 18.2 | 66.68 | 64.68 | 67.81 | -3.0% |
| KO | A+ | 12/12 | #13 | RSI2 dip | Other |  |  |  | 94.96 | 6.4 | 94.96 | 92.52 | 98.62 | -2.6% |
| LIN | A+ | 12/12 | #14 | 21 EMA pullback | Other |  |  |  | 522.41 | 27.0 | 522.41 | 505.36 | 532.61 | -3.3% |

### How to read this (concentration & sizing)
- ⚠️ **Reports earnings inside the hold window:** COST (2026-12-10). A 1-3 week swing straddles the print, and the suggested stop cannot protect an overnight gap — a name can beat and still gap down (TPR beat EPS on 2026-08-13 and fell 16% the same day). Treat these as NO-ENTRY unless the earnings move IS the thesis.
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

## Quality ranking — top 25 of 238 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | MRNA | A+ | 12/12 | +61.8% | -9.0% | EXPENSIVE -50% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | MAR | A+ | 12/12 | +29.5% | -1.6% | EXPENSIVE -31% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | LLY | A+ | 12/12 | +24.9% | -2.2% | RICH -15% (LOW) | DISRUPTOR | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | WMT | A+ | 12/12 | +24.2% | -4.4% | EXPENSIVE -45% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | REGN | A+ | 12/12 | +22.6% | -0.8% | RICH -14% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | V | A+ | 12/12 | +17.8% | -2.2% | RICH -13% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | COST | A+ | 12/12 | +17.5% | -3.5% | EXPENSIVE -26% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | MA | A+ | 12/12 | +17.3% | -1.4% | FAIR +0% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | ABBV | A+ | 12/12 | +14.2% | -3.8% | EXPENSIVE -41% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | DLTR | A+ | 12/12 | +12.9% | -6.6% | DEEP VALUE +38% (LOW) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | MO | A+ | 12/12 | +12.9% | -3.3% | RICH -15% (HIGH) | AT RISK [research: threatened] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | MDLZ | A+ | 12/12 | +11.4% | -1.7% | UNDERVALUED +19% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | KO | A+ | 12/12 | +11.1% | -4.5% | FAIR -3% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | LIN | A+ | 12/12 | +10.5% | -4.4% | RICH -24% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | NUE | A+ | 12/12 | +7.1% | -5.7% | EXPENSIVE -33% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | ZS | A+ | 11/12 | +49.8% | 0.0% | DEEP VALUE +30% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | DIS | A+ | 11/12 | +24.3% | 0.0% | FAIR +7% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | ULTA | A+ | 11/12 | +22.0% | -8.3% | FAIR -4% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | PG | A+ | 11/12 | +20.7% | -0.8% | FAIR -5% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | TMO | A+ | 11/12 | +18.0% | -4.4% | RICH -18% (HIGH) | AT RISK | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | SPOT | A+ | 11/12 | +17.5% | -0.9% | FAIR +8% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 22 | DHR | A+ | 11/12 | +14.4% | -4.9% | FAIR -9% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | CME | A+ | 11/12 | +13.7% | -3.0% | FAIR +3% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | ASND | B | 11/12 | +9.0% | -1.5% | N/A | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 25 | EOG | B | 11/12 | +6.8% | -7.2% | UNDERVALUED +11% (HIGH) | STABLE [research: neutral] | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 22 of 223)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 716.3 | 58.8 | T |
| 2 **TOP** | SNDK | 477.3 | 37.4 | F |
| 3 **TOP** | LITE | 317.1 | 45.8 | F |
| 4 **TOP** | MU | 295.4 | 46.3 | F |
| 5 **TOP** | DELL | 161.9 | 45.5 | F |
| 6 **TOP** | WDC | 143.7 | 52.2 | F |
| 7 **TOP** | VLO | 135.7 | 45.0 | T |
| 8 **TOP** | MPC | 128.2 | 47.0 | T |
| 9 **TOP** | MRVL | 109.5 | 44.7 | F |
| 10 **TOP** | PSX | 107.7 | 46.4 | T |
| 11 **TOP** | AMD | 97.1 | 44.6 | T |
| 12 **TOP** | AAOI | 94.2 | 41.3 | F |
| 13 **TOP** | ILMN | 91.0 | 47.4 | T |
| 14 **TOP** | TXN | 86.3 | 51.7 | T |
| 15 **TOP** | CRWD | 84.5 | 52.3 | T |
| 16 **TOP** | NUE | 82.5 | 56.6 | T |
| 17 **TOP** | ADI | 78.2 | 45.7 | F |
| 18 **TOP** | MRK | 73.9 | 53.2 | T |
| 19 **TOP** | COP | 73.3 | 54.0 | T |
| 20 **TOP** | VIAV | 69.0 | 50.7 | F |
| 21 **TOP** | AMAT | 67.3 | 44.7 | F |
| 22 **TOP** | TGT | 66.5 | 56.9 | T |
| 23  | PANW | 66.1 | 62.9 | T |
| 24  | RBRK | 64.9 | 42.2 | T |
| 25  | INTC | 64.4 | 44.1 | F |
| 26  | LLY | 64.3 | 59.4 | T |
| 27  | XOM | 63.7 | 44.7 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.


**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | MSFT | Other | 481.33 | 36.1 | 11.0 | -6.0% | -7.2% | 0.8 | FAIR -9% (MED) | 444.23 | +29% | INNOVATING (quant STABLE) [research: innovating] | growth: its multiples disagree with each other | disruption: revenue +16%/yr over 3 yrs; research 2026-11-17: AI is a demand driver, not a substitute: Azure +43% in FY26 Q4 and past $100B/yr, M365 Copilot at 30M paid seats; the risk is value shifting from per-seat Copilot to consumption and rival agent tools (Salesforce Agentforce, ServiceNow), plus margin pressure from >$50B capex. |
| 🟡 dip | USB | Other | 58.71 | 48.3 | 51.5 | -1.0% | -0.1% | 27.4 | FAIR +5% (HIGH) | 61.64 | +16% | STABLE [research: neutral] | bank | disruption: research 2026-10-21: Large regional bank; fintech competition in payments is a noted risk, and it is responding with a USBDC stablecoin pilot on Stellar (first live cross-border transfer Sept 2026) and stablecoin-reserve custody for Anchorage. No visible obsolescence; not creating a new market. |
| 🟡 dip | RBRK | AI-infra | 101.89 | 42.2 | 18.2 | -7.3% | -12.2% | 64.9 | RICH -21% (LOW) | 92.09 | +1% | DISRUPTOR [research: innovating] | preprofit | disruption: revenue +30%/yr over 3 yrs; analysts see revenue +28% next year; research 2026-10-23: Cyber-resilience leader extending into AI-agent governance and recovery (Rubrik Agent Cloud, Bedrock/Copilot/Gemini integrations); cloud ARR +57%; rivals CrowdStrike and Palo Alto compete in AI security. |
| 🟡 dip | AMD | Semis | 448.75 | 44.6 | 85.5 | -6.0% | -16.9% | 97.1 | EXPENSIVE -29% (LOW) | 315.81 | +46% | DISRUPTOR [research: innovating] | cyclical: PEAK-CYCLE margins (25% vs 18% normal): earnings multiples ignored; its multiples disagree with each other; analysts disagree | disruption: revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| 🟡 dip | PSX | Energy | 250.04 | 46.4 | 95.9 | -0.1% | -5.6% | 107.7 | EXPENSIVE -26% (LOW) | 182.77 | +22% | STABLE [research: neutral] | cyclical: PEAK-CYCLE margins (12% vs 6% normal): earnings multiples ignored; analysts disagree | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-06: Refiner + midstream; refining margins held up by tight supply (96% utilization Q2 2026) and midstream EBITDA targeted at $4.5B run rate by 2027. EV-driven gasoline decline is a long-run risk not yet visible in demand or results. |
| 🟡 dip | DIA | Index-ETF | 508.5 | 48.6 | 90.6 | -0.4% | -1.2% | 8.7 | N/A | — | — | N/A | steady: not enough history for this industry's multiples | disruption: fewer than 4 years of revenue history |
| 🟡 dip | SPY | Index-ETF | 737.53 | 49.0 | 91.3 | +0.2% | -2.4% | 10.8 | N/A | — | — | N/A | steady: not enough history for this industry's multiples | disruption: fewer than 4 years of revenue history |
| 🟡 dip | CRWD | AI-software | 235.68 | 52.3 | 91.6 | +4.1% | -3.5% | 84.5 | EXPENSIVE -39% (LOW) | 144.38 | +6% | DISRUPTOR [research: innovating] | preprofit | disruption: revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |
| 🟡 dip | SNOW | AI-software | 298.39 | 53.1 | 95.8 | +5.8% | -4.5% | 11.4 | UNDERVALUED +17% (LOW) | 341.13 | +51% | INNOVATING (quant DISRUPTOR) [research: threatened] | preprofit: analysts agree | disruption: revenue +31%/yr over 3 yrs; analysts see revenue +35% next year; research 2026-10-21: Databricks is pulling ahead in the AI data-platform race (~$6.9B ARR +80% vs Snowflake ~$5.3B +34%, mid-2026, Tunguz), with ~25% of Databricks ARR from AI; Snowflake product revenue still +31% (Q2 FY27) and its AI layer (Cortex, Snowflake Intelligence) is small. Share loss, not yet shrinking. |
| 🟡 dip | MRK | Other | 144.84 | 53.2 | 94.4 | +1.1% | +0.1% | 73.9 | EXPENSIVE -39% (LOW) | 87.0 | +16% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | AT RISK | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +19% next year |
| MU | yes | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +108% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| DELL | yes | EXPENSIVE -44% (MED) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +78% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | no | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| WDC | yes | EXPENSIVE -42% (LOW) | DISRUPTOR [research: innovating] | revenue +27%/yr over 3 yrs; analysts see revenue +65% next year; research 2026-10-06: AI data-lake build-out made nearline HDDs scarce: sold out for 2026, LTAs into 2027-28, 26TB CMR/32TB UltraSMR ramp, HAMR in hyperscale qualification for 2027; flash substitution is a long-run risk but SSDs cost ~16x per TB. |
| AMD | no | EXPENSIVE -29% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | yes | EXPENSIVE -41% (LOW) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -32% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | no | FAIR -8% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | no | EXPENSIVE -39% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Theme watchlists — your picks, graded (display only)
Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, B holdable, C neither); value and disruption as above. Context, not signals.

| List | Ticker | Quality | Value | Disruption |
|---|---|---|---|---|
| Drones | EH | C 0/12 #223 | DEEP VALUE +100% (LOW) | INNOVATING |
| Drones | ZENA | C 0/12 #237 | N/A | INNOVATING |
| Drones | UMAC | C 1/12 #167 | N/A | N/A |
| Drones | UAVS | C 0/12 #238 | N/A | AT RISK |
| Drones | ONDS | C 0/12 #219 | DEEP VALUE +100% (LOW) | DISRUPTOR |
| Drones | DPRO | C 0/12 #227 | UNDERVALUED +22% (LOW) | BEING DISRUPTED |
| Drones | KTOS | C 0/12 #211 | FAIR -3% (MED) | INNOVATING |
| Drones | AVAV | C 0/12 #201 | DEEP VALUE +71% (LOW) | AT RISK |
| Drones | RCAT | C 0/12 #236 | DEEP VALUE +100% (LOW) | AT RISK |
| Raw materials | RIO | C 1/12 #151 | FAIR +5% (HIGH) | STABLE |
| Raw materials | SCCO | C 1/12 #155 | EXPENSIVE -27% (HIGH) | INNOVATING (quant STABLE) [research: innovating] |
| Raw materials | BHP | C 1/12 #148 | RICH -15% (HIGH) | STABLE |
| Raw materials | CENX | C 1/12 #161 | RICH -16% (LOW) | STABLE |
| Raw materials | FCX | C 1/12 #158 | RICH -17% (MED) | STABLE |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| MRNA | 753.4 | 58.8 |  |
| MAR | 31.0 | 60.6 |  |
| LLY | 31.8 | 59.4 |  |
| WMT | 11.8 | 56.0 |  |
| REGN | 18.9 | 64.2 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| UUUU | -46.5 | 43.8 | SPEC |
| IREN | -49.9 | 41.8 | SPEC |
| QBTS | -53.0 | 44.3 | SPEC |
| ASTS | -27.1 | 44.4 | SPEC |
| LEU | -60.2 | 42.8 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._