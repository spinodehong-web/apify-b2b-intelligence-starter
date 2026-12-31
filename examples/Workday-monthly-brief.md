# Workday hiring report · 25 openings both months. What changed?

A fictional employer had **25 openings in each of two complete checks**. Engineering rose from 20 to 21, while sales fell from 5 to 4. These are job postings. They do not tell us how many people were hired.

[Try the free offline Workday exercise](https://github.com/spinodehong-web/apify-b2b-intelligence-starter#how-to-read-workday-hiring-trends) to see what happens when page two fails. The monthly comparison below uses a separate test with fictional data.

## What changed between checks?

| Posting ID | Previous month | This month | How to report it |
|---|---|---|---|
| 26 | Absent | Software Engineer | New posting |
| 23 | Sales Manager | Senior Sales Manager | Same ID, updated title |
| 25 | Sales Manager | Absent | Missing from a complete check. Verify the application page before announcing a closure. |
| 22 | Sales Manager in Boston | Sales Manager in Chicago | The tracker returned `unchanged`. Compare exported locations by board and ID if moves matter. |

The other 22 postings stayed the same. Between the two complete checks, a request for page two failed. We marked that check **unknown** and kept the previous snapshot. The next successful check compared all 25 current postings with the 25 previously saved.

## Which export do you need?

**For a trend chart**, compare `COMPANY_SUMMARIES` across complete checks. In this test, limiting open rows to one still showed the full count, one new posting, one title change and one missing ID. The exported sample did not include IDs 26 or 23. Workday groups are inferred from job titles.

**For a change log**, keep the trial and reporting snapshot stores separate. Use the same reporting store across dates. Save the full export on each date, including the first one. Rerunning the one-row preview with its limit removed returned 25 open rows and zero new change flags because the preview had already updated its snapshot. A later export cannot replay those flags.

Check each board in `RUN_SUMMARY`. A complete check with zero jobs differs from `fetch-failed` or `not-found`. Report missing boards separately. Check that `limitReached` is false and reconcile the input list with the results. Monthly checks can miss jobs posted and removed between dates.

[Review the Apify input](https://apify.com/spinodehong/company-hiring-signals-ats/input-schema) for free. Live runs are optional and billed separately. At $0.004 per open row, two checks on this fictional board would cost $0.008 for one open row each or $0.20 for all 25 each, plus start charges. Unchanged open rows can count again.
