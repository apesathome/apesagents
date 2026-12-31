---
name: code-review-and-quality
description: Conducts multi-axis code review across correctness, readability, architecture, security, and performance. Use before merging any change, when reviewing code written by yourself, another agent, or a human, and when asked to review a diff or pull request even if it looks quick to judge by reading.
license: MIT
---

# Code Review and Quality

Adapted and trimmed from Addy Osmani's `agent-skills` (MIT; see the
bundled `LICENSE.txt`). The shared upstream checklists are folded
into this file or covered by the `security-and-hardening` skill
rather than bundled separately.

## Overview

Multi-dimensional review with quality gates: every change is
reviewed before merge, across five axes. **Approval standard:**
approve when the change definitively improves overall code health,
even if it isn't perfect — don't block it merely because it isn't
written as you would have written it, if it follows the project's
conventions. Zero findings is a valid review result; never invent
one.

## When to Use

- Before merging any PR or change; after implementing a feature
- When another agent or model produced code to evaluate
- When refactoring, and after any bug fix (review fix + regression test)

## The Five Axes

1. **Correctness** — Does it do what it claims, match the spec/task,
   handle edge cases (null, empty, boundaries) and error paths, and
   pass tests that actually test the right things? Watch off-by-one
   errors, races, and inconsistent state.
2. **Readability & simplicity** — Can a reader understand it without
   the author? Descriptive conventional names (no bare `temp`/`data`),
   straightforward control flow, no clever tricks. Could it be done
   in fewer lines? Are abstractions earning their complexity (don't
   generalize until the third use)? No dead code, no-op variables,
   or compat shims without need. Smell: a new conditional bolted onto
   an unrelated flow, or repeated conditionals on the same shape —
   a missing model or dispatcher, push the logic into its own helper,
   state, or policy.
3. **Architecture** — Does it fit the system's design: existing
   patterns (a new one needs justification), clean module boundaries,
   dependencies flowing one way, no duplication of a canonical helper,
   feature logic staying in its owning layer. Does a refactor *reduce*
   the concepts a reader must hold, or merely relocate them? Prefer
   restructuring that makes branches/layers disappear over polishing
   the same structure — and deleting an abstraction to polishing it.
   Question gratuitous `any`/casts and silent fallbacks that paper
   over an unclear invariant; making a type boundary explicit often
   simplifies everything downstream.
4. **Security** — For depth use the `security-and-hardening` skill.
   Input validated, secrets out of code/logs/history,
   authentication/authorization present, queries parameterized,
   output encoded, dependencies trusted, external data treated as
   untrusted and validated at boundaries.
5. **Performance** — No N+1 queries, unbounded loops or fetches,
   synchronous work that should be async, missing pagination, or
   large allocations in hot paths. Quantify when you can ("this adds
   ~50ms per item"), don't just say "slow".

## Structural Remedies

Flag the move, not just the problem: replace conditional chains with
a typed model/dispatcher; collapse duplicate branches; separate
orchestration from business logic; move feature logic out of shared
modules; reuse the canonical helper; make a type boundary explicit;
delete pass-through wrappers; extract a helper or split a large file.
Prefer the remedy that removes moving pieces over one that spreads
the same complexity around.

## Change Sizing and Descriptions

Target ~100 changed lines (reviewable in one sitting); ~300 is
acceptable for one logical change; ~1000 should be split (stack,
by file group, horizontal stubs-first, or vertical slices). Judge
file size too: a small diff that pushes a file past ~1000 total
lines is a signal to decompose first. Separate refactoring from
feature work — together they are two changes. A change description
must stand alone in history: short imperative first line, then what
changed and why, with context not visible in the code.
Dead-code hygiene after refactors: list now-unused code explicitly
and ask before deleting; never silently delete what you're unsure of.

## Review Process

1. **Understand context** before reading code: what is this change
   for, what spec/task does it implement, what behavior changes?
2. **Review the tests first.** Do tests exist, test behavior rather
   than internals, cover edges, and use descriptive names? Answer
   "would they catch a regression?" by experiment on a *copy*: invert
   one condition the change adds, run the suite, restore, and confirm
   a clean tree. A mutation that stays green is a finding naming the
   missing test case.
3. **Walk the implementation** file by file against the five axes.
4. **Categorize findings.** First check each candidate against the
   callers, guards, and tests that reach the code — drop it if they
   rule it out, and label pre-existing defects separately from
   regressions this change introduces. Prefix every comment:

   | Prefix | Meaning |
   |---|---|
   | *(none)* | Required before merge |
   | **Critical:** | Blocks merge — security, data loss, broken function |
   | **Nit:** | Minor/optional — author may ignore |
   | **Optional:/Consider:** | Suggestion, not required |
   | **FYI** | Informational only |

   Lead with leverage: correctness and security first, then
   structural regressions, then cosmetics. One structural problem
   beats ten nits.
5. **Verify the verification.** What tests/build/manual checks were
   actually run, with what result, on which ref? Before trusting
   evidence from a checkout, confirm it is clean and on the reviewed
   ref — name that ref in the review; another session's uncommitted
   edits make evidence describe code that is not in the change.

**Honesty:** don't rubber-stamp ("LGTM" without evidence), don't
soften real issues, push back directly with alternatives when the
approach is wrong, and accept an author's informed override
gracefully — comment on code, not people.

## Dependency Discipline

Adding: does the existing stack already solve it? Size, maintenance,
known vulnerabilities (the manager's native audit), licence
compatibility? Prefer stdlib/existing utilities — every dependency
is a liability. Upgrading: read the changelog/migration notes (a
"patch" can change behavior); one dependency per change so breakage
is attributable and revertible; green suite before *and* after — if
coverage around it is thin, that gap is the finding, add a test
first; review the lockfile diff (the transitive graph is mostly
packages nobody chose), commit the lockfile, never hand-edit it.
For the security verdict on audit findings, use
`security-and-hardening`.

## Red Flags

- Merged without review, or review that only checks tests pass
- "LGTM" without evidence; security-sensitive change with no security review
- No regression test with a bug fix; unlabeled comments (required vs optional unclear)
- "I'll clean it up later" accepted; refactor that relocates complexity
- Large un-reviewable changes; growth of an already-large file without decomposition
- Bulk dependency bumps without changelog review or per-package isolation

## Verification

- [ ] All Critical and required findings resolved or explicitly deferred with justification
- [ ] Tests pass and build succeeds on the reviewed ref; verification story documented
- [ ] Dependency upgrades changelog-reviewed, isolated per package, lockfile diff reviewed
- [ ] Verdict stated: **Approve** (ready to merge) or **Request changes** (issues named above)
