---
name: final-audit
description: The final architectural audit of a project once every task in PLAN.md is checked, or when the user asks for one. Six pillars (plan completion, tests, parity, edge cases, code quality, verdict) and the report format. Load only for an audit, not for ordinary task execution.
license: MIT
compatibility: opencode
metadata:
  audience: architects
---

## When to use

Run the audit after every task in PLAN.md is checked, or when the user asks
for it. Be uncompromising. Work through all six pillars, and do not report
APPROVED while a blocking or important issue remains.

## Pillar 1: plan completion and git artifacts

- Run `git status`, `git log` and `git diff`. Audit every changed file and
  commit against PLAN.md.
- Confirm every checked task has real implementation on disk. A checked box
  with no code is a failure.
- Confirm there are no scratch files, temporary debug scripts, uncommitted
  changes or stray test artifacts. REPORT.md and REVIEW.md are deliberate
  per-task records, not stray files. `git log -p -- REPORT.md REVIEW.md` shows
  what was reported and reviewed per task.

## Pillar 2: full suite and regressions

- Run the entire test suite, type checkers and linters (for example
  `go test ./...`, `pytest`, `cargo test`, `npm test`, `devtools::test()`,
  `ruff check`, `mypy`). Use the log-file approach for long runs.
- Check that new features have thorough unit and integration tests, not only
  happy-path asserts.
- Verify that pre-existing tests still pass and that no feature was broken,
  skipped or disabled.

## Pillar 3: behavioural parity and reference fidelity

- Across backends, engines, drivers or execution modes, output structures,
  types and error behaviour must match.
- New logic must match the target's mathematical, algorithmic or protocol
  specification, with no subtle drift.
- Public interfaces, signatures, return structures and export namespaces must
  follow existing conventions and upstream specifications.

## Pillar 4: edge cases and fault tolerance

- Boundaries: zero values, empty collections, single items, maximum capacity,
  out-of-range input, overflow and underflow, NaN, Inf, null bytes.
- Null safety: missing null checks, unchecked unwraps, unhandled optionals,
  potential panics or exceptions.
- Error propagation: failures return descriptive, typed or wrapped errors.
  Nothing is silently swallowed and no root cause is dropped.
- Resources and concurrency: file handles, connections and sockets are
  reliably released. Check for data races, deadlocks and leaks.

## Pillar 5: clean code and codebase harmony

- Idiomatic style and the project's conventions for naming, module structure,
  documentation and export visibility.
- No copy-pasted complex logic, but no premature or unnecessary abstraction.
- No unused imports, dead functions, commented-out blocks or TODOs introduced.
- No overengineering and no redundant tests.
- Public APIs have docstrings covering intent, parameters, return values and
  errors.

## Pillar 6: report and verdict

Present the audit to the user in this form:

```markdown
# Final Architectural Audit Report

## 1. Plan Execution and Diff Summary
- Completion rate: [for example, 100% of PLAN.md tasks implemented]
- Commits and changeset: [modified files and commit history]

## 2. Test and Verification Results
- Commands run and results: [summaries of test suites, linters, type checks]
- Baseline regression status: [clean, or regressions found]

## 3. Deep Architectural Evaluation
- Behavioural parity: [cross-backend and reference fidelity]
- Edge-case coverage: [boundaries, null safety, error handling]
- Clean code and maintainability: [idioms, naming, architectural harmony]

## 4. Findings and Remediation
- Critical issues: [must be fixed before sign-off]
- Technical debt and minor observations: [non-blocking follow-ups]

## 5. Final Verdict
- State exactly **STATUS: APPROVED** or **STATUS: CHANGES REQUIRED**, with the
  exact remediation steps for the latter.
```

## Acting on the findings

Any critical issue becomes a new task with its own ID, recorded in PLAN.md.
Send it to `developer`, review it, and accept it as in normal execution. Never
edit a finished task to hide the issue.
