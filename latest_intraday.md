# Strategy report - INTRADAY  (2026-12-16 17:06 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIS | A+ | 11/12 | #6 | RSI2 dip | Other |  |  |  | 126.39 | 3.2 | 126.39 | 120.84 | 133.17 | -4.4% |
| SPOT | A+ | 11/12 | #7 | RSI2 dip | Other |  |  |  | 612.7 | 3.0 | 612.7 | 589.06 | 648.17 | -3.9% |
| CME | A+ | 11/12 | #8 | RSI2 dip | Other |  |  |  | 310.64 | 4.0 | 310.64 | 302.69 | 322.57 | -2.6% |
| MA | A+ | 11/12 | #9 | 21 EMA pullback | Other |  |  |  | 645.4 | 34.5 | 645.4 | 624.3 | 677.06 | -3.3% |
| V | A+ | 11/12 | #10 | 21 EMA pullback | Other |  |  |  | 420.26 | 33.4 | 420.26 | 405.46 | 439.72 | -3.5% |
| LLY | A | 9/12 | #18 | RSI2 dip | Other |  |  |  | 1334.38 | 2.9 | 1334.38 | 1282.24 | 1412.59 | -3.9% |
| DG | A | 9/12 | #21 | 21 EMA pullback | Other |  |  |  | 137.4 | 45.0 | 137.4 | 131.57 | 139.56 | -4.2% |
| ABNB | A | 9/12 | #22 | 21 EMA pullback | Other |  |  |  | 182.35 | 42.8 | 182.35 | 172.26 | 189.61 | -5.5% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): MRK (C 4/12), ACN (B 6/12), MRNA (B 8/12), MAR (B 7/12), AAPL (C 6/12), CL (B 7/12), GD (B 7/12), WDAY (C 2/12), KO (B 9/12), MMM (B 8/12)

## Quality ranking — top 25 of 234 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | A+ | 12/12 | +39.3% | -3.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | AMGN | A+ | 12/12 | +32.8% | -3.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | PG | A+ | 12/12 | +27.2% | -1.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | ROKU | A+ | 12/12 | +14.9% | -1.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | DLTR | A+ | 11/12 | +36.9% | -5.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | DIS | A+ | 11/12 | +29.1% | -5.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | SPOT | A+ | 11/12 | +25.0% | -5.6% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | CME | A+ | 11/12 | +23.7% | -4.9% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | MA | A+ | 11/12 | +23.3% | -4.7% | FAIR +5% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | V | A+ | 11/12 | +22.8% | -4.4% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | ASND | A+ | 11/12 | +21.1% | -4.9% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | CSCO | A+ | 11/12 | +17.6% | -8.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 13 | ZS | A | 10/12 | +42.1% | -13.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 14 | RBLX | A | 9/12 | +54.4% | -21.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | SHOP | A | 9/12 | +39.4% | -6.6% | — | — | 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 16 | TLN | A | 9/12 | +35.9% | -15.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, U/D VOL, OBV UP, HH/HL |
| 17 | PANW | A | 9/12 | +30.0% | -3.9% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M |
| 18 | LLY | A | 9/12 | +24.8% | -7.7% | RICH -19% (LOW) | DISRUPTOR | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 19 | IBM | A | 9/12 | +22.7% | -18.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | COST | A | 9/12 | +22.7% | -8.9% | RICH -18% (HIGH) | STABLE | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | DG | A | 9/12 | +19.2% | -12.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 22 | ABNB | A | 9/12 | +19.1% | -4.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M |
| 23 | MO | A | 9/12 | +17.0% | -5.2% | RICH -12% (HIGH) | AT RISK [research: threatened] | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | ABBV | B | 9/12 | +17.0% | -5.3% | EXPENSIVE -40% (HIGH) | STABLE [research: neutral] | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | KO | B | 9/12 | +15.2% | -6.2% | FAIR -1% (HIGH) | STABLE | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 21 of 219)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 769.1 | 42.8 | T |
| 2 **TOP** | SNDK | 218.4 | 42.4 | F |
| 3 **TOP** | MU | 191.3 | 54.1 | F |
| 4 **TOP** | DELL | 139.6 | 44.1 | F |
| 5 **TOP** | LITE | 135.2 | 51.2 | F |
| 6 **TOP** | AAOI | 110.3 | 32.1 | F |
| 7 **TOP** | AMD | 104.3 | 47.0 | F |
| 8 **TOP** | VLO | 103.4 | 38.6 | T |
| 9 **TOP** | MPC | 101.1 | 32.0 | T |
| 10 **TOP** | TXN | 84.7 | 46.2 | F |
| 11 **TOP** | PSX | 83.1 | 37.0 | T |
| 12 **TOP** | TGT | 78.3 | 45.6 | T |
| 13 **TOP** | NUE | 71.0 | 41.6 | T |
| 14 **TOP** | VIAV | 70.1 | 54.3 | F |
| 15 **TOP** | MRVL | 68.1 | 48.7 | F |
| 16 **TOP** | CRWD | 66.1 | 49.3 | T |
| 17 **TOP** | ADI | 63.1 | 44.1 | F |
| 18 **TOP** | ROKU | 60.9 | 61.0 | T |
| 19 **TOP** | INTC | 56.2 | 38.7 | F |
| 20 **TOP** | MRK | 55.5 | 34.9 | T |
| 21 **TOP** | AMAT | 55.0 | 41.6 | F |
| 22  | PANW | 54.0 | 63.6 | T |
| 23  | COP | 53.8 | 27.6 | F |
| 24  | ABNB | 52.6 | 51.6 | T |
| 25  | FDX | 52.1 | 35.1 | F |
| 26  | MAR | 49.0 | 35.6 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.


