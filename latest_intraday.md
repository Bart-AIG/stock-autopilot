# Strategy report - INTRADAY  (2026-12-17 16:06 UTC)

## >>> ACTION <<<

## Portfolio review — every position (take-profit / trail / hold)
_No holdings ledger yet. The trading session writes `holdings.json` on each fill (buy → add, sell → remove); once populated, every position is judged here._

## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN
Top 10% of the universe by quality grade (>= 9/12 traits, beating SPY over 3 months), pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.

| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PG | A+ | 12/12 | #3 | 21 EMA pullback | Other |  |  |  | 171.87 | 26.8 | 171.87 | 168.5 | 176.94 | -2.0% |
| DLTR | A+ | 11/12 | #6 | 21 EMA pullback | Other |  |  |  | 145.54 | 49.7 | 145.54 | 133.89 | 154.65 | -8.0% |
| DIS | A+ | 11/12 | #8 | RSI2 dip | Other |  |  |  | 126.28 | 4.5 | 126.28 | 121.61 | 133.17 | -3.7% |
| V | A+ | 11/12 | #9 | 21 EMA pullback | Other |  |  |  | 420.83 | 46.4 | 420.83 | 406.08 | 439.72 | -3.5% |
| MA | A+ | 11/12 | #10 | 21 EMA pullback | Other |  |  |  | 643.44 | 29.5 | 643.44 | 622.61 | 674.69 | -3.2% |
| CME | A+ | 11/12 | #14 | RSI2 dip | Other |  |  |  | 306.65 | 2.0 | 306.65 | 298.28 | 319.2 | -2.7% |
| LLY | A | 9/12 | #23 | RSI2 dip | Other |  |  |  | 1317.22 | 1.4 | 1317.22 | 1267.48 | 1391.84 | -3.8% |

### How to read this (concentration & sizing)
- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap 30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop (HARD RULE 5): exits are the RSI2>=70 take-profit on a green position, the GRADE EXIT (rank leaves the top 25%), and Ryan's native trail once green enough.

**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have bought these; the grade filters them out): SPOT (B 8/12), ACN (B 6/12), CL (B 7/12), KO (B 9/12), WDAY (C 2/12), GD (B 8/12), GILD (C 6/12)

## Quality ranking — top 25 of 235 (A = buyable, B = holdable)
Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business being disrupted or doing the disrupting (legends under the joint section). Display only: neither changes the grade.

| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | A+ | 12/12 | +37.5% | -3.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 2 | AMGN | A+ | 12/12 | +28.7% | -2.9% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 3 | PG | A+ | 12/12 | +23.6% | -3.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 4 | ROKU | A+ | 12/12 | +12.2% | -1.4% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 5 | MRNA | A+ | 11/12 | +83.9% | 0.0% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 6 | DLTR | A+ | 11/12 | +36.5% | -5.9% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 7 | PANW | A+ | 11/12 | +32.8% | -2.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 8 | DIS | A+ | 11/12 | +29.5% | -5.2% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 9 | V | A+ | 11/12 | +20.8% | -4.3% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 10 | MA | A+ | 11/12 | +20.3% | -5.0% | FAIR +4% (HIGH) | INNOVATING (quant STABLE) [research: innovating] | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 11 | CSCO | A+ | 11/12 | +19.8% | -4.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 12 | ASND | A+ | 11/12 | +19.8% | -4.7% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 13 | NET | A+ | 11/12 | +17.9% | -6.1% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP |
| 14 | CME | A+ | 11/12 | +17.6% | -6.1% | FAIR +6% (HIGH) | STABLE | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 15 | TMO | A+ | 11/12 | +14.3% | -2.7% | — | — | MA STACK, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 16 | ZS | A | 10/12 | +43.4% | -10.8% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 17 | UPS | A | 10/12 | +17.3% | -8.5% | — | — | MA STACK, > 50 SMA, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 18 | ABNB | A | 10/12 | +16.5% | -4.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, 12-1 MOM, RS 3M, RS 6M, HH/HL |
| 19 | RBLX | A | 9/12 | +56.3% | -17.9% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 20 | TLN | A | 9/12 | +40.6% | -10.5% | — | — | MA STACK, 21 EMA UP, > 50 SMA, 200 UP, W.EMA, RS 3M, U/D VOL, OBV UP, HH/HL |
| 21 | SHOP | A | 9/12 | +34.8% | -8.0% | — | — | 21 EMA UP, > 50 SMA, 200 UP, 52W HI, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP |
| 22 | IBM | A | 9/12 | +23.1% | -18.7% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 23 | LLY | A | 9/12 | +20.8% | -8.7% | RICH -17% (LOW) | DISRUPTOR [research: disruptor] | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 24 | DG | B | 9/12 | +20.1% | -11.0% | — | — | MA STACK, 21 EMA UP, > 50 SMA, W.EMA, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |
| 25 | COST | B | 9/12 | +20.0% | -8.8% | RICH -19% (HIGH) | STABLE [research: neutral] | MA STACK, 200 UP, 52W HI, 12-1 MOM, RS 3M, RS 6M, U/D VOL, OBV UP, HH/HL |

