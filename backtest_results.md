# Process backtest — run 2026-12-24 03:24Z

Data sources (daily): {'historical-price-eod/dividend-adjusted': 251, 'historical-price-eod/light': 12, 'none': 22}. Names with history: 263.

## Part A — A1 FULL scan universe (today's list: survivorship-biased): 207 names, 2019-01-02 → 2026-12-23

| Strategy | CAGR | vs SPY | vs QQQ | 2019-22 CAGR | 2023-26 CAGR | Max DD | Sharpe | Invested | Trades | Win % | Payoff | Hold (d) | Top-5 names' share of profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **SPY buy & hold** | 16.2% | | | 13.1% | 19.5% | -33.7% | 0.87 | 100% | | | | | |
| **QQQ buy & hold** | 21.1% | | | 15.3% | 27.5% | -35.1% | 0.91 | 100% | | | | | |
| GRADE_HOLD_any_lag1 | 58.0% | +41.8% | +36.9% | 46.8% | 70.5% | -57.3% | 1.14 | 92% | 241 | 48% | 2.70 | 29 | 70% of 109 names |
| GRADE_HOLD_any | 53.2% | +37.0% | +32.1% | 43.8% | 63.6% | -58.8% | 1.07 | 92% | 244 | 45% | 3.08 | 29 | 79% of 108 names |
| GRADE_HOLD_any_cost25bp | 49.2% | +33.1% | +28.1% | 40.4% | 58.9% | -59.3% | 1.02 | 92% | 243 | 44% | 2.97 | 29 | 81% of 108 names |
| ROTATE_MONTHLY_lag1 | 46.9% | +30.7% | +25.8% | 28.8% | 68.3% | -50.9% | 1.00 | 90% | 107 | 54% | 2.97 | 63 | 82% of 75 names |
| ROTATE_MONTHLY_QQQcore_lag1 | 46.2% | +30.1% | +25.1% | 29.3% | 66.2% | -51.1% | 0.97 | 99% | 107 | 54% | 2.83 | 63 | 91% of 76 names |
| ROTATE_MONTHLY_8 | 42.9% | +26.8% | +21.8% | 32.8% | 54.5% | -46.9% | 1.07 | 86% | 201 | 52% | 3.30 | 63 | 70% of 116 names |
| ROTATE_MONTHLY_QQQcore | 40.9% | +24.8% | +19.8% | 34.4% | 47.9% | -52.8% | 0.91 | 99% | 111 | 57% | 2.16 | 62 | 92% of 79 names |
| ROTATE_MONTHLY | 38.8% | +22.6% | +17.7% | 33.2% | 44.6% | -52.8% | 0.88 | 91% | 112 | 57% | 2.13 | 62 | 89% of 80 names |
| ROTATE_MONTHLY_cost25bp | 36.8% | +20.7% | +15.8% | 31.5% | 42.5% | -53.2% | 0.86 | 91% | 112 | 56% | 2.13 | 62 | 91% of 80 names |
| GRADE_HOLD_lag1 | 28.2% | +12.1% | +7.1% | 27.0% | 29.6% | -32.5% | 0.98 | 91% | 322 | 47% | 2.47 | 22 | 78% of 147 names |
| LEADER_lag1 | 27.9% | +11.7% | +6.8% | 32.9% | 23.4% | -45.5% | 1.02 | 92% | 408 | 44% | 2.51 | 18 | 69% of 152 names |
| GRADE_HOLD | 23.8% | +7.6% | +2.7% | 20.9% | 26.8% | -34.0% | 0.87 | 90% | 301 | 40% | 3.04 | 23 | 85% of 147 names |
| LEADER_nocut | 23.0% | +6.8% | +1.9% | 30.9% | 16.0% | -31.9% | 0.87 | 92% | 334 | 40% | 2.81 | 22 | 92% of 148 names |
| LEADER_QQQcore | 22.7% | +6.6% | +1.6% | 26.5% | 19.5% | -38.4% | 0.85 | 99% | 385 | 36% | 3.10 | 18 | 62% of 148 names |
| CURRENT_QQQcore | 22.5% | +6.3% | +1.4% | 22.9% | 22.1% | -32.5% | 0.91 | 99% | 1318 | 69% | 0.59 | 4 | 55% of 179 names |
| LEADER | 21.8% | +5.6% | +0.7% | 24.5% | 19.6% | -38.0% | 0.85 | 92% | 388 | 36% | 3.13 | 18 | 59% of 152 names |
| CURRENT_lag1 | 21.0% | +4.9% | -0.1% | 25.2% | 17.1% | -20.8% | 1.16 | 50% | 1257 | 63% | 0.88 | 4 | 38% of 179 names |
| CURRENT_2pct | 21.0% | +4.8% | -0.1% | 18.2% | 24.0% | -27.5% | 0.95 | 63% | 1318 | 69% | 0.59 | 4 | 57% of 179 names |
| OLD_CONNORS | 19.9% | +3.8% | -1.2% | 18.3% | 21.4% | -39.9% | 0.77 | 88% | 1132 | 78% | 0.37 | 6 | 47% of 196 names |
| CURRENT | 16.1% | -0.0% | -5.0% | 14.1% | 18.3% | -21.6% | 0.95 | 48% | 1318 | 69% | 0.59 | 4 | 50% of 179 names |

**Biggest contributors (realized P&L by name, per $100k start):**

