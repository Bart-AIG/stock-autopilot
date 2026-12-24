# Chart-setup score backtest (setups.py)

Run 2026-12-24 03:04Z. 127 large caps (S&P 100 + Nasdaq-100 as of end-2018), scored every 2 sessions from 2019-01-01, by the production scorer on daily OHLC + volume. Returns are in EXCESS of SPY over the same window. **In band** = price -8% to +5% vs its 200-day SMA, the Quality @ 200-day list's band.

Samples: 124020 total, 42929 in band.

## 1. Does ranking by score pick better names? (the question asked)

On each date the in-band names are ranked by setup score. **IC** = rank correlation of score with the next 63-session excess return (0 = no information; +0.05 is a useful ranking signal in practice). **Top 3** = the 3 highest-scored names' excess over the average in-band name that day. Non-overlapping = dates 63+ sessions apart, so each move counts once: trust that column, and its t-stat (|t| >= 2 is the usual bar).

| Sample | Dates | IC mean | IC > 0 | Non-overlap dates | IC (non-overlap) | t | Top 3 vs avg | Top 3 wins | Top 3 (non-overlap) | t |
|---|---|---|---|---|---|---|---|---|---|---|
| In band, 2019-2026 | 948 | -0.035 | 44% | 30 | -0.102 | -2.9 | -0.54% | 46% | -2.78% | -1.9 |
| In band, 2019-2022 | 480 | -0.036 | 42% | 15 | -0.102 | -1.9 | -0.42% | 47% | -2.90% | -2.1 |
| In band, 2023-2026 | 468 | -0.034 | 46% | 15 | -0.103 | -2.2 | -0.67% | 46% | -2.65% | -1.0 |
| All samples (any distance) | 948 | -0.038 | 40% | 30 | -0.065 | -2.6 | -1.45% | 41% | -2.65% | -1.4 |

## 2. Return by label and by score quintile

### In band: by label

| Bucket | n (63d) | 21d excess | 63d excess | 63d median | 63d beat SPY | 126d excess |
|---|---|---|---|---|---|---|
| WEAK | 14818 | +0.05% | +0.32% | -0.51% | 48.5% | -1.20% |
| NEUTRAL | 12224 | -0.18% | -0.61% | -1.38% | 45.2% | -1.30% |
| CONSTRUCTIVE | 9179 | -0.09% | -0.59% | -1.21% | 46.1% | -1.36% |
| STRONG | 5249 | -0.34% | -1.06% | -1.53% | 45.4% | -1.24% |
| **All** | 41470 | -0.10% | -0.33% | -1.04% | 46.6% | -1.27% |

### In band: by score quintile (Q5 = highest scores)

| Bucket | n (63d) | 21d excess | 63d excess | 63d median | 63d beat SPY | 126d excess |
|---|---|---|---|---|---|---|
| Q1 | 9269 | +0.22% | +0.49% | -0.32% | 49.1% | -0.95% |
| Q2 | 8713 | -0.25% | -0.23% | -1.01% | 46.8% | -1.75% |
| Q3 | 9060 | -0.15% | -0.57% | -1.39% | 45.1% | -1.05% |
| Q4 | 6569 | +0.03% | -0.34% | -1.05% | 46.6% | -1.19% |
| Q5 | 7859 | -0.35% | -1.11% | -1.56% | 45.2% | -1.42% |
| **All** | 41470 | -0.10% | -0.33% | -1.04% | 46.6% | -1.27% |

### In band, 2019-2022: by label

| Bucket | n (63d) | 21d excess | 63d excess | 63d median | 63d beat SPY | 126d excess |
|---|---|---|---|---|---|---|
| WEAK | 6715 | +0.63% | +1.63% | +0.89% | 52.9% | +1.73% |
| NEUTRAL | 5984 | +0.18% | +0.61% | -0.06% | 49.6% | +1.39% |
| CONSTRUCTIVE | 4475 | +0.41% | +0.85% | +0.33% | 51.3% | +1.41% |
| STRONG | 2542 | -0.51% | -0.12% | -0.28% | 48.9% | +0.44% |
| **All** | 19716 | +0.30% | +0.92% | +0.30% | 51.0% | +1.39% |

### In band, 2023-2026: by label

