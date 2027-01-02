# Apify B2B Intelligence Starter

Zero-proxy B2B intelligence and AI-agent data pipelines built on five live [Apify Store](https://apify.com/spinodehong) Actors: ATS hiring signals, App Store ASO, website tech-stack detection, public tenders, and Shopify catalog monitoring.

All five Actors read **public** data sources (public ATS job boards, Apple's public App Store APIs, public website files, official government procurement APIs, and public Shopify `/products.json` feeds). They need **no proxies and no third-party API keys**. Live API requests need an Apify token. Each Actor charges for billable results and for each start, even when no results are returned.

> Deep dive on DEV.to: [5 zero-proxy public data pipelines for AI agents & B2B intelligence (ATS, ASO, tech stack, tenders)](https://dev.to/spinodehong/5-zero-proxy-public-data-pipelines-for-ai-agents-b2b-intelligence-ats-aso-tech-stack-tenders-3hg2)

**Did a Workday posting close?** Two fictional checks each returned 25 rows. One repeated a job path and missed posting 21. [Check your answer here](#did-the-job-really-close) without an account or download, or [try the offline exercise (.zip)](https://github.com/spinodehong-web/apify-b2b-intelligence-starter/raw/refs/heads/main/examples/Workday-posting-21.zip). Unzip it and open `Workday-posting-21.html`.

<details>
<summary>Workday still shows 25 jobs. Did one close?</summary>

Two complete checks share 24 references. Reference 21 disappeared and 991 appeared. Report both observations. Ask whether the employer edited one advert or closed one vacancy and opened another. A changed reference can trigger both alerts in the live tracker.

[Try four fictional cases offline (.zip)](https://github.com/spinodehong-web/apify-b2b-intelligence-starter/raw/refs/heads/main/examples/Workday-reference-demo.zip). Unzip it and open `Workday-reference-demo.html`. No account or live run is needed.

</details>

For a free preview, open [Input → JSON example](https://apify.com/spinodehong/company-hiring-signals-ats/input-schema). The [live starter request](#curl) returns up to one open job each from Greenhouse and Lever with tracking off. Two billable rows cost $0.008 plus a start fee.

## How to track hiring trends by company

A fictional Greenhouse board has 11 open jobs on both Monday and Friday. Did hiring activity change?

<details>
<summary>Compare engineering and sales openings</summary>

Engineering went from 8 to 7 and sales went from 3 to 4. One posting disappeared and another appeared. A failed check on Wednesday tells us nothing about closures. Compare the two complete checks. These counts alone cannot tell us how many people were hired.

</details>

[Preview the prefilled Greenhouse setup](https://apify.com/spinodehong/company-hiring-signals-ats/examples/track-greenhouse-hiring-trends-by-company) for free. Live checks are billed separately. The Jobs view shows at most one open posting. For board totals, open Company hiring summaries. Compare two successful checks. If a department drops out of the top five, its count is unknown.

[Try the offline calculator](#would-faster-job-alerts-help) with 25 billable rows once a day. At $0.004 per row, 30 days cost $3 in row fees plus start charges. Unchanged rows can count again.

## How to read Workday hiring trends

A fictional Workday board has 25 postings, five in Boston. You paste a link filtered to Boston and set `maxJobsPerCompany` to `1`. Does the company summary show 1, 5 or 25?

<details>
<summary>Check the count and see what happens if page two fails</summary>

**25.** The tracker reads the whole board. The location filter in the URL does not carry over. The limit controls open job rows. A single row cannot tell you whether a particular posting is still open.

In our offline test, page two failed after 20 results. We kept the last complete count of 25 and treated the current count as unknown. When all 25 returned, none appeared new. The next complete check found 24. One ID was missing. Check the application page before reporting a closure.

</details>

[Download the offline Workday closed jobs tracker demo (.zip)](https://github.com/spinodehong-web/apify-b2b-intelligence-starter/raw/refs/heads/main/examples/Workday-trial.zip). Unzip it and open `Workday-trial.html`. If page five fails after 80 of 345 fictional jobs, should you flag 265 closures? Try the failed check and the recovery. You can also test a failure on page one and prepare input for your own public board. The file checks the URL format locally and never starts a run.

[Read the sample Workday hiring report](examples/Workday-monthly-brief.md) to see how engineering gained an opening and sales lost one while the total stayed at 25.

[Preview the input](https://apify.com/spinodehong/company-hiring-signals-ats/input-schema) for free. For a live comparison, replace both starter entries with one public Workday board URL, turn on `trackChanges` and `includeClosedJobs`, and reuse the same snapshot store. Keep the one-row limit. Compare `openJobs` in `COMPANY_SUMMARIES` across complete checks. Two checks with one billable row each cost $0.008 plus start charges.

## Did the job really close?

Yesterday’s list had A, B and C. Today you see A and B. What should your hiring alert say?

<details>
<summary>Page two timed out</summary>

Retry. Keep the last complete list and suppress the closure alert for C.
</details>

<details>
<summary>All three jobs returned on retry</summary>

No change. C was already on the saved list, so it should not trigger a new-job alert.
</details>

<details>
<summary>A complete check found only A and B</summary>

C is missing from the board. Verify the original application link before reporting that hiring ended.
</details>

<details>
<summary>Workday returned 25 rows. Did posting 21 close?</summary>

Two Data Engineer postings in London had different IDs. Page two repeated posting 20 and skipped posting 21. The count still matched, but only 24 paths were distinct. Keep the last complete list. When all 25 IDs returned in our offline test, none triggered a new-job alert.

[Try the duplicate posting exercise (.zip)](https://github.com/spinodehong-web/apify-b2b-intelligence-starter/raw/refs/heads/main/examples/Workday-posting-21.zip). Unzip it and open `Workday-posting-21.html`. Pick one of three actions. The exercise uses fictional jobs and needs no account or live run.

</details>

[Try the Workday version offline (.zip)](https://github.com/spinodehong-web/apify-b2b-intelligence-starter/raw/refs/heads/main/examples/Workday-trial.zip). Unzip it and open `Workday-trial.html`. Choose **345 jobs · Page 5**, then **3 · Recovered**. The 265 unchecked postings trigger no closure alerts. When they return, none look new. This example uses fictional jobs and needs no account or live run.

[Get the offline demo](examples/Greenhouse-closure-check.html) via **Download raw file**, then open the saved HTML in your browser. It uses fictional jobs and makes no requests when you switch outcomes. [Try the spreadsheet or preview the Greenhouse input](#quickstart). Live runs are billed separately.

## Would faster job alerts help?

A “backend” title filter skips Software Engineer II and keeps Principal Backend Engineer. Which one fits a mid-level Python developer?

<details>
<summary>Check the match and compare alert times</summary>

The first description mentions Python backend work. The second role is too senior. For jobs you would apply to, compare when each alert arrived for the same employer and job ID. Count jobs seen by only one source separately.

</details>

[Open the offline alert and cost demo](examples/Backend-alert-check.html), choose **Download raw file**, then open the saved HTML in your browser. Try changing 60 billable rows per check from daily to hourly. Unchanged open jobs can be billed again. The demo uses fictional data, sends no alerts and starts no live runs. [Check current pricing](https://apify.com/spinodehong/company-hiring-signals-ats/pricing) before running.

## The Actors

| Actor | What it returns | Main input fields | Billing event | Price |
| --- | --- | --- | --- | --- |
| [Company Hiring Signals (ATS)](https://apify.com/spinodehong/company-hiring-signals-ats) | Live job postings from Greenhouse, Lever, Ashby, Workday and other ATS boards, with `changeType` (snapshot / baseline / new / changed / unchanged / closed), salaries, skills, departments, plus per-company hiring summaries | `companies` (required), `titleKeywords`, `departmentGroups`, `remoteOnly`, `postedWithinDays`, `maxJobsPerCompany`, `trackChanges` | `job-result` | $4.00 / 1,000 jobs |
| [App Store ASO Intelligence](https://apify.com/spinodehong/app-store-aso-intelligence) | Keyword search rankings, tracked-app ranks with rank changes since the last run, top charts, and app metadata (ratings, versions, price) per country | `keywords`, `apps`, `countries`, `maxResultsPerKeyword`, `charts`, `chartGenre`, `chartLimit`, `trackChanges` | `app-intel` | $3.00 / 1,000 rows |
| [Website Tech Stack Detector](https://apify.com/spinodehong/website-tech-stack-detector) | Detected technologies (CDN/hosting, JS frameworks, CMS, analytics, payments, CRM, pixels, auth, monitoring), `llms.txt` / AI-bot rules, `security.txt`, sitemaps, AI-readiness score, and stack changes between runs | `domains`, `checkAuxiliaryFiles`, `maxConcurrency`, `requestTimeoutMs`, `trackChanges` | `domain-profile` | $5.00 / 1,000 domains |
| [Public Tenders & Procurement Intel](https://apify.com/spinodehong/public-tenders-procurement-intel) | Live public tenders and federal grant notices from UK Contracts Finder, EU TED and US Grants.gov, with buyer, country, deadline, estimated value, category codes, and new-notice flags | `sources`, `keywords`, `countries`, `cpvPrefixes`, `daysBack`, `minValue`, `maxResultsPerSource`, `onlyNew` | `tender-result` | $5.00 / 1,000 tenders |
| [Shopify Store Catalog Monitor](https://apify.com/spinodehong/shopify-store-catalog-monitor) | Product catalogs with prices, compare-at prices, discounts, variant stock, and change events (price drops, restocks, out-of-stock, new launches) between runs | `stores`, `maxProductsPerStore`, `searchKeyword`, `onlyInStock`, `onlyChanges`, `trackChanges` | `product-result` | $2.00 / 1,000 products |

Prices are the Apify Store list prices at the time of writing and can change; the Actor page is always authoritative. Apify may add a small default Actor-start charge.

## Quickstart

**Preview Greenhouse jobs in Google Sheets**

To check your columns without running anything, try this fictional row:

`companyName, title, department, location`

`Demo Co, Product Analyst, Analytics, Remote`

[Download the offline workbook (.xlsx)](https://github.com/spinodehong-web/apify-b2b-intelligence-starter/raw/refs/heads/main/examples/Greenhouse-preview.xlsx) to try three fictional job postings. In the Closure test tab, change G9 to `closed`. The result stays `RETRY` because page two failed. No Apify account or live run is needed.

[Open the prefilled Greenhouse example](https://apify.com/spinodehong/company-hiring-signals-ats/examples/preview-greenhouse-jobs-for-google-sheets) to check the fields without copying JSON. Viewing the example costs nothing. Running it is billed separately.

For live data, open [Company Hiring Signals](https://apify.com/spinodehong/company-hiring-signals-ats) and replace the entire JSON input with `{"companies":["greenhouse:stripe"],"maxJobsPerCompany":10,"trackChanges":false,"includeClosedJobs":false,"includeDescription":false}`. Ten billable jobs cost $0.04 plus the Actor start charge. Export as CSV for Google Sheets. This limited sample cannot identify closed jobs.

Get your API token from [Apify Console → Settings → API & Integrations](https://console.apify.com/settings/integrations) and export it. Never commit it.

```bash
export APIFY_TOKEN="your-apify-api-token"
```

Every example below calls the synchronous endpoint, which runs the Actor and returns the default dataset items in one response:

```
POST https://api.apify.com/v2/acts/<owner>~<actor-name>/run-sync-get-dataset-items
Authorization: Bearer $APIFY_TOKEN
Content-Type: application/json
```

### cURL

This live request returns at most one open job per board. Two billable rows cost $0.008 plus the start charge. It leaves saved snapshots untouched. To test closure alerts without a live run, [try the offline Workday demo](#did-the-job-really-close).

**What should I see?** With tracking off, each job has `changeType: "snapshot"` and `firstSeenAt: null`, even on repeat runs. If you get just one row, check `RUN_SUMMARY` in the run’s key-value store before paying for another run. For the other board, `status: "ok"` with `openJobs: 0` means it reported no openings. A failed check leaves the count unknown.

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/acts/spinodehong~company-hiring-signals-ats/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies":["greenhouse:stripe","lever:palantir"],"trackChanges":false,"includeClosedJobs":false,"outputCompanySummaries":false,"includeDescription":false,"maxJobsPerCompany":1}'
```

To try only the hiring tracker, run `bash examples/curl/examples.sh hiring` or use the Node.js or Python command below. The [shell script](examples/curl/examples.sh) runs all five Actors if you omit `hiring`. Each live run is billed separately.

### Node.js (ESM, Node 18+)

```bash
node examples/node/run_actor.mjs company-hiring-signals-ats
```

Uses native `fetch`, no dependencies. See [`examples/node/run_actor.mjs`](examples/node/run_actor.mjs).

### Python 3

```bash
pip install requests
python examples/python/run_actor.py company-hiring-signals-ats
```

See [`examples/python/run_actor.py`](examples/python/run_actor.py).

### MCP (AI agents)

Add the [Apify MCP server](https://docs.apify.com/platform/integrations/mcp) to your MCP client with the five Actors preloaded, so an agent can call them directly:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=actors,docs,spinodehong/company-hiring-signals-ats,spinodehong/app-store-aso-intelligence,spinodehong/website-tech-stack-detector,spinodehong/public-tenders-procurement-intel,spinodehong/shopify-store-catalog-monitor"
    }
  }
}
```

Clients that support remote MCP over OAuth sign in on first use; no token goes in the config. See [`examples/mcp/apify_mcp_config.json`](examples/mcp/apify_mcp_config.json).

For clients that only support stdio, run the server locally (it reads `APIFY_TOKEN` from the environment):

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--tools", "actors,docs,spinodehong/company-hiring-signals-ats,spinodehong/app-store-aso-intelligence,spinodehong/website-tech-stack-detector,spinodehong/public-tenders-procurement-intel,spinodehong/shopify-store-catalog-monitor"],
      "env": { "APIFY_TOKEN": "${APIFY_TOKEN}" }
    }
  }
}
```

## Example inputs

**Company Hiring Signals (ATS) with filters and change tracking**

This larger example saves snapshots and returns up to 150 open job rows across three boards. At $0.004 per row, that costs up to $0.60 plus a start fee. For a smaller first run, use the [two-board example](#curl).

```json
{
  "companies": ["stripe.com", "https://jobs.lever.co/palantir", "https://jobs.ashbyhq.com/openai"],
  "titleKeywords": ["engineer", "machine learning"],
  "departmentGroups": ["Engineering", "Data & AI"],
  "postedWithinDays": 30,
  "maxJobsPerCompany": 50,
  "trackChanges": true
}
```

**App Store ASO Intelligence**
```json
{
  "keywords": ["habit tracker", "streak tracker"],
  "apps": ["6443918070"],
  "countries": ["us", "gb"],
  "maxResultsPerKeyword": 25,
  "charts": ["top-free"],
  "chartGenre": "health-fitness",
  "chartLimit": 25
}
```

**Website Tech Stack Detector**
```json
{
  "domains": ["stripe.com", "linear.app", "notion.so"],
  "checkAuxiliaryFiles": true,
  "trackChanges": true
}
```

**Public Tenders & Procurement Intel**
```json
{
  "sources": ["uk-contracts-finder", "eu-ted", "us-grants-gov"],
  "keywords": ["software", "data analytics"],
  "daysBack": 30,
  "maxResultsPerSource": 25,
  "onlyNew": false
}
```

**Shopify Store Catalog Monitor**
```json
{
  "stores": ["allbirds.com", "gymshark.com"],
  "maxProductsPerStore": 30,
  "onlyChanges": false,
  "trackChanges": true
}
```

## Output highlights

- **Hiring signals**: `companyName`, `title`, `changeType`, `departmentGroup`, `seniority`, `location`, `workplaceType`, `postedAt`, `salaryMin`, `salaryMax`, `salaryCurrency`, `skills`, `jobUrl`, `ats`. Check `RUN_SUMMARY` for failed boards before comparing totals in `COMPANY_SUMMARIES`. Enable `outputCompanySummaries` to also append summaries to the `company-summaries` dataset.
- **ASO**: `rowType`, `keyword`, `country`, `rank`, `previousRank`, `rankChange`, `appId`, `appName`, `developer`, `averageRating`, `ratingCount`, `version`, `appUrl`.
- **Tech stack**: `domain`, `technologies`, `cdnHosting`, `jsFrameworks`, `cms`, `analytics`, `payments`, `hasLlmsTxt`, `aiBotsBlocked`, `aiReadinessScore`, `changeStatus`, `addedTechnologies`, `removedTechnologies`.
- **Tenders**: `source`, `noticeId`, `title`, `buyerName`, `country`, `status`, `publishedAt`, `deadlineAt`, `estimatedValue`, `currency`, `categoryCodes`, `noticeUrl`, `isNew`.
- **Shopify**: `storeDomain`, `title`, `vendor`, `productType`, `minPrice`, `maxPrice`, `compareAtPrice`, `discountPercent`, `inStock`, `changeStatus`, `changeEvents`, `priceDelta`, `productUrl`.

## Change tracking

Each Actor can compare the current run with a snapshot from the previous run (stored in a named key-value store) and label rows as new, changed, or unchanged. Schedule an Actor daily or weekly in Apify to turn it into a signal feed, for example new job openings, rank moves, tech-stack swaps, new tenders, or price drops.

## Repository layout

```
.
├── README.md
├── LICENSE
└── examples/
    ├── curl/examples.sh
    ├── mcp/apify_mcp_config.json
    ├── node/run_actor.mjs
    └── python/run_actor.py
```

## License

[MIT](LICENSE) © 2026 Lucas Hong