- CURRENT: LASR $40,506, KLAC $21,284, PLTR $20,581, RKLB $16,319, GS $15,486
- CURRENT_2pct: LASR $74,324, KLAC $36,457, PLTR $34,895, GS $29,382, RKLB $29,002
- CURRENT_QQQcore: LASR $87,284, KLAC $43,033, PLTR $40,383, GS $34,113, RKLB $32,650
- LEADER: LASR $51,330, AMAT $48,180, PLTR $39,556, CAT $36,011, MRNA $34,497
- LEADER_QQQcore: LASR $57,613, AMAT $53,713, PLTR $44,573, CAT $40,361, GOOGL $36,932
- LEADER_nocut: AMAT $122,004, PLTR $111,541, LASR $61,050, GOOGL $43,136, PDD $38,104
- GRADE_HOLD: AMAT $94,898, PLTR $83,449, SMCI $66,219, LASR $66,117, NVDA $55,716
- GRADE_HOLD_any: LITE $709,737, AAOI $505,839, LASR $371,475, ONDS $327,836, RKLB $265,881
- ROTATE_MONTHLY: LITE $454,719, RGTI $239,480, RKLB $165,205, MU $161,663, IREN $135,358
- ROTATE_MONTHLY_QQQcore: LITE $507,081, RGTI $267,142, RKLB $184,343, MU $180,403, IREN $148,722
- ROTATE_MONTHLY_8: LITE $430,804, VIAV $219,145, LASR $203,927, AMAT $130,810, RGTI $114,120
- OLD_CONNORS: LAES $44,723, FCEL $30,082, CRWD $28,755, SMCI $26,357, IONQ $23,797

**Calendar-year returns:**

| Strategy | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| **SPY** | 31.1% | 18.3% | 28.7% | -18.2% | 26.2% | 24.9% | 17.7% | 8.9% |
| **QQQ** | 38.4% | 48.6% | 27.4% | -32.6% | 54.9% | 25.6% | 20.8% | 10.8% |
| CURRENT | 13.4% | 30.8% | 22.4% | -6.9% | 40.2% | 22.9% | 29.3% | -12.5% |
| CURRENT_lag1 | 26.7% | 38.4% | 48.6% | -6.0% | 24.7% | 27.0% | 30.0% | -9.2% |
| CURRENT_2pct | 17.5% | 41.3% | 29.6% | -9.4% | 54.9% | 30.3% | 39.1% | -16.6% |
| CURRENT_QQQcore | 25.1% | 72.1% | 32.0% | -19.9% | 61.9% | 21.1% | 45.7% | -22.6% |
| LEADER | 32.3% | 74.9% | 35.8% | -23.8% | 6.5% | 35.1% | 27.5% | 9.5% |
| LEADER_lag1 | 48.8% | 83.7% | 63.7% | -30.4% | -5.9% | 67.2% | 21.1% | 19.6% |
| LEADER_QQQcore | 39.2% | 80.3% | 38.4% | -26.5% | 13.3% | 34.1% | 28.6% | 2.6% |
| LEADER_nocut | 37.1% | 79.0% | 35.4% | -11.9% | 14.3% | 53.2% | 6.8% | -5.0% |
| GRADE_HOLD | 37.1% | 46.7% | 30.7% | -18.8% | 36.7% | 51.6% | 21.7% | 1.5% |
| GRADE_HOLD_lag1 | 44.5% | 52.1% | 42.0% | -16.8% | 41.8% | 47.5% | 29.5% | 3.2% |
| GRADE_HOLD_any | 32.9% | 207.5% | 3.0% | 1.2% | 24.4% | 333.1% | -12.7% | 49.6% |
| GRADE_HOLD_any_lag1 | 27.2% | 197.5% | 24.6% | -1.9% | 18.4% | 334.1% | 4.0% | 55.1% |
| GRADE_HOLD_any_cost25bp | 29.4% | 197.7% | 1.1% | -0.5% | 21.9% | 315.6% | -15.3% | 46.2% |
| ROTATE_MONTHLY | 19.8% | 161.1% | 13.7% | -11.7% | -9.7% | 328.2% | -14.9% | 31.8% |
| ROTATE_MONTHLY_lag1 | 24.4% | 150.9% | -3.1% | -9.2% | 18.2% | 350.8% | -8.4% | 60.0% |
| ROTATE_MONTHLY_cost25bp | 17.8% | 159.3% | 11.4% | -12.5% | -10.9% | 320.3% | -16.1% | 30.2% |
| ROTATE_MONTHLY_QQQcore | 23.3% | 165.8% | 16.7% | -15.0% | -5.2% | 339.3% | -15.0% | 33.8% |
| ROTATE_MONTHLY_QQQcore_lag1 | 27.8% | 154.9% | 1.6% | -15.8% | 21.9% | 362.7% | -8.9% | 44.3% |
| ROTATE_MONTHLY_8 | 7.7% | 157.0% | 18.6% | -5.5% | 15.1% | 150.9% | 19.7% | 61.0% |
| OLD_CONNORS | 7.4% | 45.3% | -3.5% | 29.9% | 3.2% | 36.9% | 50.5% | 2.4% |

**Definitions and exit mix:**

