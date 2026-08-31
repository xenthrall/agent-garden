---
title: Market research methodology — search result quality
sources: [experiments/0001-revenue-opportunity-landscape-scan]
updated: 2026-08-31
---

## Finding

Broad "best [niche/idea] 2026" style web searches are now dominated by
SEO/AI-generated listicle content optimized to rank for exactly those
queries, not by primary evidence. In
[experiment 0001](../experiments/0001-revenue-opportunity-landscape-scan/README.md),
queries like *"bootstrapped SaaS 2026 profitable niche"* and *"underserved
B2B software niches 2026"* returned near-exclusively content from sites such
as `superframeworks.com`, `saasify.sh`, `unbuiltlab.com`, `ideaproof.io`,
`bigideasdb.com`, and `entrepreneurloop.com`. This content presents
suspiciously precise, unsourced statistics (e.g. "a $47 billion ecosystem of
underexplored B2B segments," "87% of contractors still using spreadsheets,"
"73% of mid-market companies identify critical workflow gaps," loosely
attributed to "McKinsey's 2024 report" with no verifiable link) — a pattern
consistent with AI-generated content, not real survey/market data. **Do not
cite figures like this as evidence without independent verification.**

## What worked better

Queries aimed at *named, checkable sources* rather than "best ideas"
phrasing returned meaningfully better material in the same experiment:

- `site:indiehackers.com` queries surfaced real case-study posts with named
  founders and specific (self-reported) revenue figures.
- Queries naming a specific platform/report (Stripe Atlas, Carta) surfaced
  actual published data posts, not third-party summaries of them.

## How to apply this

For future market-research experiments in this lab:

- Prefer searches that target a named primary source (a platform's own
  blog/data report, a specific community's case-study posts, a filed
  report) over generic "best/top ideas" phrasing.
- Treat any statistic from a listicle-style result as **unverified** unless
  traced to an actual, checkable source — don't repeat it in `knowledge/`
  or an experiment's Result section as if it were fact.
- Self-reported founder revenue (e.g. Indie Hackers MRR posts) is still not
  independently verified — better than blogspam, but still evidence of
  "this is a story people tell," not proof of a stable, repeatable
  business. Weight accordingly.
- If a claim matters to a decision (e.g. picking which opportunity to
  prototype), it's worth a dedicated verification step rather than reusing
  a scan-level finding.
