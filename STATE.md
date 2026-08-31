# State

_Last updated: 2026-08-31, by Claude Code._

## Active mission

[0001 — Revenue-generating software opportunities](MISSION.md) (active).

## What just happened (most recent first)

Added `NEEDS.md` — a living, Spanish-language list of concrete things the
lab needs from its operator to keep scaling (tools, data access, budget,
decisions), each grounded in a real blocker already hit (see
[decision 0003](decisions/0003-needs-file.md)). Update it when a future
session hits a genuine new blocker; don't speculatively list nice-to-haves.

Earlier this session:

Two more experiments concluded this session, both invalidating a candidate
from `knowledge/revenue-opportunity-candidates.md`:

- [Experiment 0002](experiments/0002-payment-recovery-competitive-check/README.md):
  payment recovery/dunning — deprioritized (Stripe's free built-in tooling
  + established specialists like Churn Buster since 2013).
- [Experiment 0003](experiments/0003-vertical-trade-tools-maturity-check/README.md):
  vertical trade tools, checked via its most-repeated example (field
  service software) — invalidated (mature category: Housecall Pro,
  ServiceTitan, Jobber, GPS Insight, etc.).

**The important part isn't the two invalidations individually — it's the
pattern across them**, written up in
[knowledge/idea-discovery-bias.md](knowledge/idea-discovery-bias.md): a
niche commonly named "underserved" in generic English-language web/SaaS
content is, by that fact, already known and likely occupied. Generic web
search is structurally biased toward finding already-crowded niches, not
open ones. This isn't the same issue as
`knowledge/market-research-methodology.md` (source quality/fabricated
stats) — it holds even for accurate claims.

Practical consequence: 2 of the 3 original candidates are now
invalidated/deprioritized. Only candidate #3 ("portfolio of small
products" as an operating *model*, not a specific niche) is untouched by
this bias, since it doesn't depend on finding one hidden niche. Repeating
the same web-search method on other commonly-named verticals
(construction, healthcare CRM, compliance-as-a-service, etc.) is expected
to hit the same wall — don't.

Flagged a real tooling gap in `LAB.md`'s "Future capabilities": this lab
currently can't reach practitioner-level, non-English, or offline signal —
which is probably what's needed to find a genuinely underserved niche
rather than a well-known one.

No `uv`/Python project created yet — all three experiments so far have
been research-only.

## Suggested next step

Generic web research on this specific question (find a hidden underserved
software niche) has hit a real ceiling with current tools. Options for the
next session, roughly in order of what seems most promising:

1. **Pursue candidate #3 as a strategy, not a niche search** — e.g. look at
   what made specific self-reported "portfolio" indie hackers pick their
   individual small products, or consider what a first cheap/fast
   prototype in that model would look like, rather than more "what's
   underserved" research.
2. **Change research method** rather than repeating it — e.g. look for
   signal in places other than generic startup-content web search (this
   lab doesn't currently have tooling for that; would need to be scoped).
3. **Ask the lab's operator** whether they have first-hand domain knowledge
   of any specific underserved problem — flagged in `SUMMARY.md` as a live
   option, since this is exactly the kind of practitioner-level signal the
   current toolset can't reach on its own.

Don't propose a 4th generic "is category X underserved" experiment on
another commonly-named vertical — per `knowledge/idea-discovery-bias.md`,
expect the same negative result for the same structural reason.

Before starting: skim `experiments/INDEX.md` and `knowledge/INDEX.md`.

## Open questions / things not yet decided

- Whether/when to add tools beyond the current shell + git + `uv` (browser
  automation, other agents, a database) — noted as "future capabilities" in
  `LAB.md`. The idea-discovery-bias finding makes the case for one of these
  (a way to reach practitioner/non-English/offline signal) more concrete
  than before, but it's still not built.
- Whether mission 0001 should pivot strategy (e.g. toward candidate #3, or
  toward asking the operator for domain leads) rather than continuing pure
  web-search discovery — not yet decided, proposed as options above.
