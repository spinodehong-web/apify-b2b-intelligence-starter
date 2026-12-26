#!/usr/bin/env node
// Run one of the five B2B intelligence Actors on Apify and print the dataset items.
// Requires Node.js 18+ (native fetch). No dependencies.
//
//   export APIFY_TOKEN="your-apify-api-token"
//   node run_actor.mjs [actor-name]
//
// actor-name is one of:
//   company-hiring-signals-ats | app-store-aso-intelligence | website-tech-stack-detector
//   public-tenders-procurement-intel | shopify-store-catalog-monitor

const OWNER = "spinodehong";

// Example inputs. Field names match each Actor's input_schema.json.
const INPUTS = {
  "company-hiring-signals-ats": {
    companies: ["stripe.com", "https://jobs.lever.co/palantir", "https://jobs.ashbyhq.com/openai"],
    titleKeywords: ["engineer"],
    departmentGroups: ["Engineering", "Data & AI"],
    maxJobsPerCompany: 25,
    trackChanges: true,
  },
  "app-store-aso-intelligence": {
    keywords: ["habit tracker", "streak tracker"],
    apps: ["6443918070"],
    countries: ["us"],
    maxResultsPerKeyword: 25,
    charts: ["top-free"],
    chartGenre: "all",
    chartLimit: 25,
  },
  "website-tech-stack-detector": {
    domains: ["stripe.com", "linear.app", "notion.so"],
    checkAuxiliaryFiles: true,
    trackChanges: true,
  },
  "public-tenders-procurement-intel": {
    sources: ["uk-contracts-finder", "eu-ted", "us-grants-gov"],
    keywords: ["software"],
    daysBack: 30,
    maxResultsPerSource: 25,
  },
  "shopify-store-catalog-monitor": {
    stores: ["allbirds.com", "gymshark.com"],
    maxProductsPerStore: 30,
    trackChanges: true,
  },
};

async function runActor(actorName, input, token) {
  const url = `https://api.apify.com/v2/acts/${OWNER}~${actorName}/run-sync-get-dataset-items`;
  const res = await fetch(url, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(input),
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Apify API error ${res.status}: ${text.slice(0, 500)}`);
  }
  return res.json();
}

async function main() {
  const token = process.env.APIFY_TOKEN;
  if (!token) {
    console.error("Set APIFY_TOKEN first: export APIFY_TOKEN=your-apify-api-token");
    process.exit(1);
  }

  const actorName = process.argv[2] ?? "company-hiring-signals-ats";
  const input = INPUTS[actorName];
  if (!input) {
    console.error(`Unknown actor "${actorName}". Choose one of: ${Object.keys(INPUTS).join(", ")}`);
    process.exit(1);
  }

  console.error(`Running ${OWNER}/${actorName} ...`);
  const items = await runActor(actorName, input, token);
  console.error(`Got ${items.length} items`);
  console.log(JSON.stringify(items, null, 2));
}

main().catch((err) => {
  console.error(err.message);
  process.exit(1);
});