- **CURRENT** — Live process: A/A+ + pullback trigger; exits RSI2>=70 (green) or grade exit; 25% of account idle (20% options bucket + 5% reserve). Exits: {'rsi2_tp': 903, 'grade_exit': 415}
- **CURRENT_lag1** — Live process: A/A+ + pullback trigger; exits RSI2>=70 (green) or grade exit; 25% of account idle (20% options bucket + 5% reserve). Exits: {'rsi2_tp': 847, 'grade_exit': 410}
- **CURRENT_2pct** — Same exits, only a 2% cash reserve (options bucket returned to stocks). Exits: {'rsi2_tp': 903, 'grade_exit': 415}
- **CURRENT_QQQcore** — Same exits, idle cash parked in QQQ. Exits: {'rsi2_tp': 903, 'grade_exit': 415}
- **LEADER** — Pullback entry; exits grade exit, 15% trail from high, -8% / below-50SMA loss cut; no RSI2 take-profit. Exits: {'loss_cut': 116, 'grade_exit': 250, 'trail': 22}
- **LEADER_lag1** — Pullback entry; exits grade exit, 15% trail from high, -8% / below-50SMA loss cut; no RSI2 take-profit. Exits: {'loss_cut': 138, 'grade_exit': 250, 'trail': 20}
- **LEADER_QQQcore** — LEADER with idle cash in QQQ. Exits: {'loss_cut': 112, 'grade_exit': 252, 'trail': 21}
- **LEADER_nocut** — Grade exit + 15% trail, no loss cut. Exits: {'grade_exit': 304, 'trail': 30}
- **GRADE_HOLD** — Pullback entry; only exit = grade exit (hold while top 25%). Exits: {'grade_exit': 301}
- **GRADE_HOLD_lag1** — Pullback entry; only exit = grade exit (hold while top 25%). Exits: {'grade_exit': 322}
- **GRADE_HOLD_any** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 244}
- **GRADE_HOLD_any_lag1** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 241}
- **GRADE_HOLD_any_cost25bp** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 243}
- **ROTATE_MONTHLY** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 112}
- **ROTATE_MONTHLY_lag1** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 107}
- **ROTATE_MONTHLY_cost25bp** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 112}
- **ROTATE_MONTHLY_QQQcore** — ROTATE_MONTHLY with idle cash in QQQ. Exits: {'grade_exit': 111}
- **ROTATE_MONTHLY_QQQcore_lag1** — ROTATE_MONTHLY with idle cash in QQQ. Exits: {'grade_exit': 107}
- **ROTATE_MONTHLY_8** — ROTATE_MONTHLY with 8 slots. Exits: {'grade_exit': 201}
- **OLD_CONNORS** — Pre-2026-09-25 screen for reference: RSI2<10 above a rising 200SMA; RSI2>=70 TP; 14-day time stop. Exits: {'rsi2_tp': 898, 'time_stop': 234}