| Bucket | n (63d) | 21d excess | 63d excess | 63d median | 63d beat SPY | 126d excess |
|---|---|---|---|---|---|---|
| WEAK | 8103 | -0.40% | -0.76% | -1.61% | 44.8% | -3.77% |
| NEUTRAL | 6240 | -0.51% | -1.77% | -2.72% | 41.0% | -4.06% |
| CONSTRUCTIVE | 4704 | -0.53% | -1.96% | -3.18% | 41.2% | -4.16% |
| STRONG | 2707 | -0.18% | -1.95% | -3.20% | 42.1% | -2.92% |
| **All** | 21754 | -0.44% | -1.46% | -2.45% | 42.6% | -3.83% |

### All samples: by label

| Bucket | n (63d) | 21d excess | 63d excess | 63d median | 63d beat SPY | 126d excess |
|---|---|---|---|---|---|---|
| WEAK | 35331 | +0.34% | +0.72% | -0.32% | 49.0% | +0.02% |
| NEUTRAL | 38159 | -0.14% | -0.33% | -1.22% | 45.8% | -0.10% |
| CONSTRUCTIVE | 30084 | -0.10% | -0.49% | -1.20% | 46.0% | -0.74% |
| STRONG | 16507 | -0.25% | -1.02% | -1.54% | 45.1% | -1.13% |
| **All** | 120081 | -0.00% | -0.16% | -1.02% | 46.7% | -0.37% |

## 3. Each component on its own (in band, 63-session excess)

| Component | n with | Excess with | n without | Excess without | Difference | Beat SPY with |
|---|---|---|---|---|---|---|
| bull_flag:forming | 1089 | +0.97% | 40381 | -0.36% | +1.33% | 50.0% |
| bull_flag:near | 618 | -1.48% | 40852 | -0.31% | -1.17% | 44.5% |
| double_bottom:breakout | 2247 | -1.44% | 39223 | -0.26% | -1.18% | 44.7% |
| double_bottom:forming | 5387 | -0.37% | 36083 | -0.32% | -0.05% | 46.6% |
| double_bottom:fresh_breakout | 1206 | -1.02% | 40264 | -0.31% | -0.71% | 45.0% |
| double_bottom:near | 2475 | -1.19% | 38995 | -0.27% | -0.91% | 43.8% |
| falling_wedge:breakout | 1031 | -1.33% | 40439 | -0.30% | -1.03% | 46.2% |
| falling_wedge:forming | 1245 | +1.09% | 40225 | -0.37% | +1.46% | 50.9% |
| falling_wedge:fresh_breakout | 2134 | -0.94% | 39336 | -0.30% | -0.64% | 45.5% |
| falling_wedge:near | 1804 | -1.00% | 39666 | -0.30% | -0.70% | 45.1% |
| higher_low | 20454 | -0.62% | 21016 | -0.04% | -0.58% | 45.9% |
| macd_above | 13615 | -0.53% | 27855 | -0.23% | -0.30% | 45.9% |
| macd_cross | 7872 | -0.17% | 33598 | -0.37% | +0.20% | 47.3% |
| pen_60d_low | 4709 | +0.41% | 36761 | -0.42% | +0.84% | 48.6% |
| pen_falling_50d | 16181 | +0.18% | 25289 | -0.65% | +0.83% | 48.2% |
| reclaim_50d | 9542 | -0.37% | 31928 | -0.32% | -0.06% | 46.6% |
| rising_20d | 15879 | -0.75% | 25591 | -0.06% | -0.69% | 45.4% |
| rsi_divergence | 2899 | +0.42% | 38571 | -0.38% | +0.81% | 47.0% |
| up_volume | 19618 | -0.66% | 21852 | -0.03% | -0.63% | 46.1% |

## 4. PRE-BREAKOUT score (Ryan, 2026-10-14: rank the names BEFORE the breakout)

Two versions, both judged on 2023-2026, which neither was built from:
- **PRE (written in advance):** +1 each for pattern forming, RSI divergence, fresh 60-day low, RSI(14) < 40, below the 20-day, >= 8% off the 60-day high, volume drying up; -1 for a pattern already broken out (setups.PRE_WEIGHTS).
- **FIT (2019-2022 only):** +1 for every trait that beat by > 0.5% in 2019-2022, -1 for every trait that lagged by > 0.5%. Chosen weights: `{'below_20d': 1, 'below_falling_50d': 1, 'pattern_broke_out': -1, 'pattern_forming': -1, 'pullback_8pct': 1, 'rising_20d': -1}`.

