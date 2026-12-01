# Anthropic (ANT) lock-up watch

**Asked for:** Ryan, live turn 2026-11-30: *"alert me when Anthropic does the opening of more private shares that can be sold each time and which seems to be more of a risk due to the amount of share being released so I can be aware and reminded."* He holds ANT in the joint account. Advisory only: the agent never trades the joint account.

**What it is:** a GitHub Actions job (`.github/workflows/ant-lockup-watch.yml`) that runs after every Bottom watch run, so it uses no Claude usage. Engine `ant_lockup.py` (pure), job `ant_lockup_run.py`, schedule `ant_lockup.json`, tests `test_ant_lockup.py`, state `ant_lockup_state.json`, report `ant_lockup_report.md`.

## The schedule, from the prospectus

Source: final prospectus, 424B4, accession 0001628280-26-074944, filed 2026-11-19 ("Shares Eligible for Future Sale", pp. 318-319, and "Underwriting: Lock-Up and Market Standoff Agreements", pp. 331-335). IPO at $83.00 on 2026-11-19 (prospectus dated 2026-11-18); 1,127M Class A shares sold including the underwriters' 147M option, exercised in full (8-K filed 2026-11-25). The 313M Class N shares sold to AMD, Broadcom, Google, Micron, Microsoft, NVIDIA and TSMC in the concurrent private placement are **not** under the lock-up but are restricted securities.

The prospectus table, in its own words (ceilings, millions of Class A + Class N shares):

| Earliest date available for sale | Up to |
|---|---|
| First trading day after the prospectus (Nov 19, 2026): non-founder directors, officers, current and former employees and consultants | 315 |
| 27th day after the prospectus (Dec 15, 2026) | 303 |
| 48th day (Jan 5, 2027) | 303 |
| 62nd day (Jan 19, 2027) | 353 |
| 76th day (Feb 2, 2027) | 353 |
| Second full Nasdaq trading day after the FY2026 annual results release ("FY26 Earnings Release Date") | 1,700 |
| 13th, 27th, 41st, 55th, 69th day after the FY26 Earnings Release Date | 480 each |
| Earlier of the second full trading day after the Q1 2027 results release and the close of the 180th day (May 17, 2027) | 3,000 |
| 34th, 48th, 62nd, 76th day after the Q1 Earnings Release Date | 447 each |
| Second full trading day after the Q2 2027 results release | 558 |
| 27th, 41st, 55th, 69th, 83rd day after the Q2 Earnings Release Date | 502 each |
| Earlier of the second full trading day after the Q3 2027 results release and the close of the 365th day (Nov 18, 2027) | 1,900 |

Who each release belongs to (Underwriting section): employees and non-founder directors/officers get 10% on day one, a further 35% after FY26 results, and the rest at the Q1/180-day date; "certain stockholders" (~2.7B shares) get 6%, 6%, 7%, 7% on days 27/48/62/76, 12.5% after FY26 results, 9.5% on each of five dates after, and the rest at the Q1/180-day date; holders above 0.5% (~8.0B shares) get smaller slices through Q2 2027 and the rest at the Q3/365-day date; the seven co-founders may sell up to 29% at the Q1/180-day date and the rest at the Q3/365-day date. "If any day ... is not a trading day, the applicable Transfer may be made beginning at 6:00 AM Eastern Time on the next trading day."

Other supply the table does not show:
- **Underwriter discretion:** "The representatives, in their joint discretion, may release the lock-up securities described above in whole or in part at any time," and some releases trigger pro rata releases for other holders. The job watches EDGAR for the filings that would accompany one.
- **Hedging from day 195 (2027-06-01):** certain stockholders may hedge up to 20% of their still-locked shares (~719M).
- **Private placement shares (est. 2027-05-20):** our reading of Rule 144's six-month holding period from the 2026-11-20 closing; a resale registration could free them sooner.

## Risk tier

The release's ceiling as a share of what can already trade (IPO shares plus every earlier release): **HIGH** 40% or more, **MEDIUM** 10-40%, **LOW** under 10%. Days of average volume is shown beside it. Two releases are HIGH: the FY26-results release (1.7B, about 62% of what can trade by then) and the Q1-results or 180-day release (3.0B, about 44%, including the founders' first 29%). The four Dec-Feb releases are MEDIUM (15-21%).

Evidence for why size matters: across 1,948 IPO lock-ups from 1988-97, expiry brought a three-day abnormal return of about -1.5% and a permanent ~40% rise in volume, larger when venture capital backed the firm (Field and Hanka, "The Expiration of IPO Share Lockups," *Journal of Finance* 56(2), 2001). Known dates are partly priced in, and the counts are ceilings: holders may sell far less (employees sold less than offered in the April 2026 tender).

## What gets pushed

| Event | When | Priority |
|---|---|---|
| HIGH release | 10, 3, 1 trading sessions before, and on the day | high |
| MEDIUM release | 5, 1 sessions before, and on the day | default |
| LOW release | the session before | low |
| Recap (HIGH/MEDIUM) | 2 sessions after: ANT's move from the prior close vs QQQ | low |
| An earnings date becomes known | the first run that sees it (names every release it sets) | high if it sets a HIGH release |
| New SEC offering or resale registration (S-1, S-3, 424B, FWP) | same day | high |
| Form 144 (an affiliate's notice of a planned sale) | same day | default |
| 8-K (results, or a possible lock-up waiver) | same day | default / low |
| Private-placement and hedging dates | 3 sessions before and on the day | default |

A missed run sends only the latest due reminder, never a stale one. Each notice goes once (`ant_lockup_state.json` `sent`). The first run on master sends one "watch is live" summary.

## Earnings-linked dates

They resolve in this order: `events.<EVENT>.override` in `ant_lockup.json` (set by an interactive session from Anthropic's announcement, with `override_timing` "amc" or "bmo"); an 8-K with Item 2.02 filed inside the event's window (timing from the SEC acceptance time); FMP's earnings calendar (shown as an estimate). The lock-up ignores "flash" or preliminary results, which also file Item 2.02, so a session should confirm a SEC-found date and set the override.

## Running it by hand

- `python3 ant_lockup_run.py --offline --dry --price 106.45 --adv 300` prints the report and any push.
- `--today 2026-12-14` shows what fires that day. Tests: `python3 test_ant_lockup.py`.
- Pushing changes to a `claude/*` branch runs the tests and a dry reading on the runner (no commit, no push to the phone).

## Limits

- Ceilings, not forecasts. The job cannot know how many shares will actually be sold.
- News-wire announcements of early releases (FINRA requires the lead underwriters to announce a release for officers and directors in advance) are not watched; EDGAR filings are.
- The schedule is copied by hand from the prospectus. `test_ant_lockup.py` checks the four fixed dates against the dates the prospectus prints beside them.
- Changing tiers, lead times or the schedule needs a live Ryan turn.
