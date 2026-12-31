---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
license: MIT
---

# Domain Modeling

Adapted from Matt Pocock's `agent-skills` (MIT; see the bundled
`LICENSE.txt`), with the house ADR lifecycle (supersede, never
delete) overriding the upstream format file where they differ —
and the target repo's own convention overriding both.

This is the *active* discipline: challenging terms, inventing
edge-case scenarios, and writing the glossary and decisions down
the moment they crystallise. Merely *reading* a glossary for
vocabulary is not this skill — that's a one-line habit any skill
can do. This skill is for when you're changing the model.

## Find the conventions first

Look for the repo's existing shape before creating anything:

- `GLOSSARY-MAP.md` at the root → multiple bounded contexts; the
  map says where each context's glossary and ADRs live and how
  contexts relate. Infer which context the current topic belongs
  to; if unclear, ask.
- A root `GLOSSARY.md` only → single-context repo.
- Neither → single context assumed; create `GLOSSARY.md` lazily
  when the first term is resolved, and an `docs/adr/`-style
  directory (or the repo's existing ADR home) lazily when the
  first ADR is needed. Never create empty files ahead of content.

## During the session

- **Challenge against the glossary.** When the user uses a term
  conflicting with the existing definition, call it out
  immediately: "Your glossary defines X as …, but you seem to
  mean Y. Which is it?"
- **Sharpen fuzzy language.** Vague or overloaded terms get a
  precise canonical proposal ("do you mean the Customer or the
  User? Those are different things").
- **Qualify generic nouns.** When a generic noun (action, event,
  status, type) would mean two things in one context, qualify it
  with the concept that owns it (e.g. **Message Action**, not
  **Action**). Across contexts, leave it bare — the context
  already qualifies it.
- **Discuss concrete scenarios.** Stress-test relationships with
  specific scenarios that probe edge cases and force the
  boundaries between concepts into the open.
- **Cross-reference with code.** When the user states how
  something works, check whether the code agrees; surface any
  contradiction ("your code cancels entire Orders, but you just
  said partial cancellation is possible — which is right?").

## Update the glossary inline

When a term is resolved, write it then — don't batch. Format per
context:

```markdown
# {Context Name}

{One or two sentences: what this context is and why it exists.}

## Language

**Order**:
{A one- or two-sentence definition — what it *is*, not what it does.}
_Avoid_: Purchase, transaction

**Invoice**:
A request for payment for an **Order**, sent to its **Customer** after delivery.
_Avoid_: Bill, payment request
```

Rules: be opinionated (one canonical term, rivals under
`_Avoid_`); keep definitions to one or two sentences; bold other
glossary terms inside a definition and let the sentence say how
they relate; include only terms specific to this project's
context — general programming concepts never belong, however
often used; group under subheadings when natural clusters emerge.
The glossary contains no implementation details, spec material,
or decisions — it is a glossary and nothing else.

## Offer ADRs sparingly

Offer an ADR only when **all three** hold:

1. **Hard to reverse** — changing your mind later costs meaningfully.
2. **Surprising without context** — a future reader would wonder why.
3. **A real trade-off** — genuine alternatives existed and one was
   picked for specific reasons.

Missing any one: skip it. Format follows the repo's convention;
absent one, a short ADR is enough — title, then 1–3 sentences of
context, decision, and why, with *Considered Options* and
*Consequences* only when they add genuine value. Number by
scanning the existing sequence. When a decision changes, write a
new ADR that supersedes the old one (the old ADR's rejected
alternatives should say what was tried and dropped, and why) —
supersede, never delete: history stays inspectable. If the repo
uses the `documentation-and-adrs` skill's lifecycle, it governs.