| Score | Sample | Dates | IC mean | IC > 0 | Non-overlap dates | IC (non-overlap) | t | Top 3 vs avg | Top 3 wins | Top 3 (non-overlap) | t |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PRE | Train 2019-22 | 480 | +0.020 | 53% | 15 | +0.083 | 1.7 | -0.01% | 48% | +2.68% | 0.9 |
| PRE | **Test 2023-26** | 468 | +0.030 | 55% | 15 | +0.102 | 2.3 | +1.15% | 52% | +3.07% | 1.4 |
| PRE | All in band | 948 | +0.025 | 54% | 30 | +0.093 | 2.9 | +0.56% | 50% | +2.88% | 1.5 |
| FIT | Train 2019-22 | 480 | +0.033 | 58% | 15 | +0.091 | 1.7 | +0.98% | 54% | -0.06% | -0.0 |
| FIT | **Test 2023-26** | 468 | +0.022 | 50% | 15 | +0.061 | 1.0 | +0.88% | 53% | +1.31% | 0.5 |
| FIT | All in band | 948 | +0.028 | 54% | 30 | +0.076 | 1.9 | +0.93% | 53% | +0.62% | 0.4 |
| Old setup score | Train 2019-22 | 480 | -0.036 | 42% | 15 | -0.102 | -1.9 | -0.42% | 47% | -2.90% | -2.1 |
| Old setup score | **Test 2023-26** | 468 | -0.034 | 46% | 15 | -0.103 | -2.2 | -0.67% | 46% | -2.65% | -1.0 |
| Old setup score | All in band | 948 | -0.035 | 44% | 30 | -0.102 | -2.9 | -0.54% | 46% | -2.78% | -1.9 |

### PRE score, TEST 2023-26 in band, by quintile (Q5 = most pulled back / coiled)

| Bucket | n (63d) | 21d excess | 63d excess | 63d median | 63d beat SPY | 126d excess |
|---|---|---|---|---|---|---|
| Q1 | 4506 | -0.05% | -2.41% | -3.44% | 39.3% | -4.41% |
| Q2 | 4914 | -0.63% | -1.87% | -2.93% | 41.1% | -3.62% |
| Q3 | 5117 | -0.59% | -1.37% | -2.14% | 42.9% | -3.74% |
| Q4 | 3614 | -0.53% | -1.38% | -2.03% | 44.1% | -4.00% |
| Q5 | 3603 | -0.34% | +0.09% | -1.10% | 47.0% | -3.35% |
| **All** | 21754 | -0.44% | -1.46% | -2.45% | 42.6% | -3.83% |

### PRE score, TRAIN 2019-22 in band, by quintile

| Bucket | n (63d) | 21d excess | 63d excess | 63d median | 63d beat SPY | 126d excess |
|---|---|---|---|---|---|---|
| Q1 | 4535 | -0.01% | +0.32% | -0.19% | 49.3% | +0.79% |
| Q2 | 4662 | +0.30% | +0.67% | +0.26% | 51.0% | +0.73% |
| Q3 | 4375 | +0.46% | +1.26% | +0.59% | 52.3% | +1.93% |
| Q4 | 3236 | +0.66% | +1.52% | +0.88% | 52.5% | +2.62% |
| Q5 | 2908 | +0.11% | +1.06% | +0.11% | 50.5% | +1.21% |
| **All** | 19716 | +0.30% | +0.92% | +0.30% | 51.0% | +1.39% |

### Each trait, by period

### Train 2019-2022 (in band)

| Trait | n with | 63d excess with | without | Difference | Beat SPY with |
|---|---|---|---|---|---|
| below_20d | 9998 | +1.21% | +0.62% | +0.60% | 51.6% |
| below_falling_50d | 7137 | +1.25% | +0.73% | +0.52% | 51.9% |
| fresh_60d_low | 2046 | +0.83% | +0.93% | -0.10% | 50.9% |
| higher_low | 10128 | +0.74% | +1.11% | -0.36% | 51.0% |
| macd_above | 6729 | +0.64% | +1.06% | -0.42% | 50.3% |
| macd_cross | 3638 | +0.86% | +0.93% | -0.08% | 50.7% |
| pattern_broke_out | 3100 | +0.05% | +1.08% | -1.03% | 49.0% |
| pattern_forming | 6227 | +0.53% | +1.10% | -0.56% | 49.6% |
| pullback_8pct | 9051 | +1.52% | +0.41% | +1.11% | 52.6% |
| reclaim_50d | 4695 | +0.66% | +1.00% | -0.34% | 50.9% |
| rising_20d | 8067 | +0.56% | +1.17% | -0.61% | 50.3% |
| rsi14_below_40 | 3768 | +1.26% | +0.84% | +0.42% | 51.6% |
| rsi_divergence | 1216 | +0.83% | +0.93% | -0.09% | 49.5% |
| up_volume | 9813 | +0.68% | +1.15% | -0.47% | 51.3% |
| volume_drying | 5149 | +0.89% | +0.93% | -0.04% | 50.9% |