## 12-1 momentum ranking (top decile = 22 of 220)
Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.

| # | Ticker | mom12-1% | RSI14 | >200MA |
|---|---|---|---|---|
| 1 **TOP** | MRNA | 735.2 | 63.3 | T |
| 2 **TOP** | SNDK | 199.8 | 46.9 | F |
| 3 **TOP** | MU | 194.4 | 57.9 | T |
| 4 **TOP** | DELL | 163.5 | 50.9 | F |
| 5 **TOP** | LITE | 131.3 | 58.9 | F |
| 6 **TOP** | AMD | 109.3 | 54.6 | T |
| 7 **TOP** | AAOI | 109.1 | 39.9 | F |
| 8 **TOP** | VLO | 103.9 | 46.3 | T |
| 9 **TOP** | MPC | 101.9 | 39.9 | T |
| 10 **TOP** | TXN | 90.9 | 51.6 | T |
| 11 **TOP** | PSX | 88.0 | 43.1 | T |
| 12 **TOP** | TGT | 80.3 | 44.3 | T |
| 13 **TOP** | VIAV | 78.3 | 61.4 | F |
| 14 **TOP** | MRVL | 78.2 | 56.8 | F |
| 15 **TOP** | NUE | 69.6 | 47.8 | T |
| 16 **TOP** | ADI | 66.9 | 50.1 | F |
| 17 **TOP** | CRWD | 65.8 | 51.9 | T |
| 18 **TOP** | ROKU | 65.7 | 61.0 | T |
| 19 **TOP** | INTC | 58.9 | 46.5 | F |
| 20 **TOP** | COP | 57.2 | 35.9 | T |
| 21 **TOP** | MRK | 54.4 | 43.5 | T |
| 22 **TOP** | ABNB | 53.9 | 52.2 | T |
| 23  | AMAT | 52.7 | 47.2 | F |
| 24  | PANW | 52.4 | 64.8 | T |
| 25  | COHR | 51.6 | 62.2 | F |
| 26  | FDX | 50.1 | 45.0 | F |
| 27  | MAR | 49.4 | 35.7 | T |

## Joint long-term port — accumulate signals (oversold within an uptrend)
Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive 12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) / 🟡 dip. **Value** = the valuation grade: how far the price sits from what the name's own 10-year multiples imply (positive = undervalued by that much), with the multiples chosen for its industry. Within each signal tier, cheaper names rank first.

**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟡 dip | AMZN | Other | 257.56 | 51.8 | 86.6 | +1.1% | +0.5% | 10.7 | DEEP VALUE +100% (LOW) | 517.92 | +27% | DISRUPTOR (quant INNOVATING) [research: innovating] | steady: business changed (margin 32% vs 13% 10-yr median): its own history is a weak yardstick; far from its own history: the market has re-rated it, find out why; analysts agree | disruption: revenue +12%/yr over 3 yrs; gross margin up 6 pts (50%); research 2026-10-12: AWS grew 28% last quarter and Trainium is reported at a ~$20B annual pace with large Anthropic/OpenAI commitments; Amazon gains from the AI-compute shift rather than being displaced by it. |

