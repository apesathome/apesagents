---
name: to-spec
description: Turn the current conversation into a spec and publish it to a destination the user names (project issue tracker if the repo is configured for one, otherwise a local spec file). No interview, just synthesis of what has already been discussed.
license: MIT
disable-model-invocation: true
---

# To Spec

Adapted from Matt Pocock's `agent-skills` (MIT; see the bundled
`LICENSE.txt`), with the issue-tracker setup dependency replaced
by repo-convention discovery.

User-invoked only. This skill synthesizes the current conversation
and codebase understanding into a spec. Do **not** interview the
user about the spec's content; just synthesize what is already known.

## Destination first

Publishing needs a destination: the project issue tracker — but
only if this repo's own guidance (instructions, README, tracker
config) establishes one — otherwise a local spec file at a path
the user names. If neither is established, ask the user for the
destination (one logistics question, not an interview) and stop
if they don't provide one. Apply tracker labels only when the
repo's established vocabulary defines them; never invent labels.

## Process

1. **Explore the repo** to understand its current state if you
   haven't already. Use the project's domain glossary vocabulary
   throughout (see `domain-modeling` if a glossary exists), and
   respect ADRs in the area being touched.
2. **Sketch the test seams.** Existing seams are preferred to new
   ones; aim for the highest seam possible, and the fewer seams
   the better — ideally one. If new seams are needed, propose
   them at the highest point you can. Check with the user that
   these seams match their expectations before writing.
3. **Write the spec** from the template below, then publish it to
   the destination from step 0. If the destination is this house's
   `PLAN.md` contract instead, follow the `plan-md` shape
   (goal, decisions, tasks with behaviors) — a spec feeds planning;
   it does not replace it.

## Spec template

```markdown
## Problem Statement
The problem from the user's perspective.

## Solution
The solution from the user's perspective.

## User Stories
A numbered list, one per aspect of the feature:
1. As a <actor>, I want a <feature>, so that <benefit>
(Cover the aspects once, in full sentences — pad nothing.)

## Implementation Decisions
Decisions made: modules built/modified and their interfaces,
technical/architectural decisions, schema changes, API contracts,
specific interactions. No file paths or code snippets (they date
fast) — except a prototype snippet that encodes a decision more
precisely than prose (state machine, reducer, schema, type
shape), inlined trimmed to the decision-rich parts with a note
that it came from a prototype.

## Testing Decisions
What makes a good test here (external behavior, not
implementation details), which modules get tested, and prior art
in this codebase's tests.

## Out of Scope
What this spec deliberately does not cover.

## Further Notes
Anything else material.
```
