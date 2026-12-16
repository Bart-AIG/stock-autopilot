# Strategy report - INTRADAY  (2026-12-16 21:36 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AMGN | A+ | 12/12 | #2 | 21 EMA pullback | Other |  |  |  | 466.91 | 37.3 | 466.91 | 443.28 | 485.35 | -5.1% |
| DIS | A+ | 11/12 | #7 | RSI2 dip | Other |  |  |  | 126.23 | 3.1 | 126.23 | 120.65 | 133.17 | -4.4% |
| SPOT | A+ | 11/12 | #8 | RSI2 dip | Other |  |  |  | 612.5 | 3.0 | 612.5 | 588.86 | 647.96 | -3.9% |
| MA | A+ | 11/12 | #9 | 21 EMA pullback | Other |  |  |  | 642.64 | 21.2 | 642.64 | 621.8 | 673.9 | -3.2% |
| V | A+ | 11/12 | #10 | 21 EMA pullback | Other |  |  |  | 418.96 | 23.5 | 418.96 | 404.27 | 439.72 | -3.5% |
| CME | A+ | 11/12 | #11 | RSI2 dip | Other |  |  |  | 307.04 | 2.2 | 307.04 | 298.64 | 319.64 | -2.7% |
| ASND | A+ | 11/12 | #12 | 21 EMA pullback | Other |  |  |  | 266.07 | 46.5 | 266.07 | 250.97 | 281.35 | -5.7% |
| LLY | A | 9/12 | #20 | RSI2 dip | Other |  |  |  | 1326.61 | 2.3 | 1326.61 | 1274.19 | 1405.24 | -4.0% |
| COST | A | 9/12 | #21 | RSI2 dip | Other |  |  |  | 1013.51 | 8.5 | 1013.51 | 989.16 | 1077.76 | -2.4% |
| DG | A | 9/12 | #23 | 21 EMA pullback | Other |  |  |  | 137.27 | 41.1 | 137.27 | 131.44 | 139.56 | -4.2% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): MRK (C 3/12), ACN (B 6/12), MAR (B 7/12), CL (B 7/12), AAPL (B 6/12), KO (B 9/12), WDAY (C 2/12), GD (B 9/12), JNJ (C 5/12)

