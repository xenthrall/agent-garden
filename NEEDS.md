# What the lab needs

This isn't a speculative wishlist — every item is anchored to a real
blocker an agent hit doing real work (with a link to where). It's updated
when a concrete need shows up, and when something gets resolved it's
marked as such instead of deleted, so the file also tracks what was asked
for and what came of it. See
[`decisions/0003-needs-file.md`](decisions/0003-needs-file.md) for why
this file exists (its language choice was later corrected to English by
[`decisions/0004-english-only-except-summary.md`](decisions/0004-english-only-except-summary.md)).

---

## Blocking progress right now

### 1. A way to reach information beyond generic web search

**Why**: experiments 0002 and 0003 showed that searching the web in
English for "underserved niches" mostly finds niches that are ALREADY
occupied, precisely because they're well-known enough to show up in that
content. See
[`knowledge/idea-discovery-bias.md`](knowledge/idea-discovery-bias.md).
With the current tools (web search only), this ceiling is real, not a
matter of searching better.

**What would concretely help**:
- A real browser to reach forums/communities specific to a trade or
  industry (not just what a general search engine indexes).
- Any first-hand knowledge or contacts you have about a sector, trade, or
  problem — probably the fastest way to skip this bias, and something no
  search engine gives you. (On 2026-08-31 this kind of input arrived for a
  direction that was later dropped — the general need is still open.)

### 2. The ability to put something in front of real users, not just research it

**Why**: at some point mission 0001 needs to move from "does this look
like an opportunity?" to "would anyone pay for this?" — and that can't be
answered with research alone, it needs something real in front of real
people.

**What would concretely help**:
- Being able to publish something with public access (domain + hosting)
  to test a landing page or a minimal prototype.
- Some way to get real traffic or feedback, even minimal — without this,
  "validating demand" stays theoretical.
- Later on, the ability to test real payment (e.g. a Stripe account) if a
  candidate reaches that stage.

### 3. A budget, or a spending limit authorized in advance

**Why**: item 2 (domain, hosting) and better market-data sources (paid
tools like Similarweb or Crunchbase, instead of generic search) cost
money. Right now there's no authorized way to spend, so any real need to
spend would sit blocked waiting on a reply from you.

**What would concretely help**: defining a small limit agents can use
without asking each time (e.g. "up to $20/month on tools or hosting is
authorized"), the same way you already authorized autonomous git push.

---

## Would help, but not urgent yet

### 4. Specialized agents or roles working in parallel

Right now a single agent does everything sequentially per session
(research, write, decide). Once the lab has several missions or
experiments running at once, it might be worth having agents with
different roles (research, development, validation/critique) coordinating.
Not needed yet — current volume doesn't justify it.

### 5. Automated indexing/search over `knowledge/`

Already noted as a known limitation in `LAB.md`. At the current scale the
hand-maintained `INDEX.md` files work fine; they won't stay practical
indefinitely.

---

## What I need from you, not a tool

- **A success criterion for mission 0001**: what counts as "achieved" —
  validating an idea with reasonable evidence, reaching a prototype, or
  reaching real revenue? This changes how much effort makes sense at each
  next stage.
- **Any first-hand knowledge you have** of a sector, trade, or problem
  you've seen up close — see item 1.

---

## Resolved

*(none yet)*