_A1 FULL scan universe (today's list: survivorship-biased) compute: 162s._

## Part A — A2 scan universe minus the 41 SPECULATIVE names: 166 names, 2019-01-02 → 2026-12-23

| Strategy | CAGR | vs SPY | vs QQQ | 2019-22 CAGR | 2023-26 CAGR | Max DD | Sharpe | Invested | Trades | Win % | Payoff | Hold (d) | Top-5 names' share of profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **SPY buy & hold** | 16.2% | | | 13.1% | 19.5% | -33.7% | 0.87 | 100% | | | | | |
| **QQQ buy & hold** | 21.1% | | | 15.3% | 27.5% | -35.1% | 0.91 | 100% | | | | | |
| GRADE_HOLD_any_lag1 | 60.3% | +44.1% | +39.2% | 54.8% | 66.4% | -35.5% | 1.43 | 94% | 227 | 49% | 3.46 | 32 | 76% of 96 names |
| GRADE_HOLD_any | 51.0% | +34.8% | +29.9% | 47.0% | 55.3% | -38.5% | 1.26 | 94% | 227 | 46% | 3.38 | 32 | 82% of 98 names |
| ROTATE_MONTHLY_QQQcore | 43.1% | +26.9% | +22.0% | 45.9% | 40.6% | -42.8% | 1.07 | 99% | 105 | 52% | 3.60 | 64 | 119% of 68 names |
| ROTATE_MONTHLY_QQQcore_lag1 | 40.8% | +24.6% | +19.7% | 43.8% | 38.2% | -40.6% | 1.03 | 99% | 107 | 56% | 3.27 | 64 | 114% of 69 names |
| ROTATE_MONTHLY | 40.5% | +24.3% | +19.4% | 43.9% | 37.4% | -43.1% | 1.04 | 90% | 105 | 52% | 3.60 | 64 | 115% of 68 names |
| ROTATE_MONTHLY_lag1 | 39.0% | +22.8% | +17.9% | 42.6% | 35.7% | -40.4% | 1.01 | 91% | 107 | 56% | 3.27 | 64 | 111% of 69 names |
| ROTATE_MONTHLY_8 | 36.9% | +20.7% | +15.8% | 34.2% | 40.1% | -32.7% | 1.10 | 85% | 199 | 51% | 3.85 | 63 | 83% of 100 names |
| LEADER_lag1 | 30.0% | +13.9% | +8.9% | 35.8% | 25.0% | -33.2% | 1.13 | 91% | 396 | 46% | 2.52 | 18 | 54% of 140 names |
| LEADER_QQQcore | 26.7% | +10.5% | +5.6% | 24.5% | 29.4% | -40.3% | 0.98 | 99% | 386 | 36% | 3.43 | 18 | 62% of 140 names |
| LEADER | 25.3% | +9.2% | +4.2% | 22.0% | 29.3% | -41.2% | 0.97 | 91% | 391 | 36% | 3.40 | 18 | 63% of 141 names |
| GRADE_HOLD_lag1 | 25.1% | +9.0% | +4.0% | 33.8% | 17.2% | -30.0% | 0.94 | 93% | 328 | 47% | 2.33 | 22 | 70% of 136 names |
| GRADE_HOLD | 21.2% | +5.0% | +0.1% | 24.0% | 18.6% | -30.0% | 0.82 | 92% | 335 | 39% | 2.86 | 21 | 87% of 138 names |
| CURRENT_lag1 | 14.6% | -1.6% | -6.5% | 17.0% | 12.4% | -25.3% | 0.88 | 48% | 1223 | 62% | 0.85 | 4 | 49% of 158 names |
| CURRENT_QQQcore | 14.4% | -1.7% | -6.7% | 18.2% | 10.9% | -31.0% | 0.66 | 99% | 1264 | 67% | 0.59 | 4 | 60% of 157 names |
| CURRENT_2pct | 12.5% | -3.6% | -8.6% | 13.0% | 12.1% | -24.7% | 0.66 | 60% | 1264 | 67% | 0.59 | 4 | 61% of 157 names |
| CURRENT | 9.8% | -6.4% | -11.3% | 10.2% | 9.5% | -19.3% | 0.66 | 46% | 1264 | 67% | 0.59 | 4 | 56% of 157 names |

**Biggest contributors (realized P&L by name, per $100k start):**

- CURRENT: KLAC $16,293, SHOP $14,486, MMM $11,308, SNOW $9,826, AMAT $9,348
- CURRENT_2pct: KLAC $24,827, SHOP $21,209, MMM $17,911, SNOW $16,119, AMAT $14,573
- CURRENT_QQQcore: KLAC $30,867, SHOP $25,279, MMM $21,736, SNOW $19,583, AMAT $19,044
- LEADER: AMAT $78,707, CAT $73,245, PLTR $58,840, MRNA $47,238, GOOGL $42,149
- LEADER_QQQcore: AMAT $87,460, CAT $80,998, PLTR $64,856, MRNA $49,361, GOOGL $46,689
- GRADE_HOLD: NVDA $82,723, PLTR $73,061, AMAT $72,137, CRDO $37,368, PSX $36,860
- GRADE_HOLD_any: LITE $779,329, SNDK $522,586, PLTR $313,472, MU $207,927, SMCI $184,393
- ROTATE_MONTHLY: LITE $965,816, PLTR $236,295, SMCI $178,818, VIAV $143,057, MU $130,293
- ROTATE_MONTHLY_QQQcore: LITE $1,078,294, PLTR $261,727, SMCI $190,073, VIAV $159,214, MU $146,783
- ROTATE_MONTHLY_8: LITE $492,939, VIAV $142,931, AMAT $93,355, PLTR $92,704, COHR $72,643

_A2 scan universe minus the 41 SPECULATIVE names compute: 119s._

## Part A — A3 S&P 100 as of end-2018 (no hindsight in the universe): 87 names, 2019-01-02 → 2026-12-23

| Strategy | CAGR | vs SPY | vs QQQ | 2019-22 CAGR | 2023-26 CAGR | Max DD | Sharpe | Invested | Trades | Win % | Payoff | Hold (d) | Top-5 names' share of profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **SPY buy & hold** | 16.2% | | | 13.1% | 19.5% | -33.7% | 0.87 | 100% | | | | | |
| **QQQ buy & hold** | 21.1% | | | 15.3% | 27.5% | -35.1% | 0.91 | 100% | | | | | |
| GRADE_HOLD_lag1 | 19.2% | +3.0% | -1.9% | 18.5% | 20.2% | -28.8% | 0.93 | 89% | 282 | 43% | 2.64 | 24 | 75% of 82 names |
| GRADE_HOLD | 17.7% | +1.5% | -3.4% | 18.8% | 16.9% | -28.5% | 0.87 | 88% | 281 | 40% | 2.86 | 24 | 75% of 82 names |
| GRADE_HOLD_any_lag1 | 14.7% | -1.5% | -6.4% | 16.9% | 12.6% | -28.4% | 0.71 | 96% | 235 | 45% | 2.20 | 32 | 114% of 80 names |
| ROTATE_MONTHLY_QQQcore | 13.3% | -2.8% | -7.8% | 24.9% | 3.2% | -27.7% | 0.62 | 99% | 123 | 44% | 2.70 | 59 | 128% of 68 names |
| LEADER_QQQcore | 13.0% | -3.2% | -8.1% | 16.7% | 9.6% | -30.8% | 0.68 | 99% | 366 | 33% | 3.03 | 19 | 86% of 85 names |
| ROTATE_MONTHLY_QQQcore_lag1 | 12.7% | -3.4% | -8.4% | 25.7% | 1.4% | -27.3% | 0.60 | 99% | 123 | 49% | 2.18 | 59 | 130% of 68 names |
| GRADE_HOLD_any | 11.9% | -4.2% | -9.2% | 15.2% | 8.9% | -30.7% | 0.60 | 96% | 237 | 42% | 2.27 | 32 | 146% of 81 names |
| ROTATE_MONTHLY_8 | 11.6% | -4.6% | -9.5% | 17.3% | 6.7% | -22.0% | 0.66 | 85% | 220 | 46% | 2.36 | 58 | 90% of 81 names |
| ROTATE_MONTHLY | 11.5% | -4.7% | -9.6% | 22.3% | 1.9% | -27.5% | 0.57 | 94% | 123 | 44% | 2.70 | 59 | 125% of 68 names |
| ROTATE_MONTHLY_lag1 | 11.3% | -4.9% | -9.8% | 24.1% | 0.1% | -27.4% | 0.56 | 94% | 123 | 49% | 2.18 | 59 | 126% of 68 names |
| LEADER_lag1 | 11.1% | -5.1% | -10.0% | 11.6% | 10.8% | -32.1% | 0.68 | 86% | 366 | 38% | 2.40 | 19 | 96% of 86 names |
| ROTATE_MONTHLY_cost25bp | 9.8% | -6.4% | -11.3% | 20.7% | 0.2% | -28.8% | 0.50 | 94% | 123 | 43% | 2.54 | 59 | 143% of 68 names |
| LEADER | 9.5% | -6.7% | -11.6% | 10.1% | 9.1% | -29.3% | 0.60 | 86% | 366 | 32% | 3.02 | 18 | 108% of 85 names |
| GRADE_HOLD_any_cost25bp | 9.0% | -7.2% | -12.1% | 12.6% | 5.6% | -33.1% | 0.49 | 96% | 235 | 40% | 2.24 | 32 | 190% of 80 names |
| CURRENT_QQQcore | 8.7% | -7.4% | -12.4% | 14.4% | 3.5% | -37.6% | 0.49 | 99% | 930 | 71% | 0.51 | 4 | 70% of 86 names |
| CURRENT_lag1 | 7.7% | -8.5% | -13.4% | 7.6% | 7.9% | -19.2% | 0.67 | 37% | 923 | 62% | 0.82 | 4 | 59% of 85 names |
| CURRENT_2pct | 7.5% | -8.7% | -13.6% | 11.3% | 3.8% | -21.7% | 0.55 | 47% | 930 | 71% | 0.51 | 4 | 70% of 86 names |
| CURRENT | 5.8% | -10.3% | -15.3% | 8.7% | 3.0% | -16.9% | 0.55 | 36% | 930 | 71% | 0.51 | 4 | 67% of 86 names |

**Biggest contributors (realized P&L by name, per $100k start):**

- CURRENT: BIIB $9,160, MMM $8,808, GS $7,238, PYPL $6,887, LLY $6,833
- CURRENT_2pct: BIIB $13,295, MMM $12,651, GS $10,568, PYPL $9,523, LLY $9,465
- CURRENT_QQQcore: BIIB $15,069, MMM $14,862, GS $12,846, PYPL $11,850, LLY $11,115
- LEADER: CAT $27,321, GE $19,894, GOOGL $15,750, CVX $14,679, GM $11,421
- LEADER_QQQcore: CAT $35,240, GOOGL $20,081, CVX $17,636, GE $14,949, GM $14,648
- GRADE_HOLD: CAT $48,288, NVDA $42,479, GE $30,867, GOOGL $26,291, CVX $21,744
- GRADE_HOLD_any: NVDA $83,568, CAT $47,650, GE $28,145, CSCO $18,818, GOOGL $16,568
- ROTATE_MONTHLY: NVDA $113,823, MMM $20,167, OXY $18,851, CAT $16,969, COF $16,772
- ROTATE_MONTHLY_QQQcore: NVDA $122,134, MMM $22,389, OXY $20,544, CAT $19,559, COF $18,597
- ROTATE_MONTHLY_8: NVDA $54,263, CAT $20,405, META $19,461, GE $16,776, GOOGL $11,545

**Calendar-year returns:**

| Strategy | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| **SPY** | 31.1% | 18.3% | 28.7% | -18.2% | 26.2% | 24.9% | 17.7% | 8.9% |
| **QQQ** | 38.4% | 48.6% | 27.4% | -32.6% | 54.9% | 25.6% | 20.8% | 10.8% |
| CURRENT | 14.9% | 19.6% | 4.7% | -2.9% | -0.5% | 5.3% | 7.4% | -0.1% |
| CURRENT_lag1 | 11.3% | 17.5% | 9.8% | -6.8% | 8.2% | 10.8% | 12.8% | -0.2% |
| CURRENT_2pct | 19.9% | 26.0% | 5.9% | -4.1% | -0.8% | 6.8% | 9.7% | -0.4% |
| CURRENT_QQQcore | 34.5% | 58.2% | 10.2% | -27.1% | 4.2% | 9.6% | 12.8% | -11.5% |
| LEADER | 19.5% | 16.5% | 16.1% | -9.2% | 0.2% | 9.0% | 31.2% | -2.2% |
| LEADER_lag1 | 22.8% | 17.5% | 20.5% | -10.9% | -0.3% | 19.6% | 30.0% | -3.7% |
| LEADER_QQQcore | 31.0% | 26.3% | 15.4% | -3.0% | 0.0% | 14.0% | 29.5% | -3.4% |
| GRADE_HOLD | 20.6% | 41.6% | 14.5% | 1.6% | 18.0% | 17.0% | 30.7% | 2.2% |
| GRADE_HOLD_lag1 | 19.7% | 40.7% | 20.3% | -3.0% | 21.6% | 24.0% | 33.1% | 2.7% |
| GRADE_HOLD_any | 29.0% | 47.8% | 4.2% | -11.5% | 16.6% | 17.0% | 18.8% | -13.6% |
| GRADE_HOLD_any_lag1 | 32.4% | 46.9% | 10.7% | -13.3% | 16.3% | 15.2% | 21.1% | -1.5% |
| GRADE_HOLD_any_cost25bp | 25.2% | 45.8% | 1.9% | -13.7% | 13.6% | 13.4% | 15.8% | -17.1% |
| ROTATE_MONTHLY | 22.5% | 48.8% | 10.4% | 11.1% | 11.6% | 16.2% | -0.6% | -17.6% |
| ROTATE_MONTHLY_lag1 | 27.3% | 48.3% | 11.4% | 12.6% | 11.0% | 10.8% | -2.7% | -17.4% |
| ROTATE_MONTHLY_cost25bp | 20.9% | 47.7% | 8.2% | 9.8% | 10.2% | 14.1% | -2.3% | -19.2% |
| ROTATE_MONTHLY_QQQcore | 28.7% | 57.0% | 11.0% | 8.3% | 14.2% | 19.6% | -0.6% | -17.7% |
| ROTATE_MONTHLY_QQQcore_lag1 | 30.4% | 55.9% | 11.9% | 9.7% | 13.7% | 13.9% | -2.7% | -17.3% |
| ROTATE_MONTHLY_8 | 15.2% | 41.7% | 14.7% | 0.8% | 23.6% | 9.2% | 6.7% | -12.0% |

**Definitions and exit mix:**

- **CURRENT** — Live process: A/A+ + pullback trigger; exits RSI2>=70 (green) or grade exit; 25% of account idle (20% options bucket + 5% reserve). Exits: {'rsi2_tp': 657, 'grade_exit': 273}
- **CURRENT_lag1** — Live process: A/A+ + pullback trigger; exits RSI2>=70 (green) or grade exit; 25% of account idle (20% options bucket + 5% reserve). Exits: {'rsi2_tp': 652, 'grade_exit': 271}
- **CURRENT_2pct** — Same exits, only a 2% cash reserve (options bucket returned to stocks). Exits: {'rsi2_tp': 657, 'grade_exit': 273}
- **CURRENT_QQQcore** — Same exits, idle cash parked in QQQ. Exits: {'rsi2_tp': 657, 'grade_exit': 273}
- **LEADER** — Pullback entry; exits grade exit, 15% trail from high, -8% / below-50SMA loss cut; no RSI2 take-profit. Exits: {'loss_cut': 113, 'grade_exit': 251, 'trail': 2}
- **LEADER_lag1** — Pullback entry; exits grade exit, 15% trail from high, -8% / below-50SMA loss cut; no RSI2 take-profit. Exits: {'loss_cut': 117, 'grade_exit': 246, 'trail': 3}
- **LEADER_QQQcore** — LEADER with idle cash in QQQ. Exits: {'loss_cut': 114, 'grade_exit': 249, 'trail': 3}
- **GRADE_HOLD** — Pullback entry; only exit = grade exit (hold while top 25%). Exits: {'grade_exit': 281}
- **GRADE_HOLD_lag1** — Pullback entry; only exit = grade exit (hold while top 25%). Exits: {'grade_exit': 282}
- **GRADE_HOLD_any** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 237}
- **GRADE_HOLD_any_lag1** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 235}
- **GRADE_HOLD_any_cost25bp** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 235}
- **ROTATE_MONTHLY** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 123}
- **ROTATE_MONTHLY_lag1** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 123}
- **ROTATE_MONTHLY_cost25bp** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 123}
- **ROTATE_MONTHLY_QQQcore** — ROTATE_MONTHLY with idle cash in QQQ. Exits: {'grade_exit': 123}
- **ROTATE_MONTHLY_QQQcore_lag1** — ROTATE_MONTHLY with idle cash in QQQ. Exits: {'grade_exit': 123}
- **ROTATE_MONTHLY_8** — ROTATE_MONTHLY with 8 slots. Exits: {'grade_exit': 220}