### Test 2023-2026 (in band, never used to build anything)

| Trait | n with | 63d excess with | without | Difference | Beat SPY with |
|---|---|---|---|---|---|
| below_20d | 12080 | -1.08% | -1.93% | +0.85% | 43.9% |
| below_falling_50d | 9044 | -0.67% | -2.02% | +1.35% | 45.3% |
| fresh_60d_low | 2663 | +0.09% | -1.68% | +1.77% | 46.8% |
| higher_low | 10326 | -1.96% | -1.01% | -0.95% | 40.9% |
| macd_above | 6886 | -1.67% | -1.36% | -0.31% | 41.6% |
| macd_cross | 4234 | -1.05% | -1.56% | +0.51% | 44.3% |
| pattern_broke_out | 3543 | -2.24% | -1.31% | -0.94% | 41.9% |
| pattern_forming | 7486 | -1.38% | -1.50% | +0.13% | 43.1% |
| pullback_8pct | 10038 | -0.73% | -2.09% | +1.36% | 45.1% |
| reclaim_50d | 4847 | -1.37% | -1.48% | +0.11% | 42.6% |
| rising_20d | 7812 | -2.11% | -1.09% | -1.02% | 40.4% |
| rsi14_below_40 | 4680 | -0.59% | -1.70% | +1.11% | 45.8% |
| rsi_divergence | 1683 | +0.13% | -1.59% | +1.72% | 45.2% |
| up_volume | 9805 | -2.00% | -1.01% | -0.99% | 40.9% |
| volume_drying | 5453 | -1.35% | -1.50% | +0.15% | 43.8% |

## Honest limits

- Samples overlap: a 63-session return sampled every 2 sessions counts the same move ~31 times. The non-overlapping IC and top-3 columns, with their t-stats, are the evidence; the rest is description.
- The business-quality screen (margins, growth, ROE) can't be applied point in time, so this is the chart score on large caps near their 200-day, not the exact list.
- Constituents are as of end-2018 (no hindsight), but names acquired since drop out if FMP lacks their history: a small survivorship bias toward names that lasted.
- No costs: these are signal tests, not a strategy.

## Data notes

- C: no usable history (none rows), dropped
- CAT: no usable history (none rows), dropped
- CVS: no usable history (none rows), dropped
- CVX: no usable history (none rows), dropped
- DHR: no usable history (none rows), dropped
- GILD: no usable history (none rows), dropped
- GM: no usable history (none rows), dropped
- GOOGL: no usable history (none rows), dropped
- KO: no usable history (none rows), dropped
- LLY: no usable history (none rows), dropped
- LMT: no usable history (none rows), dropped
- NFLX: no usable history (none rows), dropped
- NKE: no usable history (none rows), dropped
- NVDA: no usable history (none rows), dropped
- SBUX: no usable history (none rows), dropped
- SLB: no usable history (none rows), dropped
- SO: no usable history (none rows), dropped
- VZ: no usable history (none rows), dropped
- WBA: no usable history (none rows), dropped
- WFC: no usable history (none rows), dropped
- ALGN: no usable history (none rows), dropped
- AMAT: no usable history (none rows), dropped
- ASML: no usable history (none rows), dropped
- EA: no usable history (none rows), dropped
- EBAY: no usable history (none rows), dropped
- EXPE: no usable history (none rows), dropped
- JD: no usable history (none rows), dropped
- KLAC: no usable history (none rows), dropped
- LBTYA: no usable history (none rows), dropped
- TTWO: no usable history (none rows), dropped
- UAL: no usable history (none rows), dropped
- ULTA: no usable history (none rows), dropped
