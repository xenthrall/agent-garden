# State

_Last updated: 2026-08-31, by Claude Code._

## Active mission

**[0002 — Nexo: gestión documental para articulación con la media](MISSION.md)**
(active). [Mission 0001](missions/0001-revenue-opportunities.md) (revenue
opportunities) is **paused**, not concluded — see it for where to resume if
the operator wants to return.

## What just happened (most recent first)

The operator redirected the lab to a concrete product build: **Nexo**, an
educational-management product they're building on their own Laravel
boilerplate ("Atlas", multi-tenant/modular — not in this repo). This
session:

1. Paused mission 0001, opened
   [mission 0002](missions/0002-nexo-articulacion-media.md) with the full
   product context the operator gave (Nexo/Atlas relationship, MVP scope:
   document management for secondary-education articulation, e.g. with
   SENA in Colombia).
2. Researched real SENA articulation document requirements before building
   anything, rather than inventing data —
   [knowledge/sena-articulacion-documentos.md](knowledge/sena-articulacion-documentos.md)
   (a real school's enrollment circular, ~6-8 documents, 3 of them only
   for minors).
3. Built and verified a working prototype —
   [experiment 0004](experiments/0004-nexo-articulacion-prototype/README.md),
   **concluded/validated**: Python (`uv` project) + Streamlit + SQLite, in
   `experiments/0004-nexo-articulacion-prototype/`. Data model: convenio
   (articulation agreement) → configurable required-document types →
   estudiante → per-student document status
   (pendiente/cargado/validado/rechazado). Verified with isolated data-
   logic checks (seeded two different convenios, confirmed the
   minors-only document rule works) and a headless server boot (`curl`
   200, `/_stcore/health` ok, no errors in log) — **not** verified
   visually in a browser, since this lab has no browser tool (see
   `NEEDS.md`).
4. Marked the "conocimiento de dominio" need in `NEEDS.md` partially
   resolved — the operator's domain knowledge is exactly what mission
   0001 was missing to get past the idea-discovery bias.

## How to run the prototype

```
cd experiments/0004-nexo-articulacion-prototype
uv run streamlit run app.py
```

First run creates `data/nexo_prototype.db` (SQLite, gitignored) seeded
with two example convenios and five example students.

## Suggested next step

Decide with the operator whether to keep iterating the Python prototype in
this lab (e.g. add a second role — coordinator who validates vs.
instructor who uploads, already hinted at by the cargado/validado status
distinction) or move straight to implementing this module in Atlas
(Laravel). If the operator has real screenshots/feedback from opening the
prototype in a browser themselves, that's the first real UX validation
this lab can't do on its own — worth asking for.

Not yet decided: what "convenio" should look like structurally in Atlas
(a reusable catalog of articulating institutions with document templates,
vs. each school defining its own from scratch) — flagged as an open
question in experiment 0004's "Next" section, not resolved by the
prototype.

Before starting: skim `experiments/INDEX.md` and `knowledge/INDEX.md`.

## Open questions / things not yet decided

- Whether/when to add a browser tool — this session hit its limit again
  (couldn't visually verify the Streamlit UI); noted in `NEEDS.md`.
- Whether mission 0001 gets resumed later, and when.
- Structural modeling of "convenio" for the real Atlas implementation
  (see experiment 0004's Next section).