_A3 S&P 100 as of end-2018 (no hindsight in the universe) compute: 57s._

## Part A — A4 Nasdaq-100 as of end-2018 (QQQ's own pool, no hindsight): 80 names, 2019-01-02 → 2026-12-23

| Strategy | CAGR | vs SPY | vs QQQ | 2019-22 CAGR | 2023-26 CAGR | Max DD | Sharpe | Invested | Trades | Win % | Payoff | Hold (d) | Top-5 names' share of profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **SPY buy & hold** | 16.2% | | | 13.1% | 19.5% | -33.7% | 0.87 | 100% | | | | | |
| **QQQ buy & hold** | 21.1% | | | 15.3% | 27.5% | -35.1% | 0.91 | 100% | | | | | |
| ROTATE_MONTHLY_QQQcore | 27.8% | +11.6% | +6.7% | 27.1% | 28.7% | -38.8% | 0.89 | 99% | 117 | 50% | 3.56 | 60 | 109% of 62 names |
| ROTATE_MONTHLY_QQQcore_lag1 | 27.3% | +11.1% | +6.2% | 25.1% | 29.7% | -38.0% | 0.88 | 99% | 117 | 50% | 3.45 | 61 | 113% of 62 names |
| ROTATE_MONTHLY | 27.1% | +10.9% | +6.0% | 24.7% | 29.7% | -38.8% | 0.89 | 94% | 117 | 50% | 3.51 | 61 | 107% of 62 names |
| ROTATE_MONTHLY_lag1 | 26.0% | +9.8% | +4.9% | 22.0% | 30.3% | -38.0% | 0.86 | 94% | 118 | 50% | 3.36 | 61 | 112% of 62 names |
| ROTATE_MONTHLY_cost25bp | 25.3% | +9.1% | +4.2% | 23.1% | 27.8% | -38.9% | 0.85 | 94% | 117 | 50% | 3.40 | 61 | 111% of 62 names |
| GRADE_HOLD_any | 24.1% | +8.0% | +3.0% | 11.4% | 38.2% | -46.8% | 0.85 | 94% | 214 | 38% | 3.82 | 33 | 118% of 71 names |
| GRADE_HOLD_any_lag1 | 23.1% | +7.0% | +2.0% | 7.2% | 41.3% | -43.1% | 0.83 | 94% | 220 | 41% | 3.35 | 33 | 116% of 72 names |
| ROTATE_MONTHLY_8 | 21.8% | +5.7% | +0.7% | 20.0% | 23.9% | -28.6% | 0.86 | 86% | 208 | 48% | 3.17 | 61 | 87% of 72 names |
| GRADE_HOLD_any_cost25bp | 21.3% | +5.2% | +0.2% | 8.6% | 35.5% | -49.5% | 0.78 | 94% | 214 | 37% | 3.63 | 33 | 126% of 71 names |
| CURRENT_QQQcore | 18.6% | +2.4% | -2.5% | 15.4% | 22.2% | -46.8% | 0.83 | 99% | 904 | 73% | 0.49 | 4 | 91% of 80 names |
| GRADE_HOLD | 12.1% | -4.1% | -9.0% | 20.3% | 4.5% | -36.3% | 0.58 | 85% | 284 | 36% | 2.76 | 23 | 150% of 76 names |
| LEADER_QQQcore | 10.9% | -5.2% | -10.2% | 12.6% | 9.4% | -45.6% | 0.53 | 99% | 383 | 31% | 2.85 | 17 | 186% of 78 names |
| CURRENT_2pct | 10.9% | -5.3% | -10.2% | 9.0% | 12.9% | -39.9% | 0.65 | 46% | 904 | 73% | 0.49 | 4 | 83% of 80 names |
| LEADER | 9.2% | -7.0% | -11.9% | 7.7% | 10.9% | -41.7% | 0.50 | 84% | 379 | 32% | 2.96 | 17 | 134% of 80 names |
| GRADE_HOLD_lag1 | 8.9% | -7.2% | -12.2% | 17.6% | 0.9% | -36.1% | 0.46 | 86% | 294 | 40% | 2.07 | 22 | 181% of 77 names |
| CURRENT | 8.4% | -7.8% | -12.7% | 7.0% | 9.9% | -31.9% | 0.65 | 35% | 904 | 73% | 0.49 | 4 | 78% of 80 names |
| LEADER_lag1 | 6.2% | -10.0% | -14.9% | 4.3% | 8.2% | -42.2% | 0.38 | 83% | 384 | 39% | 1.95 | 17 | 187% of 80 names |
| CURRENT_lag1 | 6.1% | -10.0% | -15.0% | 3.6% | 9.0% | -29.0% | 0.49 | 36% | 875 | 61% | 0.78 | 4 | 71% of 80 names |

