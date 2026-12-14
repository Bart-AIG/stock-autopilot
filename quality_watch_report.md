# QUALITY @ 200-DAY: scan FAILED today, list and alerts held from 2026-12-11 (5 alerts fired)

As of 2026-12-14T20:35Z. Joint account, advisory only. Monday weekly run, degraded.

## Why the list was not refreshed

The saved scan (`fa8be21e`) returned **0 names** twice. A test without the quality filters showed the scanner covering only **63 stocks above $10B, every one a bank or other financial** (no MSFT, AVGO, MU, ISRG and so on). The scanner's stock list was broken, not the market. Running the normal plan on an empty list would have deleted all 14 managed alerts, so this run:

- kept Friday's 16-name candidate list and all 14 managed 200-day alerts unchanged (no creates, no deletes);
- skipped the slope/financials, news and disruption steps (no new names), the price-target step, the wash-sale rebuild, the watchlist sync and the tracker rebuild. All of them run again on the next run whose scan works.

## Fired since last run (managed 200-day alerts)

| Symbol | Event | Price at trigger | Time (UTC) |
|---|---|---|---|
| TXN | touch: fell below the 200-day | 270.80 | 12-14 16:24 |
| APA | reclaim: back above the 200-day | 40.48 | 12-14 14:49 |
| MU | reclaim: back above the 200-day | 794.60 | 12-14 14:39 |
| WPM | touch: fell below the 200-day | 130.63 | 12-14 14:30 |
| AFRM | reclaim: back above the 200-day (premarket) | 67.29 | 12-14 12:23 |

These are triggers to look at, not buy calls. Each name still needs its own valuation and thesis check. The next working scan moves each fired alert to the other side of the line.

## Re-buy watch

| Symbol | Price | Stage | Signals | Wash-sale |
|---|---|---|---|---|
| COHR | 257.92 | EARLY (unchanged) | above 50-day (+7.6%), below 200-day (-13.1%), MACD above signal, 50-day falling, RSI14 56 | open until 2026-12-24 |

## Reminder: today's joint buys inside wash-sale windows (not tax advice)

Ryan's in-app buys today (2026-12-14, around 15:25Z) of names sold at a loss in the last 30 days (lockouts from `wash_sale_watch.json`, 2026-12-11):

| Buy today | Lockout loss | Lockout clears |
|---|---|---|
| NBIS 12 sh @ 88.61 | -$2,921 (2 sales, last 11-25) | 2026-12-26 |
| APLD 100 sh @ ~10.94 | -$59 (last 11-25) | 2026-12-26 |
| IREN 100 sh @ 12.07 | -$81 (last 11-25) | 2026-12-26 |
| QQQI $5 recurring buy @ 48.01 | -$2,807 (last 11-20) | 2026-12-21 |

In a taxable account a wash sale defers the disallowed loss into the new shares' cost basis. The loss is not gone, but up to the matched share count cannot be deducted this year. He also sold QQQI, GOOGL, META and ANT in full today. Any of those sold at a loss opens a new 30-day lockout. The full wash-sale list is rebuilt on the next run whose scan works. Your 1099 is the authority.

Still standing: the 3-method price-target alerts on GOOGL (388.98), META (842.47) and ANT (140.79), names no longer held, are dropped by the next full price-target run.
