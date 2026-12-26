#!/usr/bin/env python3
"""Run one of the five B2B intelligence Actors on Apify and print the dataset items.

Requires: pip install requests

    export APIFY_TOKEN="your-apify-api-token"
    python run_actor.py [actor-name]

actor-name is one of:
    company-hiring-signals-ats | app-store-aso-intelligence | website-tech-stack-detector
    public-tenders-procurement-intel | shopify-store-catalog-monitor
"""

import json
import os
import sys

import requests

OWNER = "spinodehong"

# Example inputs. Field names match each Actor's input_schema.json.
INPUTS = {
    "company-hiring-signals-ats": {
        "companies": ["stripe.com", "https://jobs.lever.co/palantir", "https://jobs.ashbyhq.com/openai"],
        "titleKeywords": ["engineer"],
        "departmentGroups": ["Engineering", "Data & AI"],
        "maxJobsPerCompany": 25,
        "trackChanges": True,
    },
    "app-store-aso-intelligence": {
        "keywords": ["habit tracker", "streak tracker"],
        "apps": ["6443918070"],
        "countries": ["us"],
        "maxResultsPerKeyword": 25,
        "charts": ["top-free"],
        "chartGenre": "all",
        "chartLimit": 25,
    },
    "website-tech-stack-detector": {
        "domains": ["stripe.com", "linear.app", "notion.so"],
        "checkAuxiliaryFiles": True,
        "trackChanges": True,
    },
    "public-tenders-procurement-intel": {
        "sources": ["uk-contracts-finder", "eu-ted", "us-grants-gov"],
        "keywords": ["software"],
        "daysBack": 30,
        "maxResultsPerSource": 25,
    },
    "shopify-store-catalog-monitor": {
        "stores": ["allbirds.com", "gymshark.com"],
        "maxProductsPerStore": 30,
        "trackChanges": True,
    },
}


def run_actor(actor_name: str, actor_input: dict, token: str) -> list:
    url = f"https://api.apify.com/v2/acts/{OWNER}~{actor_name}/run-sync-get-dataset-items"
    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json=actor_input,
        timeout=600,
    )
    if not response.ok:
        raise RuntimeError(f"Apify API error {response.status_code}: {response.text[:500]}")
    return response.json()


def main() -> int:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print('Set APIFY_TOKEN first: export APIFY_TOKEN="your-apify-api-token"', file=sys.stderr)
        return 1

    actor_name = sys.argv[1] if len(sys.argv) > 1 else "company-hiring-signals-ats"
    if actor_name not in INPUTS:
        print(f'Unknown actor "{actor_name}". Choose one of: {", ".join(INPUTS)}', file=sys.stderr)
        return 1

    print(f"Running {OWNER}/{actor_name} ...", file=sys.stderr)
    items = run_actor(actor_name, INPUTS[actor_name], token)
    print(f"Got {len(items)} items", file=sys.stderr)
    print(json.dumps(items, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