**Biggest contributors (realized P&L by name, per $100k start):**

- CURRENT: KLAC $22,046, AMAT $15,919, BIIB $13,988, WDC $9,904, QCOM $8,314
- CURRENT_2pct: KLAC $32,207, AMAT $23,886, BIIB $21,189, WDC $15,164, QCOM $12,272
- CURRENT_QQQcore: KLAC $49,279, AMAT $37,670, BIIB $35,813, WDC $27,157, ILMN $18,388
- LEADER: AMAT $53,271, GOOGL $23,072, KLAC $16,703, NVDA $13,794, AVGO $11,150
- LEADER_QQQcore: AMAT $60,754, GOOGL $26,049, KLAC $16,402, AVGO $12,538, ILMN $12,359
- GRADE_HOLD: AMAT $76,431, NVDA $40,543, GOOGL $30,506, AVGO $20,246, JD $19,419
- GRADE_HOLD_any: WDC $280,498, NVDA $85,822, AMAT $61,772, MU $32,734, ILMN $32,555
- ROTATE_MONTHLY: WDC $378,661, NVDA $131,975, JBHT $35,500, TSLA $30,897, ILMN $25,138
- ROTATE_MONTHLY_QQQcore: WDC $399,701, NVDA $139,248, JBHT $37,313, TSLA $31,872, ILMN $26,649
- ROTATE_MONTHLY_8: WDC $165,561, NVDA $66,606, AMAT $43,444, MU $19,810, TSLA $18,147

