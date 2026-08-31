---
id: 0001
mission: 0001
title: Revenue opportunity landscape scan
status: concluded
outcome: inconclusive
started: 2026-08-31
ended: 2026-08-31
---

## Question / hypothesis

Can a short round of web research surface a small set of *evidence-backed*
candidate revenue opportunities — realistic for a small independent team —
worth investigating further, without falling into the trap of producing a
long list of superficial ideas?

## Why this, why now

First experiment under [mission 0001](../../missions/0001-revenue-opportunities.md).
Its purpose is twofold: (1) start genuinely sourcing candidates rather than
speculating, and (2) exercise the experiment/knowledge/decision mechanism
end-to-end with real content, as a template for future sessions.

## Method

Four `WebSearch` queries, run 2026-08-31:

1. `bootstrapped SaaS 2026 profitable niche indie hackers revenue reports`
2. `underserved B2B software niches 2026 small team opportunity`
3. `"MRR" case study indie hacker 2026 site:indiehackers.com`
4. `state of bootstrapping 2025 2026 report solo founder revenue data`

Queries 1–2 were broad "best niches" style queries. Queries 3–4 deliberately
targeted primary-ish sources (real case studies, platform-published data)
after query 1–2 results turned out to be low-quality — see Result.

## Result

**The research surfaced a data-quality problem before it surfaced any
opportunities**, and that's the most important finding of this experiment.

Queries 1–2 returned almost exclusively listicle content from sites like
`superframeworks.com`, `saasify.sh`, `unbuiltlab.com`, `ideaproof.io`,
`bigideasdb.com`, `entrepreneurloop.com` — content that reads as SEO/AI-
generated blogspam optimized to rank for exactly these search terms. It
cites suspiciously precise, unsourced statistics ("a $47 billion ecosystem
of underexplored B2B segments," "87% of contractors still using
spreadsheets," "73% of mid-market companies identify critical workflow
gaps," attributed loosely to "McKinsey's 2024 report" with no link or
verifiable citation). None of these numbers should be trusted at face
value — full write-up in
[knowledge/market-research-methodology.md](../../knowledge/market-research-methodology.md).

Queries 3–4, aimed at named platforms and real posts instead of "best
ideas" phrasing, returned substantially better material: actual Indie
Hackers case-study posts with named founders and specific (self-reported,
still unverified) MRR figures, plus a Stripe Atlas blog post and a
Carta/Solo Founders report citing incorporation and revenue data across
tens of thousands of companies. These are still not independently
verified, but they're primary or platform-published rather than
listicle-derived, and are treated with more (though not full) confidence.

From the combined results, three candidate opportunity *directions*
(not validated ideas) stood out with the most independent corroboration
across both listicle and primary sources — full detail and sourcing in
[knowledge/revenue-opportunity-candidates.md](../../knowledge/revenue-opportunity-candidates.md):

1. Vertical workflow/compliance tools for specific underserved trades
   (construction, healthcare-adjacent, other paperwork-heavy small
   businesses) rather than horizontal/general-purpose tools.
2. Payment recovery / dunning and other narrow financial-operations tools
   with structurally high margins.
3. Small "portfolio of small products" as a viable model in itself
   (several $10-40k/mo case studies were portfolios of many small apps,
   not one big win) — relevant to *how* a small team might operate, not
   just *what* to build.

None of these are validated — they're candidates worth a follow-up
experiment each (demand check, competition scan, a throwaway prototype),
not conclusions.

## Learnings

Recorded in two knowledge files rather than duplicated here:

- [knowledge/market-research-methodology.md](../../knowledge/market-research-methodology.md) —
  the methodological finding: naive "best niche ideas" web queries are
  now dominated by unreliable synthetic content, and how to route around
  it.
- [knowledge/revenue-opportunity-candidates.md](../../knowledge/revenue-opportunity-candidates.md) —
  the three candidate directions above, with sourcing and confidence
  levels, to be updated as they're investigated further.

## Next

Outcome is `inconclusive` rather than `validated`/`invalidated` because
this was a scan, not a test — it produced candidates and a methodology
correction, not a validated opportunity. Proposed follow-ups (not yet
started, no IDs assigned):

- Pick one candidate direction from `knowledge/revenue-opportunity-candidates.md`
  and run a narrower experiment: real competitor/pricing scan, a search
  for existing tools serving that exact niche, and an estimate of
  addressable market size from a primary source.
- If a specific underserved trade/niche looks promising, consider a small
  throwaway prototype or landing page as the next experiment rather than
  more research — per `LAB.md`'s preference for evidence over speculation.