**New long-term ideas you don't hold (oversold uptrends):**
| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% | Value | Fair | Analysts | Disruption | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 🟢 oversold | KO | Other | 92.79 | 38.9 | 1.6 | -2.7% | -2.0% | 39.8 | FAIR -1% (HIGH) | 91.98 | +7% | STABLE [research: neutral] | steady | disruption: research 2026-12-16: GLP-1 drugs (about 20% of US households have a user) shift demand from full-sugar to zero/diet; Coca-Cola is adapting via zero-sugar (mid-teens % of soda volume), smaller packs and Fairlife protein (new plant +30% capacity in 2026). A mix shift, not obsolescence. |
| 🟢 oversold | CME | Other | 306.48 | 42.8 | 2.0 | -2.6% | +0.2% | 11.6 | FAIR +6% (HIGH) | 325.92 | +8% | STABLE | steady |
| 🟢 oversold | GD | Other | 358.71 | 44.1 | 4.7 | -1.7% | +0.2% | 4.1 | FAIR -1% (HIGH) | 356.58 | +13% | STABLE | steady | disruption: revenue +10%/yr over 3 yrs |
| 🟢 oversold | GILD | Other | 153.84 | 30.4 | 8.8 | -9.0% | -6.6% | 37.2 | EXPENSIVE -25% (LOW) | 115.43 | +13% | INNOVATING (quant STABLE) [research: innovating] | steady: business changed (margin 4% vs 40% 10-yr median): its own history is a weak yardstick | disruption: revenue flat (+3%/yr over 3 yrs); R&D 20% of revenue; research 2026-12-16: Twice-yearly lenacapavir (Yeztugo) is expanding HIV PrEP into a long-acting market: ~90% US payer coverage, ~$800M 2026 sales guide, once-weekly oral version under FDA review, generic supply into 24 low-income countries. Risk: proposed US HIV-prevention funding cuts. |
| 🟢 oversold | LLY | Other | 1317.31 | 38.5 | 1.4 | -4.6% | -2.3% | 38.5 | RICH -17% (LOW) | 1097.08 | +14% | DISRUPTOR [research: disruptor] | steady: business changed (margin 52% vs 29% 10-yr median): its own history is a weak yardstick; its multiples disagree with each other | disruption: revenue +32%/yr over 3 yrs; analysts see revenue +41% next year; research 2026-12-16: Creating and leading the obesity-drug market: Zepbound held ~70% of new branded obesity scripts (Q4 2025), Lilly reportedly overtook Novo as market leader (Dec 2026), and oral orforglipron (Foundayo, launched Apr 2026, ~$1.6B 2026 consensus) widens it to pill users and a $50/mo Medicare pilot. |
| 🟢 oversold | COST | Other | 1015.86 | 34.3 | 25.4 | -5.4% | -2.7% | 21.6 | RICH -19% (HIGH) | 825.83 | +12% | STABLE [research: neutral] | steady | disruption: research 2026-12-16: No obsolescence threat: e-commerce +20.9% in FY26 vs 8.4% comps, renewal 92.2% US/Canada; paid-member growth slowing (4.1% in Q3) while Walmart's membership income grows faster (+17%). Competition, not disruption. |
| 🟢 oversold | CL | Other | 94.1 | 38.0 | 1.2 | -3.7% | -2.1% | 26.4 | RICH -12% (HIGH) | 82.7 | +11% | STABLE | steady |
| 🟢 oversold | AAPL | Other | 326.59 | 32.4 | 21.3 | -5.4% | -5.5% | 31.6 | EXPENSIVE -26% (HIGH) | 242.69 | +9% | STABLE [research: neutral] | growth | disruption: gross margin up 5 pts (49%); research 2026-12-03: AI-device risk is talk, not yet share loss: Needham (Laura Martin) calls Meta's Muse assistant + glasses the biggest threat to the iPhone, and Eddy Cue testified AI wearables could replace phones within ~10 years; OpenAI plans a device in 2H26. No measured iPhone share loss yet and early AI gadgets (Humane Pin, Rabbit R1) flopped; Apple lags in AI models but still owns the wallet/identity layer. |
| 🟢 oversold | MDLZ | Other | 62.43 | 33.1 | 10.8 | -5.1% | -3.9% | 20.1 | DEEP VALUE +27% (HIGH) | 79.49 | +15% | AT RISK | **VALUE TRAP?** steady: analysts agree | disruption: gross margin down 11 pts vs 5-yr median (28%) |
| 🟡 dip | COP | Energy | 126.3 | 35.9 | 68.0 | -5.5% | -9.0% | 57.2 | FAIR +0% (HIGH) | 126.45 | +24% | STABLE [research: neutral] | cyclical | disruption: commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-09: Pure upstream producer, most exposed to a post-2030 oil demand peak (IEA ~2029); demand still rising this decade, so the EV threat is not visible in its volumes yet. |