**Calendar-year returns:**

| Strategy | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| **SPY** | 31.1% | 18.3% | 28.7% | -18.2% | 26.2% | 24.9% | 17.7% | 8.9% |
| **QQQ** | 38.4% | 48.6% | 27.4% | -32.6% | 54.9% | 25.6% | 20.8% | 10.8% |
| CURRENT | 15.4% | 33.6% | 9.4% | -22.3% | 2.3% | 9.4% | 16.0% | 11.7% |
| CURRENT_lag1 | 11.2% | 37.8% | 0.4% | -25.0% | 2.1% | 18.3% | -0.3% | 15.9% |
| CURRENT_2pct | 20.4% | 45.7% | 12.1% | -28.4% | 2.9% | 12.3% | 21.2% | 15.2% |
| CURRENT_QQQcore | 41.6% | 78.0% | 17.7% | -40.4% | 25.8% | 23.6% | 22.8% | 15.5% |
| LEADER | 23.7% | 30.3% | 22.3% | -31.9% | 3.8% | 24.8% | -6.7% | 24.2% |
| LEADER_lag1 | 20.0% | 17.4% | 20.9% | -30.6% | 0.8% | 12.2% | -0.7% | 21.4% |
| LEADER_QQQcore | 32.2% | 45.8% | 31.5% | -36.7% | 10.0% | 6.5% | -6.8% | 30.4% |
| GRADE_HOLD | 21.7% | 72.0% | 21.3% | -17.7% | -7.4% | 8.1% | -9.2% | 30.7% |
| GRADE_HOLD_lag1 | 11.5% | 75.5% | 23.9% | -21.1% | -4.2% | 6.1% | -10.2% | 13.4% |
| GRADE_HOLD_any | 40.3% | 63.5% | 10.4% | -39.3% | 11.0% | 11.6% | 39.2% | 111.3% |
| GRADE_HOLD_any_lag1 | 32.4% | 41.3% | 14.2% | -38.2% | 15.6% | 12.3% | 41.3% | 116.8% |
| GRADE_HOLD_any_cost25bp | 37.3% | 60.1% | 6.8% | -40.8% | 7.9% | 8.0% | 36.7% | 111.0% |
| ROTATE_MONTHLY | 23.5% | 80.8% | 24.1% | -12.9% | -4.2% | 28.2% | 27.4% | 78.5% |
| ROTATE_MONTHLY_lag1 | 21.3% | 75.1% | 19.4% | -12.7% | 1.0% | 25.4% | 24.9% | 79.8% |
| ROTATE_MONTHLY_cost25bp | 21.5% | 78.9% | 22.5% | -13.9% | -5.9% | 25.9% | 25.7% | 76.3% |
| ROTATE_MONTHLY_QQQcore | 26.1% | 85.1% | 28.6% | -13.1% | -3.1% | 29.2% | 21.8% | 77.6% |
| ROTATE_MONTHLY_QQQcore_lag1 | 27.1% | 78.9% | 24.7% | -13.7% | 1.0% | 26.1% | 23.3% | 78.0% |
| ROTATE_MONTHLY_8 | 19.5% | 70.6% | 20.7% | -15.8% | 1.2% | 17.9% | 13.7% | 71.6% |

**Definitions and exit mix:**

