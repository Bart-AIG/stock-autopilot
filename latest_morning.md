# Strategy report - MORNING  (2026-12-02 11:48 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WMT | A+ | 12/12 | #2 | 21 EMA pullback | Other |  |  |  | 127.35 | 11.4 | 127.35 | 122.62 | 133.13 | -3.7% |
| LLY | A+ | 12/12 | #3 | 21 EMA pullback | Other |  |  |  | 1376.94 | 17.7 | 1376.94 | 1315.27 | 1443.5 | -4.5% |
| COST | A+ | 12/12 | #6 | 21 EMA pullback | Other |  |  | ⚠️ 2026-12-10 | 1077.06 | 18.3 | 1077.06 | 1044.22 | 1113.74 | -3.0% |
| ABBV | A+ | 12/12 | #9 | RSI2 dip | Other |  |  |  | 284.83 | 9.5 | 284.83 | 273.42 | 300.28 | -4.0% |
| MO | A+ | 12/12 | #10 | 21 EMA pullback | Other |  |  |  | 75.64 | 27.3 | 75.64 | 73.34 | 78.9 | -3.0% |

### How to read this (concentration & sizing)
- ⚠️ **Reports earnings inside the hold window:** COST (2026-12-10). A 1-3 week swing straddles the print, and the suggested stop cannot protect an overnight gap — a name can beat and still gap down (TPR beat EPS on 2026-08-13 and fell 16% the same day). Treat these as NO-ENTRY unless the earnings move IS the thesis.
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): KO (B 10/12), MSFT (C 2/12), CL (B 10/12), JNJ (C 6/12)

## Quality ranking — top 25 of 238 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | MAR | A+ | 12/12 | +30.8% | -0.4% | EXPENSIVE -32% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | WMT | A+ | 12/12 | +23.2% | -5.1% | EXPENSIVE -44% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | LLY | A+ | 12/12 | +21.7% | -4.6% | RICH -13% (LOW) | DISRUPTOR | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | REGN | A+ | 12/12 | +21.7% | -1.4% | RICH -13% (HIGH) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | EMR | A+ | 12/12 | +18.3% | -0.3% | EXPENSIVE -26% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | COST | A+ | 12/12 | +17.6% | -3.3% | EXPENSIVE -26% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | V | A+ | 12/12 | +17.0% | -2.7% | RICH -13% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | MA | A+ | 12/12 | +16.8% | -1.7% | FAIR +1% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | ABBV | A+ | 12/12 | +12.5% | -5.1% | EXPENSIVE -40% (HIGH) | STABLE [research: neutral] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | MO | A+ | 12/12 | +11.7% | -4.1% | RICH -14% (HIGH) | AT RISK [research: threatened] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | DLTR | A+ | 12/12 | +11.2% | -7.8% | DEEP VALUE +40% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | LIN | A+ | 12/12 | +10.6% | -4.2% | RICH -24% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | NUE | A+ | 12/12 | +9.7% | -3.2% | EXPENSIVE -35% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | MRNA | A+ | 11/12 | +57.6% | -11.3% | EXPENSIVE -50% (LOW) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | ZS | A+ | 11/12 | +47.6% | -1.0% | DEEP VALUE +30% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | DIS | A+ | 11/12 | +26.3% | 0.0% | FAIR +5% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | PG | A+ | 11/12 | +20.6% | -0.7% | FAIR -5% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | SPOT | A+ | 11/12 | +17.9% | -0.4% | FAIR +9% (MED) | INNOVATING | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | CME | A+ | 11/12 | +14.3% | -2.3% | FAIR +2% (HIGH) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | UNP | A+ | 11/12 | +7.1% | -2.6% | RICH -12% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 21 | ASND | A+ | 11/12 | +7.0% | -3.1% | N/A | DISRUPTOR [research: innovating] | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 22 | SBUX | A+ | 11/12 | +6.1% | -0.4% | EXPENSIVE -27% (HIGH) | AT RISK | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 23 | EOG | A+ | 11/12 | +5.9% | -7.8% | FAIR +10% (HIGH) | STABLE [research: neutral] | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | COP | B | 11/12 | +5.8% | -9.1% | FAIR -10% (HIGH) | STABLE [research: neutral] | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | GILD | B | 10/12 | +19.3% | -2.2% | EXPENSIVE -34% (LOW) | STABLE | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, HH/HL |

