---
name: teach
description: Teach the user a new skill or concept over multiple sessions, using a dedicated teaching workspace in the current directory as stateful ground. Use when the user asks to be taught a topic, within that workspace.
license: MIT
disable-model-invocation: true
---

# Teach

Adapted from Matt Pocock's `agent-skills` (MIT; see the bundled
`LICENSE.txt`; the upstream `MISSION-`, `RESOURCES-`, and
`LEARNING-RECORD-FORMAT.md` templates are folded in below).

User-invoked only. The user has asked to learn something over
multiple sessions — this is a stateful workspace skill, unlike the
stateless guidance skills: it creates and maintains teaching files
**only inside a dedicated workspace the user names or is already
working in**. If the current repo already has a teaching system
with its own progress state (e.g. a git-teaching progress log), do
not create a parallel `MISSION.md`/lessons state for that same
subject unless the user explicitly chooses a new workspace for it.

## Workspace state

- `MISSION.md` — why the user is learning this (format below). One
  mission per workspace; a second unrelated topic is a second
  workspace.
- `RESOURCES.md` — curated high-trust sources, annotated (below).
  Teaching knowledge comes from here, never parametric memory.
- `learning-records/0001-<slug>.md` — decision-grade insights
  (below), used to judge the zone of proximal development.
- `lessons/0001-<slug>.html` — single, self-contained HTML lessons.
- `reference/` — compressed cheat-sheets/glossaries lessons link to.
- `assets/` — reusable components (shared stylesheet first, quiz
  widgets, simulators). Reuse is the default: check `assets/`
  before authoring, and extract anything a second lesson would
  duplicate. Local files only — no external scripts or fonts.
- `NOTES.md` — the user's stated preferences and scratch notes.

## Philosophy

Deep learning needs **knowledge** (from high-trust resources),
**skills** (interactive lessons built on that knowledge), and
**wisdom** (real-world/community practice). Before `RESOURCES.md`
is well populated, the job is finding high-quality resources —
never trust parametric knowledge, and cite only URLs opened this
session.

Distinguish **fluency** (in-the-moment retrieval — feels like
learning, fades fast) from **storage strength** (long-term
retention — the real goal). Design for storage: retrieval
practice, spacing, and interleaving mixed related topics when
practicing skills.

## The Mission

Every lesson traces to `MISSION.md`. If it is missing or the user
can't articulate why, interview them first — a bad mission is
worse than none. Format:

```markdown
# Mission: {Topic}
## Why
{The concrete real-world goal, 1–3 sentences. Not "to understand X".}
## Success looks like
- {Specific observable capability}
## Constraints
- {Time, budget, commitments, preferences}
## Out of scope
- {Adjacent topics to protect the zone from}
```

Missions change: confirm with the user, update `MISSION.md`, and
add a learning record capturing the shift.

## Lessons

A lesson is one self-contained HTML file teaching one
tightly-scoped thing tied to the mission, short enough to complete
quickly, giving a single tangible win in the user's zone of
proximal development. Make it print-friendly and readable (think
Tufte), link other lessons and reference docs via anchors, cite a
primary high-trust source to read/watch, and end reminding the
user to ask follow-up questions. Tell the user the file path;
open it in a browser only if they ask or the environment plainly
supports it. Knowledge first (only what's required for the skill
being taught), then practice with a tight feedback loop — for
quizzes, equal-length answers, varied correct-answer position, no
formatting clues.

## Zone of Proximal Development

Pick the next lesson from the mission plus `learning-records/`:
challenge the user *just enough*. If they name an exact thing to
learn, teach that; otherwise infer the zone from records and
mission, not from a syllabus order.

## Resources and references

`RESOURCES.md`: high-trust only (primary sources, recognized
experts, peer-reviewed, well-moderated communities); every entry
annotated with what it covers and when to reach for it; grouped
Knowledge / Wisdom (communities); a `## Gaps` section naming what
no good source covers yet; prune ruthlessly. Reference documents
are the compressed essence learners revisit (syntax, algorithms,
flows, glossaries) — once a glossary exists, adhere to it in
every lesson.

## Wisdom

When a question needs real-world judgment, try to answer — then
delegate to a community (online or local, budget-aware) where the
skill gets tested for real. Respect a stated preference not to
join communities, and record it in `RESOURCES.md` so future
sessions stop proposing it.

## Learning records

`learning-records/NNNN-<slug>.md`, numbered by scanning for the
highest existing number, created lazily. Template: a short title,
1–3 sentences on what was learned/established and why it matters
for future sessions; optional `Status` (`active | superseded by
LR-NNNN`), `Evidence`, `Implications`. Write one only on evidence:
genuine demonstrated understanding, disclosed prior knowledge
(with claimed depth), a corrected misconception, or a mission
shift. Coverage is not learning; activity logs are not records.
A later record that contradicts an earlier one supersedes it by
status line — never delete the old record.