## Quality ranking — top 25 of 234 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | A+ | 12/12 | +38.2% | -3.6% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | AMGN | A+ | 12/12 | +31.7% | -3.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | PG | A+ | 12/12 | +25.8% | -2.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | ROKU | A+ | 12/12 | +14.4% | -1.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | DLTR | A+ | 11/12 | +37.0% | -5.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | PANW | A+ | 11/12 | +30.1% | -3.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 7 | DIS | A+ | 11/12 | +28.5% | -5.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 8 | SPOT | A+ | 11/12 | +24.5% | -5.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | MA | A+ | 11/12 | +22.3% | -5.1% | FAIR +5% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | V | A+ | 11/12 | +22.0% | -4.7% | RICH -11% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | CME | A+ | 11/12 | +21.9% | -5.9% | FAIR +4% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 12 | ASND | A+ | 11/12 | +20.0% | -5.4% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | CSCO | A+ | 11/12 | +17.7% | -7.6% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 14 | ZS | A | 10/12 | +41.5% | -13.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | TMO | A | 10/12 | +14.8% | -3.2% | — | — | > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | RBLX | A | 9/12 | +54.9% | -20.6% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | MRNA | A | 9/12 | +48.4% | -17.9% | EXPENSIVE -50% (LOW) | AT RISK | MA STACK, 200 UP, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | SHOP | A | 9/12 | +39.6% | -6.1% | — | — | 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 19 | TLN | A | 9/12 | +36.7% | -14.3% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, U/D VOL, OBV UP, HH/HL |
| 20 | LLY | A | 9/12 | +24.2% | -7.8% | RICH -19% (LOW) | DISRUPTOR [research: disruptor] | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 21 | COST | A | 9/12 | +22.1% | -9.0% | RICH -18% (HIGH) | STABLE [research: neutral] | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 22 | IBM | A | 9/12 | +21.3% | -18.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | DG | A | 9/12 | +18.6% | -12.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | ABNB | B | 9/12 | +18.5% | -4.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M |
| 25 | DHR | B | 9/12 | +17.5% | -4.5% | — | — | > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 21 of 219)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 769.1 | 45.1 | T |
| 2 **TOP** | SNDK | 218.4 | 44.6 | F |
| 3 **TOP** | MU | 191.3 | 55.7 | T |
| 4 **TOP** | DELL | 139.6 | 45.3 | F |
| 5 **TOP** | LITE | 135.2 | 53.7 | F |
| 6 **TOP** | AAOI | 110.3 | 34.8 | F |
| 7 **TOP** | AMD | 104.3 | 49.6 | T |
| 8 **TOP** | VLO | 103.4 | 39.8 | T |
| 9 **TOP** | MPC | 101.1 | 33.6 | T |
| 10 **TOP** | TXN | 84.7 | 47.2 | T |
| 11 **TOP** | PSX | 83.1 | 37.9 | T |
| 12 **TOP** | TGT | 78.3 | 44.6 | T |
| 13 **TOP** | NUE | 71.0 | 41.5 | T |
| 14 **TOP** | VIAV | 70.1 | 55.3 | F |
| 15 **TOP** | MRVL | 68.1 | 50.8 | F |
| 16 **TOP** | CRWD | 66.1 | 49.1 | T |
| 17 **TOP** | ADI | 63.1 | 45.3 | F |
| 18 **TOP** | ROKU | 60.9 | 61.0 | T |
| 19 **TOP** | INTC | 56.2 | 41.2 | F |
| 20 **TOP** | MRK | 55.5 | 35.2 | T |
| 21 **TOP** | AMAT | 55.0 | 42.5 | F |
| 22  | PANW | 54.0 | 64.0 | T |
| 23  | COP | 53.8 | 29.1 | F |
| 24  | ABNB | 52.6 | 51.5 | T |
| 25  | FDX | 52.1 | 35.4 | F |
| 26  | MAR | 49.0 | 35.3 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | AMZN | Other | 250.29 | 45.1 | 20.6 | -1.9% | -2.4% | 9.8 | DEEP VALUE +100% (LOW) | 501.74 | +31% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: business changed (margin 32% vs 13% 10-yr median): its own history is a weak yardstick; far from its own history: the market has re-rated it, find out why; analysts agree | disruption: revenue +12%/yr over 3 yrs; gross margin up 6 pts (50%); research 2026-10-12: AWS grew 28% last quarter and Trainium is reported at a ~$20B annual pace with large Anthropic/OpenAI commitments; Amazon gains from the AI-compute shift rather than being displaced by it. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | KO | Other | 93.14 | 40.3 | 3.1 | -2.6% | -1.5% | 39.8 | FAIR -1% (HIGH) | 91.98 | +6% | STABLE [research: neutral] | steady | disruption: research 2026-12-16: GLP-1 drugs (about 20% of US households have a user) shift demand from full-sugar to zero/diet; Coca-Cola is adapting via zero-sugar (mid-teens % of soda volume), smaller packs and Fairlife protein (new plant +30% capacity in 2026). A mix shift, not obsolescence. |
| 🟢 oversold | CME | Other | 307.04 | 43.4 | 2.2 | -2.4% | +0.6% | 12.0 | FAIR +4% (HIGH) | 325.92 | +5% | STABLE | steady |
| 🟢 oversold | GD | Other | 358.98 | 44.3 | 3.2 | -1.5% | +0.5% | 4.5 | FAIR -2% (HIGH) | 356.58 | +12% | STABLE | steady | disruption: revenue +10%/yr over 3 yrs |
| 🟢 oversold | GILD | Other | 155.24 | 31.8 | 14.6 | -8.6% | -5.7% | 34.0 | EXPENSIVE -25% (LOW) | 115.43 | +13% | INNOVATING (quant STABLE) [research: innovating] | steady: business changed (margin 4% vs 40% 10-yr median): its own history is a weak yardstick | disruption: revenue flat (+3%/yr over 3 yrs); R&D 20% of revenue; research 2026-12-16: Twice-yearly lenacapavir (Yeztugo) is expanding HIV PrEP into a long-acting market: ~90% US payer coverage, ~$800M 2026 sales guide, once-weekly oral version under FDA review, generic supply into 24 low-income countries. Risk: proposed US HIV-prevention funding cuts. |
| 🟢 oversold | MRK | Other | 134.27 | 35.2 | 0.6 | -3.9% | -6.3% | 55.5 | EXPENSIVE -38% (LOW) | 84.47 | +21% | STABLE [research: neutral] | steady: business changed (margin 18% vs 35% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other; analysts disagree | disruption: R&D 19% of revenue; research 2026-11-17: Main risk is a patent cliff, not a new technology: Keytruda (~$31.7B, about half of sales) loses exclusivity 2028-29; Merck is moving patients to subcutaneous Keytruda Qlex and building Winrevair (PAH, ~2x y/y) and Capvaxive as offsets. No product creating a large untapped market yet. |
| 🟢 oversold | LLY | Other | 1331.11 | 40.8 | 2.3 | -3.8% | -1.0% | 39.6 | RICH -19% (LOW) | 1097.08 | +11% | DISRUPTOR [research: disruptor] | steady: business changed (margin 52% vs 29% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: revenue +32%/yr over 3 yrs; analysts see revenue +41% next year; research 2026-12-16: Creating and leading the obesity-drug market: Zepbound held ~70% of new branded obesity scripts (Q4 2025), Lilly reportedly overtook Novo as market leader (Dec 2026), and oral orforglipron (Foundayo, launched Apr 2026, ~$1.6B 2026 consensus) widens it to pill users and a $50/mo Medicare pilot. |
| 🟢 oversold | COST | Other | 1013.51 | 33.2 | 8.5 | -6.0% | -2.8% | 20.7 | RICH -18% (HIGH) | 826.63 | +13% | STABLE [research: neutral] | steady | disruption: research 2026-12-16: No obsolescence threat: e-commerce +20.9% in FY26 vs 8.4% comps, renewal 92.2% US/Canada; paid-member growth slowing (4.1% in Q3) while Walmart's membership income grows faster (+17%). Competition, not disruption. |
| 🟢 oversold | CL | Other | 94.25 | 38.5 | 1.5 | -3.8% | -1.8% | 29.4 | RICH -13% (HIGH) | 82.7 | +10% | STABLE | steady |
| 🟢 oversold | AAPL | Other | 326.57 | 32.4 | 1.6 | -5.8% | -5.5% | 29.5 | EXPENSIVE -26% (HIGH) | 242.68 | +8% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | JNJ | Other | 253.5 | 34.3 | 8.5 | -4.9% | -5.2% | 44.2 | EXPENSIVE -36% (HIGH) | 163.74 | +10% | STABLE [research: neutral] | steady | disruption: R&D 16% of revenue; research 2026-10-14: Stelara is eroding ~55-60% to biosimilars, but Tremfya (+71%) and the oncology franchise offset it; 2026 sales guide $100.3-101.3B. A patent cliff, not a technology making the business obsolete. |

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
| TGT | no | FAIR -2% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | no | EXPENSIVE -38% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| REGN | 26.5 | 60.5 |  |
| AMGN | 42.1 | 50.5 |  |
| PG | 19.2 | 55.5 |  |
| ROKU | 45.6 | 61.0 |  |
| DLTR | 5.7 | 53.9 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -53.8 | 36.3 | SPEC |
| ASTS | -57.9 | 33.1 | SPEC |
| NNE | -65.7 | 25.8 | SPEC |
| APLD | -36.6 | 37.2 | SPEC |
| UUUU | -56.9 | 34.5 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._