## 12-1 momentum ranking (top decile = 22 of 223)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 713.1 | 56.4 | T |
| 2 **TOP** | MUU | 496.1 | 43.6 | F |
| 3 **TOP** | SNDK | 439.3 | 39.8 | F |
| 4 **TOP** | MU | 272.5 | 48.1 | F |
| 5 **TOP** | LITE | 239.6 | 45.9 | F |
| 6 **TOP** | DELL | 142.4 | 47.9 | F |
| 7 **TOP** | WDC | 125.4 | 54.5 | F |
| 8 **TOP** | VLO | 125.0 | 46.0 | T |
| 9 **TOP** | MPC | 120.8 | 45.2 | T |
| 10 **TOP** | PSX | 102.0 | 47.1 | T |
| 11 **TOP** | TXN | 87.1 | 52.6 | T |
| 12 **TOP** | NUE | 85.0 | 61.4 | T |
| 13 **TOP** | MRVL | 82.9 | 45.2 | F |
| 14 **TOP** | AMD | 82.3 | 46.8 | T |
| 15 **TOP** | CRWD | 78.1 | 51.0 | T |
| 16 **TOP** | ADI | 76.3 | 48.2 | F |
| 17 **TOP** | AAOI | 75.8 | 40.0 | F |
| 18 **TOP** | MRK | 72.6 | 47.4 | T |
| 19 **TOP** | TGT | 70.8 | 61.0 | T |
| 20 **TOP** | COP | 65.2 | 53.3 | T |
| 21 **TOP** | LLY | 63.5 | 52.8 | T |
| 22 **TOP** | AMAT | 60.7 | 45.9 | F |
| 23  | MAR | 59.8 | 63.8 | T |
| 24  | PANW | 59.7 | 62.8 | T |
| 25  | XOM | 57.1 | 43.6 | T |
| 26  | VIAV | 57.1 | 53.9 | F |
| 27  | AMGN | 56.0 | 56.7 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.


**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | KO | Other | 93.98 | 43.7 | 4.2 | -3.0% | +1.3% | 39.1 | FAIR -2% (HIGH) | 91.98 | +5% | STABLE | steady |
| 🟢 oversold | JNJ | Other | 265.81 | 43.4 | 9.8 | -3.5% | -0.8% | 43.3 | EXPENSIVE -38% (HIGH) | 163.85 | +6% | STABLE [research: neutral] | steady | disruption: R&D 16% of revenue; research 2026-10-14: Stelara is eroding ~55-60% to biosimilars, but Tremfya (+71%) and the oncology franchise offset it; 2026 sales guide $100.3-101.3B. A patent cliff, not a technology making the business obsolete. |
| 🟢 oversold | ABBV | Other | 284.83 | 46.0 | 9.5 | -2.2% | +0.8% | 32.5 | EXPENSIVE -40% (HIGH) | 170.06 | +12% | STABLE [research: neutral] | steady | disruption: revenue flat (+2%/yr over 3 yrs); analysts see revenue +11% next year; research 2026-11-19: Humira is still eroding to biosimilars (Q3 2026 $683M, -31%), but Skyrizi ($5.78B, +23%) and Rinvoq ($2.71B, +24%) lifted immunology +16% and 2026 EPS guidance was raised to $13.95-13.99. A patent cliff AbbVie has largely replaced, not a technology making it obsolete; no new untapped market shown. |
| 🟡 dip | RBRK | AI-infra | 100.85 | 41.6 | 17.2 | -8.2% | -13.1% | 52.3 | FAIR -9% (LOW) | 92.09 | +19% | DISRUPTOR [research: innovating] | preprofit | disruption: revenue +30%/yr over 3 yrs; analysts see revenue +31% next year; research 2026-10-23: Cyber-resilience leader extending into AI-agent governance and recovery (Rubrik Agent Cloud, Bedrock/Copilot/Gemini integrations); cloud ARR +57%; rivals CrowdStrike and Palo Alto compete in AI security. |
| 🟡 dip | MRK | Other | 141.1 | 47.4 | 46.7 | -1.4% | -2.4% | 72.6 | EXPENSIVE -39% (LOW) | 86.61 | +17% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |
| 🟡 dip | DIA | Index-ETF | 509.16 | 49.1 | 92.0 | -0.3% | -1.1% | 9.2 | N/A | — | — | N/A | steady: not enough history for this industry's multiples | disruption: fewer than 4 years of revenue history |
| 🟡 dip | SPY | Index-ETF | 739.05 | 49.6 | 92.2 | +0.3% | -2.2% | 10.3 | N/A | — | — | N/A | steady: not enough history for this industry's multiples | disruption: fewer than 4 years of revenue history |
| 🟡 dip | SNOW | AI-software | 299.72 | 53.6 | 96.1 | +6.2% | -4.0% | 5.7 | UNDERVALUED +14% (LOW) | 341.13 | +47% | INNOVATING (quant DISRUPTOR) [research: threatened] | preprofit: analysts agree | disruption: revenue +31%/yr over 3 yrs; analysts see revenue +35% next year; research 2026-10-21: Databricks is pulling ahead in the AI data-platform race (~$6.9B ARR +80% vs Snowflake ~$5.3B +34%, mid-2026, Tunguz), with ~25% of Databricks ARR from AI; Snowflake product revenue still +31% (Q2 FY27) and its AI layer (Cortex, Snowflake Intelligence) is small. Share loss, not yet shrinking. |
| 🟡 dip | XOM | Energy | 162.11 | 43.6 | 92.3 | -1.3% | -4.0% | 57.1 | RICH -25% (HIGH) | 122.03 | +10% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Long-run threat from EV adoption (IEA: ~5.4 mb/d displaced by 2030, demand peak ~2029), but demand still grows this decade and the IEA cut its US EV forecast; not visible in XOM's volumes yet. |
| 🟡 dip | VRTX | Other | 519.73 | 44.6 | 21.4 | -3.6% | -1.2% | 30.0 | RICH -19% (HIGH) | 418.69 | +17% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady | disruption: revenue +10%/yr over 3 yrs; R&D 33% of revenue; research 2026-10-13: Cystic fibrosis franchise plus newer markets (non-opioid pain, gene editing); a 2025 phase-2 pain-drug failure cut the pain upside, so it gains from new therapies but has not yet proven a large new market. |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | AT RISK | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +19% next year |
| MU | yes | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +108% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| DELL | yes | EXPENSIVE -45% (MED) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +78% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | yes | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| WDC | yes | EXPENSIVE -44% (LOW) | DISRUPTOR [research: innovating] | revenue +27%/yr over 3 yrs; analysts see revenue +65% next year; research 2026-10-06: AI data-lake build-out made nearline HDDs scarce: sold out for 2026, LTAs into 2027-28, 26TB CMR/32TB UltraSMR ramp, HAMR in hyperscale qualification for 2027; flash substitution is a long-run risk but SSDs cost ~16x per TB. |
| AMD | yes | EXPENSIVE -30% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | yes | EXPENSIVE -43% (LOW) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -33% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | yes | FAIR -9% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | yes | EXPENSIVE -38% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Theme watchlists — your picks, graded (display only)
Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, B holdable, C neither); value and disruption as above. Context, not signals.

