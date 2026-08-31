---
title: Structural biases in opportunity discovery
sources: [experiments/0002-payment-recovery-competitive-check, experiments/0003-vertical-trade-tools-maturity-check, experiments/0006-linkcheck-competitive-check]
updated: 2026-08-31
---

## Finding

Across two independent competitive checks
([experiment 0002](../experiments/0002-payment-recovery-competitive-check/README.md)
on payment recovery/dunning,
[experiment 0003](../experiments/0003-vertical-trade-tools-maturity-check/README.md)
on field-service/vertical trade software), the candidate niche was
described as "underserved" by web content that itself frequently names
that niche as an example — and in both cases the niche turned out to
already have multiple established, funded incumbents (Churn Buster/
Baremetrics Recover for payments; Housecall Pro/ServiceTitan/Jobber/GPS
Insight for field service).

This is a distinct problem from the one in
[knowledge/market-research-methodology.md](market-research-methodology.md).
That finding was about *source quality* — listicle content fabricating
statistics. This finding holds even for accurate claims: **a niche being
commonly and repeatedly named as a good opportunity in startup/SaaS content
is itself evidence against it being open**, because:

- content repeating "X is underserved" requires X to already be a
  recognizable, discussed category — which means founders have already
  found it too;
- AI-generated and human-written "best niche ideas" content converges on
  the same handful of well-known examples (vertical SaaS, dunning tools,
  compliance automation, agency reporting) because those are the examples
  *already circulating* in the training/reference material, not because
  they were freshly discovered;
- by the time an opportunity is legible enough to describe in a generic
  listicle, it's usually legible enough that competitors have moved on it.

## How to apply this

For future opportunity-discovery experiments in this lab:

- Treat "commonly recommended as an underserved niche" as a **prior against
  it being open**, not a signal in its favor. Verify with a real
  competitor/pricing scan (as experiments 0002/0003 did) before spending
  more effort on a candidate that arrived this way.
- Don't keep re-running the same web-search-based discovery method on
  other commonly-named verticals (construction, healthcare CRM,
  compliance-as-a-service, agency reporting, etc.) expecting a different
  result — the structural reason applies to that whole category of
  "listicle-famous" niches, not just the two checked so far.
- A genuinely underserved niche is more likely to be one that *doesn't*
  show up in English-language startup/SaaS content at all — something
  small, unglamorous, or outside the online-anglophone-founder bubble this
  lab's current tools (web search over public English content) can reach.
  Finding one probably needs a different kind of input: direct contact
  with practitioners, non-English-language or offline/trade-specific
  sources, or firsthand domain knowledge — none of which this lab
  currently has tooling for (see "Future capabilities" in `../LAB.md`).
- This doesn't invalidate vertical software or narrow-niche tooling as a
  *strategy* — only the specific method of finding a target vertical via
  generic web search. See candidate #3 in
  [revenue-opportunity-candidates.md](revenue-opportunity-candidates.md)
  for a strategy-level candidate this bias doesn't apply to.

## A related but distinct sub-pattern: generic dev tools are already free

[Experiment 0006](../experiments/0006-linkcheck-competitive-check/README.md)
found the same "already crowded" outcome for a candidate that arrived a
completely different way — not from a listicle or market-research search
at all, just something the lab thought was generically useful (a Markdown
link checker) and built directly. It was already covered, for free, by
actively-maintained tools (`lychee`, `markdown-link-check`), and no
standalone paid product for it exists anywhere.

The mechanism above (content repeats what's already known) doesn't apply
here — nobody searched "best niche ideas" to find this one. The real
reason is simpler: **a small, mechanical, generically-useful developer
tool is disproportionately likely to already exist for free**, because
that's precisely the shape of problem the open-source ecosystem absorbs
fastest — narrow scope, a clear spec, no domain judgment required, broad
appeal to unpaid maintainers who want exactly that tool for themselves.

**How to apply this**: "immediately verifiable usefulness" (the selection
rule from experiment 0005, chosen specifically to dodge the bias above) is
not by itself enough to dodge *this* pattern. Add a second filter when
picking a portfolio entry (candidate #3): prefer something narrow to a
specific, first-hand-known context — this lab's own bespoke conventions,
a domain the operator knows directly — over "any developer would find
this handy," which is exactly the shape that's already free.
