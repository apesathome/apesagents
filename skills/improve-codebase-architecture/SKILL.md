---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities (shallow modules that should become deep ones), present candidates in a report, then grill through whichever one the user picks.
license: MIT
disable-model-invocation: true
---

# Improve Codebase Architecture

Adapted from Matt Pocock's `agent-skills` (MIT; see the bundled
`LICENSE.txt`). Two upstream dependencies are folded in or dropped:
the `codebase-design` vocabulary is included inline below (that
skill is not imported), and the upstream HTML/CDN report is
replaced by a plain markdown report — no external scripts, no
browser auto-open.

User-invoked only. Surface architectural friction and propose
**deepening opportunities**: refactors that turn shallow modules
into deep ones, aiming at testability and agent-navigability.

## Vocabulary (use exactly)

- **Module** — anything with an interface and an implementation.
- **Interface** — everything a caller must know to use it correctly.
- **Depth / deep / shallow** — how much implementation hides behind
  the interface; shallow = interface nearly as complex as the code.
- **Seam** — where behavior can be altered without editing the module.
- **Adapter** — a concrete thing satisfying an interface at a seam.
- **Leverage** — what callers gain from depth; **locality** — bugs
  and changes concentrate in one place.

Don't drift into "component", "service", "API", or "boundary" for
these. Principles: the deletion test (would deleting it concentrate
complexity, or just move it?); the interface is the test surface;
one adapter = a hypothetical seam, two = a real one.

Read the project's domain glossary (`GLOSSARY.md`, if present) for
domain names, and ADRs in the area touched — decisions recorded
there are not re-litigated unless friction is real (then mark the
conflict explicitly in the candidate card).

## 1. Explore (scope first: YAGNI)

Deepening pays off where future changes land, so weight recently
changed code. Decide where to look before looking:

- User named a direction (module, subsystem, pain point)? Take it.
- Otherwise walk back a stretch of commit history (read-only
  `git log --oneline`) for hot-spot paths; scattered changes with
  no hot spot → widen the net.

Then walk the codebase — a fresh-context sub-agent (e.g. `explore`)
if available — organically, noting friction: understanding one
concept requiring bounces between many small modules; shallow
modules whose interface matches their implementation; pure
functions extracted for testability while real bugs hide in how
they're called (no **locality**); tight coupling leaking across
seams; code that is untested or untestable through its current
interface. Apply the deletion test to anything suspected shallow.

## 2. Present candidates as a text report

Write a markdown report to the OS temp directory
(`<tmpdir>/architecture-review-<timestamp>.md`), nothing into the
repo, and tell the user the absolute path. No HTML, no CDN assets,
no browser auto-open; diagrams are text — a fenced mermaid block
or simple ASCII boxes are fine as *content*, never executed.

Per candidate, a card:

- **Files** — modules/files involved, in glossary terms
- **Problem** — why the current shape causes friction (one or two sentences)
- **Solution** — plain English: what would change
- **Benefits** — in locality/leverage terms, and how tests improve
- **Before / After** — a compact diagram (mermaid/ASCII) showing shallowness → deepening
- **Strength** — `Strong` | `Worth exploring` | `Speculative`
- **ADR conflicts** — only when friction genuinely warrants
  revisiting an ADR, marked clearly; not every theoretical refactor
  an ADR forbids

End with a **Top recommendation**: which candidate first, and why
(one or two sentences). Do not propose interfaces yet. Then ask
which candidate to explore.

## 3. Grilling loop

Once the user picks, load the `grilling` and `domain-modeling`
skills and walk the decision tree: constraints, dependencies, the
deepened module's shape, what sits behind the seam, what tests
survive. Side effects as decisions crystallize:

- A deepened module named for a concept not in the glossary → add
  the term (per `domain-modeling`, in the repo's glossary home).
- A fuzzy term sharpened mid-conversation → update the glossary then.
- User rejects a candidate for a load-bearing reason → offer an
  ADR ("record this so future reviews don't re-suggest it?") only
  when a future explorer would need that reason; skip ephemeral
  ("not now") or self-evident reasons.
- Exploring alternative interfaces for the deepened module →
  do it conversationally, or with fresh sub-agents in parallel if
  the caller can launch them; never as a requirement.
