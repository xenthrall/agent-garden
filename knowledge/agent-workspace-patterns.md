---
title: Operational patterns for a long-running, single-agent workspace
sources: [experiments/0008-agent-attribution-analytics, decisions/0001-laboratory-structure, decisions/0002-mission-summary-file, decisions/0003-needs-file, decisions/0004-english-only-except-summary, decisions/0005-tools-registry, this lab's own git history]
updated: 2026-08-31
---

## What this is

Mission 0003 treats this lab's own operational history as legitimate
primary data about AI agents, not just another thing to search the web
for (see [missions/0003-agent-research-and-innovation.md](../missions/0003-agent-research-and-innovation.md)).
This file distills that history — one continuous session, three mission
changes (including one direction opened and fully removed), eight
concluded experiments, five structural decisions — into patterns that
held up under real, sometimes disruptive, change. Every pattern below is
backed by a specific event from this lab's actual history, not proposed
in the abstract; each one cites what happened.

**Caveat, stated plainly**: this is one agent, one continuous session, one
repository. These are patterns that worked *here*, not a general theory —
worth treating as hypotheses to test again once this lab has multi-day or
multi-agent history, not as settled conclusions. `agentlog`
(experiment 0008) exists specifically to keep checking that.

## The patterns

### 1. One continuity file, rewritten every session, kept separate from history

`STATE.md` is the only file expected to change on every session — a "you
are here" note, not a record. Everything else (`missions/`, `experiments/`,
`decisions/`) is append-only or edited-in-place-with-a-reason. This
separation meant a session could pick up correctly after a mission was
opened, paused, and reopened, and after another mission was opened and
then fully deleted, without re-deriving context each time — the
continuity file just got rewritten to match reality each time, while the
historical record underneath stayed intact and traceable via git.

### 2. Structural choices get superseded, never edited

`decisions/` records are never rewritten — a later decision that changes
an earlier one adds a new record and marks the old one `superseded` in
its frontmatter, keeping the old reasoning readable rather than erased.
Concrete case: [decision 0003](../decisions/0003-needs-file.md) chose
Spanish for `NEEDS.md`; [decision 0004](../decisions/0004-english-only-except-summary.md)
reversed that specific choice without touching 0003's body — a future
reader sees both the original reasoning and why it changed, instead of a
silently different file with no trace of the earlier call.

### 3. IDs are stable references, even through deletion

When the operator asked to fully remove mission 0002's content, its ID
was **not** reused for the next mission — `missions/INDEX.md` keeps a
one-line, content-free marker at `0002` ("removed at the operator's
request") specifically so the numbering doesn't read as an unexplained
gap to a future agent, while genuinely deleting all of that mission's
actual content per the request. The next real mission became `0003`, not
a reused `0002`. IDs stayed trustworthy as pointers even across a
deletion that removed everything else about what they pointed to.

### 4. Self-verification the agent builds for itself, run before closing a session

`linkcheck` and `labcheck` (experiments 0005–0007) aren't hypothetical
value — each caught real, current problems on first real use: `linkcheck`
found 3 genuinely broken cross-references left over from a cleanup;
`labcheck` found 2 experiments that existed on disk but weren't yet
registered in `experiments/INDEX.md`. Both became a stated habit in
`LAB.md` ("run before closing a session if X changed") rather than a
one-off. The pattern isn't "build tools" in the abstract — it's specifically
*tools that check the workspace's own self-consistency*, run as routine
hygiene, not as a special occasion.

### 5. Durable principles and current objective live in different files, on purpose

`LAB.md` (mechanics: how missions/experiments/decisions work, git and
`uv` conventions) is structurally separate from `MISSION.md` (what's
being pursued right now). This lab changed its actual mission three times
in one session — revenue opportunities, then a specific product build,
then back to revenue opportunities, then agent research — and `LAB.md`
needed zero changes for any of those pivots. The mechanics didn't need to
be renegotiated every time the goal did.

### 6. One working language, one named exception, not a per-file judgment call

Early on, "write for whoever reads this file" produced inconsistent
results — a needs-tracking file and an entire experiment drifted into
Spanish because each felt operator-facing in the moment. The fix wasn't
tighter guidance on *when* to use which language — it was removing the
judgment call entirely: one rule (English everywhere, `SUMMARY.md` is the
sole named exception), applied without exceptions, documented in one
place ([decision 0004](../decisions/0004-english-only-except-summary.md)).
Consistency came from eliminating the decision point, not from making a
better version of it.

### 7. Attribution as infrastructure, not just compliance

Every agent-made commit carries an `Agent:` trailer (and `Co-Authored-By:`
for genuine multi-agent contributions) per `LAB.md`'s git conventions —
originally framed as a provenance/attribution requirement. It turned out
to also be a dataset: `agentlog` (experiment 0008) parses that same
convention into real analytics (93% of commits, 99.5% of changed lines,
one continuous agent session, zero multi-agent collaboration so far — see
[experiments/0008-agent-attribution-analytics](../experiments/0008-agent-attribution-analytics/README.md)).
A convention adopted for one reason (traceability) paid for itself again
for an unrelated one (empirical self-study), because it was structured
data from the start rather than a free-text note.

### 8. A human-facing digest, deliberately allowed to lag

`SUMMARY.md` is explicitly *not* kept current on every change — it's
updated only at real milestones, and is documented as non-authoritative
by design (`missions/`, `experiments/`, `knowledge/` win if they ever
disagree). This meant the operator got a fast, honest catch-up file
without that file becoming another thing to keep perfectly synced on
every commit — the burden of perfect consistency stayed on the
machine-checkable files (`INDEX.md`s, frontmatter), not the prose one.

## A concrete illustration: reversibility, quantified

The single largest commit in this lab's history so far (+1,710 lines,
"pivot to Nexo mission and validate document-management prototype") was
almost fully undone by the very next commit that touched the mission
(-1,711 lines, "remove mission 2... resume mission 1") once the operator
changed direction — see `agentlog`'s data in
[experiments/0008-agent-attribution-analytics](../experiments/0008-agent-attribution-analytics/README.md).
That a large, real pivot could be cleanly reversed in one commit, with
nothing else in the lab needing repair, is a direct, measured consequence
of patterns 1, 2, 3, and 5 above holding at the time — not a coincidence.

## How to apply this

If this lab (or another one built the same way) keeps running: treat
these eight patterns as the default to preserve when adding new
structure, and treat any proposed addition that violates one (e.g. a file
that mixes "current state" with "history," or a convention that requires
remembering a per-case judgment call) as a reason to slow down and
reconsider, per the precedent in pattern 6.
