---
name: documentation-and-adrs
description: Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when documenting an architecture decision or its reasoning, changing a public API, shipping user-facing behavior, when docs may be stale or out of sync with the code, or setting up a check so docs cannot silently go out of date again.
license: MIT
---

# Documentation and ADRs

Adapted and trimmed from Addy Osmani's `agent-skills` (MIT; see the
bundled `LICENSE.txt`). For mkdocs howto pages inside a repo with
its own template, that template (via the `howto-writer` agent, if
present) takes precedence over the generic shapes below.

## Overview

Document decisions, not just code. Code shows *what* was built;
documentation explains *why this way*, under which constraints,
and which alternatives were considered and rejected. That context
is what future engineers — and agents — need to avoid re-deciding
settled questions or falling into known traps.

**When to use:** a significant architectural decision (framework,
data model, auth strategy, API style, build/hosting choice,
anything expensive to reverse); a public API change; a shipped
feature that changes user-visible behavior; onboarding readers to
a project; or whenever you explain the same thing repeatedly.
**When not to:** obvious code, comments restating the code, or
throwaway prototypes.

## Architecture Decision Records

### Match the existing convention first

Before creating an ADR, inspect the repo for an established
convention — existing ADRs, project instructions, ADR tooling or
config. An established convention overrides any default below:
match its location and format (directory, extension, markup),
its numbering/naming sequence (don't restart at 001 or introduce a
second scheme), and its section headings. If the evidence
conflicts, surface the conflict rather than silently introducing
another scheme. Only with no established convention, apply the
default template below.

### Default template

```markdown
# ADR-001: <Decision title>

## Status
Proposed | Accepted | Superseded by ADR-XXX | Deprecated

## Date
YYYY-MM-DD

## Context
What forces this decision: requirements, constraints, and the
problem being solved.

## Decision
What was chosen, stated plainly.

## Alternatives Considered
### <Alternative>
- Pros / Cons / Rejected because: <reason grounded in the context>

## Consequences
What becomes easier, harder, newly required, or risked.
```

### Lifecycle

`PROPOSED → ACCEPTED → (SUPERSEDED or DEPRECATED)`. Don't delete
old ADRs — they are the historical record. When a decision
changes, write a new ADR that references and supersedes the old
one; never rewrite history in place.

## Inline Documentation

Comment the *why*, not the *what*: explain non-obvious intent,
trade-offs, and known gaps (e.g. a fixed-window rate limiter that
can be spent twice across a reset boundary — say so in the
comment). Don't comment self-explanatory code, don't leave TODOs
for things you should simply do, and don't leave commented-out
code (delete it; version control has the history). Document
gotchas where they bite, at the function they affect, linking the
ADR that explains why.

## API, README, and Changelog Basics

- **APIs:** document public interfaces with types — parameters,
  return values, and error cases — ideally generated from a spec
  (e.g. OpenAPI) rather than hand-maintained prose copies that drift.
- **README:** what the project is, quick start (install, configure,
  run — using the repo's real commands), a commands table, and a
  short architecture overview linking ADRs for detail.
- **Changelog:** entries per shipped change (added/fixed/changed),
  appended, never rewritten — git keeps old text, but the log is
  the only record of the *reasons*.

## Documentation for Agents

Agent-facing docs are force multipliers: keep project instruction
files (`AGENTS.md`/`CLAUDE.md` and kin) current with conventions
agents must follow; keep specs current so agents build the right
thing; ADRs stop agents re-deciding settled choices; inline
gotchas stop them walking into known traps.

## Prose Review

After technical content checks out, review the prose without
changing the decision or its limits:

1. Mark the details that must survive any edit — names, numbers
   and units, commands, paths, links, conditions, trade-offs,
   uncertainty — and check them against code and decision context;
   flag anything you cannot substantiate.
2. Replace stock introductions, promotional adjectives, and
   repeated summaries with concrete information. Never replace an
   unsupported claim with an invented example or a stronger
   guarantee. Keep established terminology and necessary repetition.
3. Diff the edit against the original and its sources: restore any
   lost qualifier or caveat, verify command/code examples still
   work as documented, and explain unresolved factual questions
   rather than polishing them away.

## Documentation Drift

A doc that was true when written still reads as authoritative
after the code moves on. Decide staleness from version control,
not from how confident the prose sounds:

```bash
code=$(git log -1 --format=%H -- <code-path>)
doc=$(git log -1 --format=%H -- <doc-path>)
shallow=$(git rev-parse --git-path shallow)
if [ -z "$code" ] || [ -z "$doc" ]; then echo "can't tell: no commit touches one of the paths"
elif [ -f "$shallow" ] && grep -qx -e "$code" -e "$doc" "$shallow"; then
  echo "can't tell: shallow boundary commit, older history was not fetched"
elif [ "$code" = "$doc" ]; then echo "current: changed together"
elif git merge-base --is-ancestor "$doc" "$code"; then echo "stale: code changed after the doc"
elif git merge-base --is-ancestor "$code" "$doc"; then echo "current: doc changed after the code"
else echo "can't tell"; fi
```

Unordered history (divergent branches, rebases, a shallow
boundary — where every path last changed below the cut resolves
to the boundary commit and falsely compares equal) means "can't
tell": say so, never report it as current. Shallow CI checkouts
need `git fetch --unshallow` before the answer matters, and two
empty answers (renamed/untracked path) are no evidence either.
When you correct a doc with a changelog, append a dated entry
saying why; never rewrite or collapse earlier entries.

## Red Flags

- Significant decisions with no written rationale; public APIs undocumented
- README that doesn't explain how to run the project
- Commented-out code; long-lived TODOs; docs restating code instead of intent
- A changelog rewritten rather than appended; a doc called current when commit order couldn't be determined

## Verification

- [ ] ADR exists for each significant decision, in the repo's established convention/format
- [ ] README covers quick start, commands, and architecture; public APIs documented with types/errors
- [ ] Known gotchas documented inline where they matter; no commented-out code remains
- [ ] Agent instruction files current and accurate
- [ ] Prose edits preserve source details, trade-offs, and qualifiers; no unsupported guarantees added
- [ ] Changelogs appended, not rewritten; indeterminable staleness reported as "can't tell"