_The technical screen is the SIGNAL (oversold within an uptrend); the valuation grade says whether the price is cheap for that business, and the disruption grade says whether the business itself is under threat. Confirm each with the news/thesis (HARD RULE 7) before buying: a name can sit below its own history because its future really is worse._

_Valuation grade: DEEP VALUE >= +25% below fair | UNDERVALUED +10 to +25% | FAIR within 10% | RICH 10-25% above | EXPENSIVE > 25% above. Fair = the price at the stock's own 10-year median multiples, using the multiples that suit its industry: banks/insurers on book value, REITs on cash flow, cyclicals (energy, materials, miners, semis, autos, homebuilders) on sales and book with earnings multiples dropped at a peak or trough, growth on sales/EBITDA/FCF, everyone else on earnings/EBITDA/FCF. Confidence (HIGH/MED/LOW) drops when the margin cycle is extreme, the business has changed shape, the multiples disagree, or analysts' median target points the other way. Analysts = median 12-month target vs price. Relative to its OWN past only: when the whole market is above its history, most names read RICH._

_Disruption grade: is a changing trend or new technology making this business obsolete (AT RISK / BEING DISRUPTED), or is its innovation creating a new, untapped market (DISRUPTOR / INNOVATING)? The research note (dated, sourced) is the main judgment; the quant layer is an early warning. Quant layer: 10 years of revenue, gross margin and R&D plus analysts' next-year revenue (shrinking or fading revenue and eroding gross margin = threat; fast or accelerating growth, expanding margin and heavy R&D = innovator), plus MARKET FEAR when a stock with normal margins trades >= 40% below its own historical multiples. Cyclicals use 5-yr trends at LOW confidence; banks, insurers and REITs are judged on revenue only. A dated research note (competitors, emerging tech, new markets, with sources) moves the label one step. VALUE TRAP = cheap vs history but AT RISK or BEING DISRUPTED._

## SWING_M picks — grade context (display only, never a filter)
This month's top-10 by 12-month return, traded mechanically by the sleeve. The valuation and disruption grades are shown for context only: the tested rules have no such filter and the standing ban forbids adding one without a live Ryan turn (see grades_filter_results.md for the backtest of using them as a filter).