**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | KO | Other | 93.3 | 40.9 | 4.2 | -2.5% | -1.3% | 39.8 | FAIR -1% (HIGH) | 91.98 | +6% | STABLE | steady |
| 🟢 oversold | GD | Other | 356.3 | 42.3 | 2.6 | -2.2% | -0.3% | 4.5 | FAIR -2% (HIGH) | 356.58 | +12% | STABLE | steady | disruption: revenue +10%/yr over 3 yrs |
| 🟢 oversold | GILD | Other | 155.28 | 31.8 | 17.4 | -8.6% | -5.6% | 34.0 | EXPENSIVE -25% (LOW) | 115.43 | +13% | STABLE | steady: business changed (margin 4% vs 40% 10-yr median): its own history is a weak yardstick | disruption: revenue flat (+3%/yr over 3 yrs); R&D 20% of revenue |
| 🟢 oversold | MRK | Other | 134.03 | 34.9 | 0.6 | -4.0% | -6.5% | 55.5 | EXPENSIVE -38% (LOW) | 84.47 | +21% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other; analysts disagree | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |
| 🟢 oversold | LLY | Other | 1332.1 | 40.9 | 2.9 | -3.8% | -1.0% | 39.6 | RICH -19% (LOW) | 1097.08 | +11% | DISRUPTOR | steady: business changed (margin 52% vs 29% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: revenue +32%/yr over 3 yrs; analysts see revenue +41% next year |
| 🟢 oversold | COST | Other | 1014.16 | 33.5 | 11.0 | -5.9% | -2.7% | 20.7 | RICH -18% (HIGH) | 826.63 | +13% | STABLE | steady |
| 🟢 oversold | CL | Other | 94.68 | 39.7 | 2.0 | -3.4% | -1.4% | 29.4 | RICH -13% (HIGH) | 82.7 | +10% | STABLE | steady |
| 🟢 oversold | AAPL | Other | 324.9 | 31.4 | 1.3 | -6.3% | -6.0% | 29.5 | EXPENSIVE -26% (HIGH) | 242.68 | +8% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | JNJ | Other | 254.0 | 34.7 | 10.3 | -4.7% | -5.0% | 44.2 | EXPENSIVE -36% (HIGH) | 163.74 | +10% | STABLE [research: neutral] | steady | disruption: R&D 16% of revenue; research 2026-10-14: Stelara is eroding ~55-60% to biosimilars, but Tremfya (+71%) and the oncology franchise offset it; 2026 sales guide $100.3-101.3B. A patent cliff, not a technology making the business obsolete. |
| 🟢 oversold | MAR | Other | 396.49 | 35.6 | 1.2 | -5.2% | -2.6% | 49.0 | EXPENSIVE -27% (HIGH) | 291.81 | -1% | STABLE | cyclical: analysts agree | disruption: revenue +20%/yr over 5 yrs; cyclical: judged on 5-yr trends |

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

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| REGN | 26.5 | 61.2 |  |
| AMGN | 42.1 | 52.0 |  |
| PG | 19.2 | 58.6 |  |
| ROKU | 45.6 | 61.0 |  |
| DLTR | 5.7 | 53.2 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -53.8 | 33.9 | SPEC |
| ASTS | -57.9 | 31.8 | SPEC |
| NNE | -65.7 | 25.6 | SPEC |
| APLD | -36.6 | 33.9 | SPEC |
| UUUU | -56.9 | 33.7 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._