| List | Ticker | Quality | Value | Disruption |
|---|---|---|---|---|
| Drones | EH | C 0/12 #225 | DEEP VALUE +100% (LOW) | INNOVATING |
| Drones | ZENA | C 0/12 #237 | N/A | INNOVATING |
| Drones | UMAC | C 1/12 #169 | N/A | N/A |
| Drones | UAVS | C 0/12 #238 | N/A | AT RISK |
| Drones | ONDS | C 0/12 #218 | DEEP VALUE +100% (LOW) | DISRUPTOR |
| Drones | DPRO | C 0/12 #228 | UNDERVALUED +25% (LOW) | BEING DISRUPTED |
| Drones | KTOS | C 0/12 #213 | FAIR -3% (MED) | INNOVATING |
| Drones | AVAV | C 0/12 #200 | DEEP VALUE +71% (LOW) | AT RISK |
| Drones | RCAT | C 0/12 #236 | DEEP VALUE +100% (LOW) | AT RISK |
| Raw materials | RIO | C 1/12 #155 | FAIR +4% (HIGH) | STABLE |
| Raw materials | SCCO | C 1/12 #158 | EXPENSIVE -28% (HIGH) | INNOVATING (quant STABLE) [research: innovating] |
| Raw materials | BHP | C 1/12 #150 | RICH -15% (HIGH) | STABLE |
| Raw materials | CENX | C 1/12 #164 | RICH -16% (LOW) | STABLE |
| Raw materials | FCX | C 1/12 #160 | RICH -18% (MED) | STABLE |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| MAR | 31.0 | 63.8 |  |
| WMT | 11.8 | 53.7 |  |
| LLY | 31.8 | 52.8 |  |
| REGN | 18.9 | 63.3 |  |
| EMR | 23.7 | 60.0 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -49.9 | 40.2 | SPEC |
| UUUU | -46.5 | 45.6 | SPEC |
| ASTS | -27.1 | 43.7 | SPEC |
| QBTS | -53.0 | 45.6 | SPEC |
| LEU | -60.2 | 43.4 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._