| Ticker | Held now | Value | Disruption | Why |
|---|---|---|---|---|
| MRNA | yes | EXPENSIVE -50% (LOW) | AT RISK | revenue -53%/yr, unwinding a one-time boom (peak 10x today's); analysts see revenue +21% next year |
| MU | no | EXPENSIVE -50% (LOW) | DISRUPTOR [research: innovating] | revenue +37%/yr over 5 yrs; analysts see revenue +109% next year; research 2026-10-12: HBM/server memory for AI lifted Micron to ~23% of DRAM revenue (TrendForce Q2 2026), near SK hynix; the gain is from the AI shift, not a new market it created. |
| DELL | no | EXPENSIVE -44% (MED) | INNOVATING (quant STABLE) [research: innovating] | analysts see revenue +79% next year; gross margin slipping 2 pts (20%); research 2026-10-26: AI server builder: record AI backlog ($43B at FY26 end, reported ~$51B later), demand ahead of supply; PC side flat to down. Gains from the AI build-out but on lower-margin pass-through hardware. |
| PANW | yes | EXPENSIVE -50% (LOW) | DISRUPTOR (quant INNOVATING) [research: innovating] | revenue +19%/yr over 3 yrs; analysts see revenue +27% next year; research 2026-10-14: Platformization plus AI security products (AI Access, AI Runtime Security, AI-SPM) position it to gain from vendor consolidation; AI-native rivals (CrowdStrike, Zscaler, Wiz) are pushing into the same space, so margin pressure is the risk, not obsolescence. |
| WDC | no | EXPENSIVE -47% (LOW) | DISRUPTOR [research: innovating] | revenue +27%/yr over 3 yrs; analysts see revenue +65% next year; research 2026-10-06: AI data-lake build-out made nearline HDDs scarce: sold out for 2026, LTAs into 2027-28, 26TB CMR/32TB UltraSMR ramp, HAMR in hyperscale qualification for 2027; flash substitution is a long-run risk but SSDs cost ~16x per TB. |
| AMD | no | EXPENSIVE -31% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 5 yrs; analysts see revenue +51% next year; research 2026-10-26: Gains from the AI-compute shift: OpenAI 6 GW MI450 deal (first 1 GW from 2H26) plus Meta as a customer, Helios rack-scale systems, and continued CPU share gains from Intel. Still a distant No. 2 to Nvidia in accelerators. |
| VLO | yes | EXPENSIVE -41% (LOW) | AT RISK (quant STABLE) [research: threatened] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-10-28: Refining margins very strong in 2026 (Q2 refining op income $4.5B vs $1.3B; $23.62/bbl), and Diamond Green Diesel renewable diesel/SAF swung to $717M profit. Long-run EV adoption erodes gasoline demand; not visible in current numbers. Oil sector is de-emphasized for new entries per Ryan's steer. |
| MPC | yes | EXPENSIVE -29% (LOW) | STABLE [research: neutral] | commodity producer: revenue and margins follow the commodity price, not competitors; research 2026-11-05: Refiner in an 'enhanced mid-cycle' through 2027 (R&M EBITDA $6.7B in Q2 2026); EV adoption is a long-run fuel-demand risk not yet visible; renewable diesel depends on credits. |
| TGT | no | FAIR -4% (HIGH) | AT RISK | revenue shrinking -1%/yr over 3 yrs |
| CRWD | no | EXPENSIVE -40% (LOW) | DISRUPTOR [research: innovating] | revenue +29%/yr over 3 yrs; analysts see revenue +26% next year; research 2026-10-21: Endpoint security leader adding AI-agent security; Microsoft Defender/Security Copilot bundling is the standing competitive threat (CEO: 'Microsoft is always going to be a competitor'), not obsolescence. Evidence on new-market creation is thin. |

## Options candidates (sleeve: options — single-leg LONG)
Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain (21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; only a combined A/A+ may enter.

**Calls (bullish — strong uptrend > 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| REGN | 28.3 | 61.6 |  |
| AMGN | 40.2 | 53.1 |  |
| PG | 18.3 | 51.1 |  |
| ROKU | 45.6 | 61.0 |  |
| MRNA | 591.9 | 63.3 |  |

**Puts (bearish — downtrend < 200MA):**
| Ticker | mom12-1% | RSI14 | Spec |
|---|---|---|---|
| IREN | -56.8 | 42.4 | SPEC |
| APLD | -41.3 | 42.1 | SPEC |
| FCEL | -2.6 | 40.5 | SPEC |
| ASTS | -59.6 | 42.0 | SPEC |
| NNE | -67.5 | 31.0 | SPEC |

---
_Read-only. No positions checked, no trades placed. Bring this into a session to act with live quotes and per-order approval._