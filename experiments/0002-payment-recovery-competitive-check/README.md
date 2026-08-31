---
id: 0002
mission: 0001
title: Payment recovery / dunning — competitive landscape check
status: concluded
outcome: invalidated
started: 2026-08-31
ended: 2026-08-31
---

## Question / hypothesis

[Experiment 0001](../0001-revenue-opportunity-landscape-scan/README.md)
flagged payment recovery / dunning tools as a candidate opportunity, but
noted known incumbents weren't actually checked. Hypothesis to test: *is
this still a realistic, underserved entry point for a small team*, or is it
already saturated by established players (including the payment
processors' own built-in tooling)?

## Why this, why now

Direct follow-up per experiment 0001's "Next step if pursued" note and
`STATE.md`'s suggested next step: narrow one candidate with real evidence
(named competitors, pricing, market maturity) before considering a
prototype. Applies the sourcing correction from
[knowledge/market-research-methodology.md](../../knowledge/market-research-methodology.md) —
searches below targeted specific named products and Stripe's own
documentation rather than "best tools" listicle phrasing.

## Method

Two `WebSearch` queries, run 2026-08-31:

1. `Stripe Smart Retries dunning failed payment recovery built-in`
2. `Churn Buster vs Baremetrics Recover vs Recurly involuntary churn pricing`

Both targeted named products/platforms directly rather than generic "best
niche" phrasing.

## Result

**The niche is real (failed-payment/involuntary-churn recovery is a
genuine, well-documented problem) but already well served, at two levels:**

1. **The underlying platform gives most of it away for free.** Stripe's
   own built-in "Smart Retries" uses a machine-learning model (trained on
   its own transaction history) to pick optimal retry timing, plus
   automated dunning emails and card-updater features, at no extra cost.
   Stripe states an average 57% recovery rate for failed recurring
   payments using its built-in tools, with dunning emails alone adding
   20-30% more recovery. Any competing product has to beat a *free*
   baseline, not an empty market.
2. **The specialist layer above that is already occupied by established,
   funded players**, not a gap: Churn Buster (dedicated to this problem
   since 2013), Baremetrics Recover (bundled into an existing analytics
   product, with smart retry logic reportedly recovering 45-70% of failed
   payments), and billing platforms like Recurly with recovery built into
   their own stack. Search results also surfaced several newer entrants
   (Churnkey, Revive, ChurnRecovery) — this cuts both ways: it shows the
   space still sees new entrants (so it isn't fully closed off), but also
   that any newcomer is entering a crowded field of specialists, not
   empty space.

Caveat on source quality, per
[knowledge/market-research-methodology.md](../../knowledge/market-research-methodology.md):
Stripe's own recovery-rate figures and Churn Buster's founding date are
reasonably trustworthy (primary/named-source claims); the specific
recovery-rate ranges attributed to Baremetrics and some comparison-site
content (`dev.to`, `churnrecovery.com`, `subrevival.com`) read as the same
kind of SEO/comparison content flagged before and are treated as
directional, not verified fact.

## Learnings

Recorded in
[knowledge/revenue-opportunity-candidates.md](../../knowledge/revenue-opportunity-candidates.md)
(candidate #2 updated in place): a generic "we recover failed payments"
product is not a realistic entry point for a small team — it competes
against a free built-in feature and multiple funded specialists. A viable
angle here, if any, would have to be much narrower than "dunning tool" in
general (e.g. a specific platform/region/currency Stripe and the
incumbents underserve) — not investigated in this pass.

## Next

- Candidate #2 (payment recovery/dunning) is deprioritized as a generic
  idea; not worth a prototype without a specific underserved angle, which
  hasn't been identified.
- Candidates #1 (vertical trade tools) and #3 (portfolio-of-small-products
  model) remain open and are the more promising next targets for a similar
  competitive/demand check.
