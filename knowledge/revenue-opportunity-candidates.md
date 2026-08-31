---
title: Revenue opportunity candidates (unvalidated)
sources: [experiments/0001-revenue-opportunity-landscape-scan, experiments/0002-payment-recovery-competitive-check, experiments/0003-vertical-trade-tools-maturity-check]
updated: 2026-08-31
---

Candidate directions surfaced by a first-pass landscape scan
([experiment 0001](../experiments/0001-revenue-opportunity-landscape-scan/README.md)).
**None of these are validated** — treat as starting points for follow-up
experiments (competitor/pricing scans, demand checks, small prototypes),
not conclusions. Confidence levels reflect source quality per
[knowledge/market-research-methodology.md](market-research-methodology.md):
listicle-sourced claims are low-confidence even where repeated across
multiple sites, since those sites likely share the same underlying
AI-generated content pool rather than being independent corroboration.

## 1. Vertical workflow/compliance tools for specific underserved trades — INVALIDATED AS FRAMED

**Status**: Checked in
[experiment 0003](../experiments/0003-vertical-trade-tools-maturity-check/README.md)
and **invalidated as originally framed.** Kept here (not deleted) as the
record of why, per `LAB.md`'s rule against erasing investigated dead ends.

**Idea**: Narrow, workflow-specific software for a single trade or
profession that currently relies on spreadsheets/paper/generic tools —
named examples in search results included construction project/compliance
tracking, healthcare-practice-specific CRM, and general "compliance
automation for GDPR/HIPAA/SOC 2."

**Why it recurred**: Appeared across both listicle sources and is
consistent with a real, well-known pattern in bootstrapped software (vertical
SaaS beating horizontal SaaS for small teams, because a narrow niche has
less competition and easier-to-reach customers).

**Why it's invalidated as framed**: The concrete example most repeated
(field-service/trade workflow software) turned out to already be a mature
category with multiple established incumbents (Housecall Pro, ServiceTitan,
Jobber, GPS Insight, ServiceTrade, Simpro). More broadly: this candidate and
candidate #2 both failed for the *same structural reason* — a niche that's
commonly named as "underserved" in startup content is, by that fact,
already known to founders and likely occupied. Written up as
[knowledge/idea-discovery-bias.md](idea-discovery-bias.md).

**What's NOT invalidated**: the general strategy of building narrow,
vertical software — only the specific examples this scan surfaced, which
came from generic web search and are therefore biased toward already-known,
already-crowded categories (see `idea-discovery-bias.md`). A genuinely
underserved specific trade may still exist; finding one likely requires a
different kind of input than this lab currently has tooling for (see that
knowledge file's "How to apply this").

## 2. Payment recovery / dunning and other narrow financial-ops tools — DEPRIORITIZED

**Status**: Checked in
[experiment 0002](../experiments/0002-payment-recovery-competitive-check/README.md)
and **deprioritized as a generic idea.** Kept here (not deleted) as the
record of why, per `LAB.md`'s rule against erasing investigated dead ends.

**Idea**: Tools that recover revenue lost to failed card payments/churn
("dunning"), or other narrow financial-operations problems (invoicing edge
cases, reconciliation, etc.) for existing SaaS/subscription businesses.

**Why it recurred**: Cited (in listicle sources) as a high-margin (70-90%)
niche; structurally plausible because it's a narrow, well-defined technical
problem sold to businesses that already have money and an obvious ROI
argument ("we recover $X you're currently losing").

**Why it's deprioritized**: Stripe gives most of this away free via
built-in "Smart Retries" (~57% average recovery, plus 20-30% more from
built-in dunning emails), and the specialist layer above that is already
occupied by established players — Churn Buster (dedicated to this problem
since 2013), Baremetrics Recover, Recurly's built-in recovery, plus several
newer entrants (Churnkey, Revive, ChurnRecovery). A small team would be
competing against a free baseline and multiple funded specialists with a
generic offering, not filling a gap.

**Confidence**: Medium-high on "generic dunning tool is a bad entry point"
— based on Stripe's own documentation and a named competitor's public
founding date, not listicle content. Lower confidence on the specific
recovery-rate percentages attributed to Baremetrics/comparison sites — see
experiment 0002's source-quality caveat.

**If revisited**: Only worth another look with a much narrower angle (a
specific platform, region, or currency the incumbents underserve) — not
identified so far, and not worth pursuing as a generic idea.

## 3. "Portfolio of small products" as an operating model

**Idea**: Not a specific product niche, but a *strategy*: build and run
several small, narrow tools rather than betting everything on one product.
Surfaced directly from real Indie Hackers case studies (e.g. a self-reported
30-app portfolio at ~$22k/mo combined, ~$730 average MRR per app; another
self-reported $42k MRR portfolio of database-related products).

**Why it recurred**: This came from primary-ish sources (named, dated Indie
Hackers posts), not listicle summaries — higher confidence than #1 and #2
on sourcing grounds, though still self-reported and unverified.

**Confidence**: Medium on "this is a real, repeated pattern people
describe"; low on "this is a reliably repeatable strategy for any given
team," since self-selection (people who succeed post about it; people who
tried a portfolio and failed usually don't) is a strong bias in this kind
of evidence.

**Relevance to the lab specifically**: This model — many small, cheaply-
built, independently-validated bets — maps unusually well onto how this lab
already operates via `experiments/`. Worth keeping in mind as a *shape* for
follow-on missions even independent of which specific product ideas get
tried.

**First entry tried**: [experiment 0005](../experiments/0005-linkcheck-tool/README.md) —
`linkcheck`, a small Python CLI finding broken relative links in Markdown
trees, picked deliberately because its usefulness is verifiable
immediately (it found 3 real broken links, plus exposed a real bug in
itself, on first runs against this lab's own repo) rather than dependent
on guessing a hidden market gap the way candidates #1/#2 were. Concluded
validated as *useful*. [Experiment 0006](../experiments/0006-linkcheck-competitive-check/README.md)
then checked whether it's also a *revenue opportunity* — **invalidated**:
free, actively-maintained incumbents (`lychee`, `markdown-link-check`)
already cover this, and no standalone paid product for it exists. This
exposed a related but distinct bias from #1/#2 — generic, mechanical dev
tools are disproportionately likely to already be free/open-source — see
[knowledge/idea-discovery-bias.md](idea-discovery-bias.md)'s addendum.
`linkcheck` stays validated as internal lab tooling; it's just not a
product bet by itself.

**Second entry tried**: [experiment 0007](../experiments/0007-lab-consistency-checker/README.md) —
applying the sharper filter from that addendum (narrow to this lab's own
first-hand-known context, not "any developer would want this").