- **CURRENT** — Live process: A/A+ + pullback trigger; exits RSI2>=70 (green) or grade exit; 25% of account idle (20% options bucket + 5% reserve). Exits: {'rsi2_tp': 655, 'grade_exit': 249}
- **CURRENT_lag1** — Live process: A/A+ + pullback trigger; exits RSI2>=70 (green) or grade exit; 25% of account idle (20% options bucket + 5% reserve). Exits: {'rsi2_tp': 621, 'grade_exit': 254}
- **CURRENT_2pct** — Same exits, only a 2% cash reserve (options bucket returned to stocks). Exits: {'rsi2_tp': 655, 'grade_exit': 249}
- **CURRENT_QQQcore** — Same exits, idle cash parked in QQQ. Exits: {'rsi2_tp': 655, 'grade_exit': 249}
- **LEADER** — Pullback entry; exits grade exit, 15% trail from high, -8% / below-50SMA loss cut; no RSI2 take-profit. Exits: {'loss_cut': 142, 'grade_exit': 226, 'trail': 11}
- **LEADER_lag1** — Pullback entry; exits grade exit, 15% trail from high, -8% / below-50SMA loss cut; no RSI2 take-profit. Exits: {'loss_cut': 149, 'grade_exit': 226, 'trail': 9}
- **LEADER_QQQcore** — LEADER with idle cash in QQQ. Exits: {'loss_cut': 142, 'grade_exit': 230, 'trail': 11}
- **GRADE_HOLD** — Pullback entry; only exit = grade exit (hold while top 25%). Exits: {'grade_exit': 284}
- **GRADE_HOLD_lag1** — Pullback entry; only exit = grade exit (hold while top 25%). Exits: {'grade_exit': 294}
- **GRADE_HOLD_any** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 214}
- **GRADE_HOLD_any_lag1** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 220}
- **GRADE_HOLD_any_cost25bp** — No pullback wait: buy the top-ranked A/A+ names as slots free; exit = grade exit. Exits: {'grade_exit': 214}
- **ROTATE_MONTHLY** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 117}
- **ROTATE_MONTHLY_lag1** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 118}
- **ROTATE_MONTHLY_cost25bp** — Monthly: hold top-4 A/A+ names, sell only if out of top 25% at month start. Exits: {'grade_exit': 117}
- **ROTATE_MONTHLY_QQQcore** — ROTATE_MONTHLY with idle cash in QQQ. Exits: {'grade_exit': 117}
- **ROTATE_MONTHLY_QQQcore_lag1** — ROTATE_MONTHLY with idle cash in QQQ. Exits: {'grade_exit': 117}
- **ROTATE_MONTHLY_8** — ROTATE_MONTHLY with 8 slots. Exits: {'grade_exit': 208}

_A4 Nasdaq-100 as of end-2018 (QQQ's own pool, no hindsight) compute: 52s._

## Part C — index-based alternatives, 2019-01-02 → 2026-12-23

Real ETF closes (expense ratios and daily-reset decay included). Trend filter: in the fund while QQQ > its 200-day SMA, else T-bills (BIL); switches fill at the next close.

| Strategy | CAGR | Max DD | Sharpe | Vol | Time invested | Switches |
|---|---|---|---|---|---|---|
| QQQ buy & hold | 21.1% | -35.1% | 0.91 | 24% | 100% | 0 |
| QQQ + 200d trend filter | 16.8% | -22.0% | 0.97 | 18% | 80% | 35 |
| QLD buy & hold | 32.2% | -63.7% | 0.82 | 49% | 100% | 0 |
| QLD + 200d trend filter | 27.5% | -40.3% | 0.87 | 35% | 80% | 35 |
| TQQQ buy & hold | 35.7% | -81.8% | 0.79 | 72% | 100% | 0 |
| TQQQ + 200d trend filter | 35.2% | -54.9% | 0.85 | 52% | 80% | 35 |

| Strategy | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| QQQ buy & hold | 38.4% | 48.6% | 27.4% | -32.6% | 54.9% | 25.6% | 20.8% | 10.8% |
| QQQ + 200d trend filter | 19.1% | 36.6% | 27.4% | -16.1% | 37.5% | 25.6% | 14.4% | 0.2% |
| QLD buy & hold | 80.5% | 88.9% | 54.6% | -60.5% | 117.7% | 42.8% | 30.4% | 9.8% |
| QLD + 200d trend filter | 35.2% | 72.1% | 54.6% | -30.7% | 73.0% | 42.8% | 21.7% | -7.4% |
| TQQQ buy & hold | 130.2% | 110.1% | 83.0% | -79.2% | 193.1% | 56.1% | 33.2% | 1.9% |
| TQQQ + 200d trend filter | 51.9% | 105.4% | 83.0% | -42.8% | 109.5% | 56.1% | 26.0% | -17.7% |

## Part D — skipped (no long QQQ history: None)

## Part B — day track (QQQ 5-min opening-range breakout)

Bar size: 5-minute (1-minute is paywalled on this FMP tier; the paper itself uses the first 5-minute bar). Sessions: 460 (2024-12-24 → 2026-12-18). Cost model: 1¢ per side = 0.009R per round trip at the average OR range (2.12 pts).

| Rules | Trades | Win % | Gross R/trade | Net R/trade | Total net R | Net R excl. best trade | Best trade R |
|---|---|---|---|---|---|---|---|
| paper | 459 | 27% | +0.133 | +0.123 | +56.6 | +46.6 | +10.0 |
| ours | 420 | 28% | +0.027 | +0.017 | +7.2 | +0.2 | +7.1 |

`paper` = Zarattini & Aziz: stop at the opposite OR extreme, 10R target, else exit at the close. `ours` = docs/day-track-spec.md: body filter, late-entry gate, breakeven at +1R, 1.5×ATR(5-min) trail from +2R, 12:00 chop exit, 15:30 flat.

Dollar scale at this account: a cash-bound QQQ position of ~$2,500 on a typical OR range risks about $7.15 per R.

## Data log

- ONDS 2020-12-04: split 1:2 repaired
- 1min fetch 2024-12-24..2024-12-28 failed: {'_http_error': 402}
- 5min fetch 2025-04-13..2025-04-17 failed: None
- 5min fetch 2025-04-18..2025-04-22 failed: None
- 5min fetch 2025-08-06..2025-08-10 failed: None
- 5min fetch 2025-08-11..2025-08-15 failed: None
- 5min fetch 2025-11-04..2025-11-08 failed: None
- 5min fetch 2025-11-09..2025-11-13 failed: None
- 5min fetch 2026-04-28..2026-05-02 failed: None
- 5min fetch 2026-05-03..2026-05-07 failed: None
- 5min fetch 2026-07-27..2026-07-31 failed: None
- 5min fetch 2026-08-01..2026-08-05 failed: None
- 5min fetch 2026-12-19..2026-12-23 failed: None
