#!/usr/bin/env bash
# Copy-pasteable cURL examples for the five B2B intelligence Actors on Apify Store.
#
#   export APIFY_TOKEN="your-apify-api-token"
#   bash examples.sh            # runs all five
#   bash examples.sh tenders    # runs one: hiring | aso | techstack | tenders | shopify
#
# Each call runs the Actor synchronously and returns the default dataset items as JSON.
# Input field names match each Actor's input_schema.json.

set -euo pipefail

if [[ -z "${APIFY_TOKEN:-}" ]]; then
  echo 'Set APIFY_TOKEN first: export APIFY_TOKEN="your-apify-api-token"' >&2
  exit 1
fi

API="https://api.apify.com/v2/acts"
WHICH="${1:-all}"

run() {
  local actor="$1" body="$2"
  echo "== spinodehong/${actor}" >&2
  curl -sS --fail-with-body -X POST "${API}/spinodehong~${actor}/run-sync-get-dataset-items" \
    -H "Authorization: Bearer ${APIFY_TOKEN}" \
    -H "Content-Type: application/json" \
    -d "${body}"
  echo
}

want() { [[ "${WHICH}" == "all" || "${WHICH}" == "$1" ]]; }

# 1. Company Hiring Signals (ATS) - https://apify.com/spinodehong/company-hiring-signals-ats
if want hiring; then
  run "company-hiring-signals-ats" '{
    "companies": ["stripe.com", "https://jobs.lever.co/palantir", "https://jobs.ashbyhq.com/openai"],
    "titleKeywords": ["engineer"],
    "departmentGroups": ["Engineering", "Data & AI"],
    "maxJobsPerCompany": 25,
    "trackChanges": true
  }'
fi

# 2. App Store ASO Intelligence - https://apify.com/spinodehong/app-store-aso-intelligence
if want aso; then
  run "app-store-aso-intelligence" '{
    "keywords": ["habit tracker", "streak tracker"],
    "apps": ["6443918070"],
    "countries": ["us"],
    "maxResultsPerKeyword": 25,
    "charts": ["top-free"],
    "chartGenre": "all",
    "chartLimit": 25
  }'
fi

# 3. Website Tech Stack Detector - https://apify.com/spinodehong/website-tech-stack-detector
if want techstack; then
  run "website-tech-stack-detector" '{
    "domains": ["stripe.com", "linear.app", "notion.so"],
    "checkAuxiliaryFiles": true,
    "trackChanges": true
  }'
fi

# 4. Public Tenders & Procurement Intel - https://apify.com/spinodehong/public-tenders-procurement-intel
if want tenders; then
  run "public-tenders-procurement-intel" '{
    "sources": ["uk-contracts-finder", "eu-ted", "us-grants-gov"],
    "keywords": ["software"],
    "daysBack": 30,
    "maxResultsPerSource": 25
  }'
fi

# 5. Shopify Store Catalog Monitor - https://apify.com/spinodehong/shopify-store-catalog-monitor
if want shopify; then
  run "shopify-store-catalog-monitor" '{
    "stores": ["allbirds.com", "gymshark.com"],
    "maxProductsPerStore": 30,
    "trackChanges": true
  }'
fi
