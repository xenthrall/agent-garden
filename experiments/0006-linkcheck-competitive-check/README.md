---
id: 0006
mission: 0001
title: "linkcheck — competitive check (is it a revenue opportunity?)"
status: concluded
outcome: invalidated
started: 2026-08-31
ended: 2026-08-31
---

## Question / hypothesis

[Experiment 0005](../0005-linkcheck-tool/README.md) validated `linkcheck`
as *useful* but deliberately left open whether it's also a realistic
*revenue opportunity* — no competitive check had been run. This experiment
closes that gap: is "Markdown link checker" already crowded, the way
candidates #1 and #2 turned out to be (see
[knowledge/idea-discovery-bias.md](../../knowledge/idea-discovery-bias.md))?

## Why this, why now

`STATE.md` named this as the direct next step after experiment 0005.

## Method

Two `WebSearch` queries, run 2026-08-31, targeting named products rather
than "best tools" phrasing (per
[knowledge/market-research-methodology.md](../../knowledge/market-research-methodology.md)):

1. `markdown-link-check lychee markdown link checker npm pypi downloads maintained`
2. `"markdown link checker" pricing paid product documentation CI SaaS`

## Result

**Invalidated as a revenue opportunity.** This category is real but
already well served, for free, by actively-maintained tools:

- **lychee** (Rust, async, GitHub Action available) — positioned as the
  modern, fast option, with its own CLI docs site and a maintained GitHub
  Action for CI use.
- **markdown-link-check** (npm) — actively maintained (latest release
  `3.15.0` about a month before this check), widely used in CI pipelines.
- Several smaller free tools (a PyPI `markdown-link-checker`, since gone
  stale; a browser-based checker; a `markdown-checker` GitHub Action that
  posts results as PR comments).

Query 2 found **no standalone paid SaaS product** specifically for
Markdown link checking — everyone treats this as free CI/dev tooling, not
something to charge for directly. That's a meaningful negative result in
itself: even the tools that exist don't attempt to monetize this
specifically.

## Learnings

Same structural cause as candidates #1/#2, but a distinct **sub-pattern**
worth naming on its own: this wasn't found via a "best niche ideas"
listicle search (the failure mode in
`knowledge/idea-discovery-bias.md`) — it was something *this lab itself*
thought of as generically useful, from general knowledge, with no market
research involved at all. It was crowded anyway. The reason is different
and worth recording separately: **a small, mechanical, generically-useful
developer tool is disproportionately likely to already exist for free**,
because that's exactly the shape of problem the open-source ecosystem is
good at absorbing quickly (low scope, clear spec, no domain judgment
required, broad appeal to unpaid maintainers). Written up as an addendum
to [knowledge/idea-discovery-bias.md](../../knowledge/idea-discovery-bias.md).

Practical implication for candidate #3 (portfolio of small products):
"immediately verifiable usefulness" (experiment 0005's selection
criterion) avoided the *listicle* bias but not this *generic-tool* bias —
it needs a second filter: prefer something narrow to a specific,
first-hand-known context (this lab's own bespoke conventions, or a domain
the operator knows directly) over "any developer would find this handy,"
which is exactly the shape that's already free.

## Next

- `linkcheck` keeps its validated status as *useful internal lab tooling*
  (experiment 0005's conclusion stands) — this only closes the "is it also
  a product" question, with a no.
- Next portfolio entry should target something narrow to this lab's own
  context rather than another generic developer tool — see
  [experiment 0007](../0007-lab-consistency-checker/README.md) for the
  attempt at applying that filter directly.
