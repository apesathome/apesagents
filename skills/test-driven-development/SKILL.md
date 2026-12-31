---
name: test-driven-development
description: Test-first implementation discipline: discover this repo's own test commands, write the failing test, watch it fail, write minimal code to pass, refactor. Use when implementing any feature or bugfix, before writing production code.
license: MIT
compatibility: opencode
metadata:
  author: shahboura (methodology adapted from obra/superpowers, MIT)
  version: "1.0.0"
---

# Test-Driven Development

Adapted from shahboura's `agents-opencode` TDD skill (MIT, bundled
`LICENSE.txt`), whose methodology is adapted from
`obra/superpowers` (MIT, © 2025 Jesse Vincent), with stack-discovery
and Prove-It framing from Addy Osmani's `agent-skills` (MIT). When
writing or changing tests, read
`references/writing-good-tests.md`.

## When to Use

**Always:** new features, bug fixes, refactoring, behavior changes.
**Exceptions (ask the user):** generated code, pure configuration,
throwaway prototypes. Visual/UI work is not exempt by default —
a screenshot/regression check may substitute where the user agrees.
"Skip TDD just this once" is rationalization, not judgment.

## Discover the Stack First

The cycle is universal; the commands are not. Before the first
test, learn how *this* repo tests and use its commands throughout:

- Language/build system and checked-in wrappers (prefer `./gradlew`,
  `make test`, repo scripts over global tools)
- Test framework/config; how to run a single focused test vs the suite
- Where tests live, naming, and neighboring-test patterns
- Documented test policy (repo instructions, README, CI): which
  checks run when, and whether the full suite is expected before
  completion, deferred to CI, or on request — report what ran and
  what was deferred, never assume a default like `npm test`

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

Wrote code before its test, and it is code you wrote this session
and have not committed? Delete it and start over — don't keep it as
"reference" or adapt it. Never delete pre-existing, committed, or
user-authored code; if unclear, ask before removing anything.

## The Cycle

1. **RED** — write one minimal test for what should happen.
2. **Verify RED** — run it and watch it fail for the expected reason
   (feature missing, not a typo). A test that passes immediately is
   testing existing behavior; fix the test.
3. **GREEN** — simplest code that passes. No extra features.
4. **Verify GREEN** — new test passes and the project's suite stays
   green, using the project's own commands; report failures by name.
5. **REFACTOR** — remove duplication, improve names, extract helpers;
   stay green, add no behavior.
6. **Repeat** for the next behavior. Commits follow the repo's
   review/commit gate, not one commit per cycle.

```typescript
// RED — clear name, real behavior, one thing; assert the result, not the mock
test('retries failed operations 3 times', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };
  const result = await retryOperation(operation);
  expect(result).toBe('success');
  expect(attempts).toBe(3);
});

// GREEN — just enough to pass, nothing speculative
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try { return await fn(); } catch (e) { if (i === 2) throw e; }
  }
  throw new Error('unreachable');
}
```

A test asserting only that a mock was called, with a vague name like
"retry works", proves the mock exists — not the behavior.

## Prove-It for Bugs

Bug report? Do not start by fixing. Write a test that reproduces it,
watch it fail (confirming the bug), implement the fix, watch it pass
(proving the fix and guarding regression), then check for regressions
per the repo's test policy. Security findings get the same
treatment: reproduce the flaw as a failing test before fixing.

## Good Tests

| Quality | Good | Bad |
|---------|------|-----|
| Minimal | One thing ("and" in the name → split it) | `validates email and domain and whitespace` |
| Clear | Name describes the behavior | `test1` |
| Intent | Demonstrates the desired API | Obscures what the code should do |

The full discipline lives in `references/writing-good-tests.md`:
every test names the break it catches; derive expectations by hand,
never with the code under test; assert real behavior, never the
mock; mock only the slow/external level after learning the real
method's side effects; test-only cleanup lives in test utilities.
Before finishing a test file, run the mutation check there: would
each realistic mutation (wrong constant/branch, missing side
effect, missing validation) fail at least one test?

## When Stuck

| Problem | Move |
|---------|------|
| Don't know how to test | Write the wished-for API; assertion first; ask the user |
| Test too complicated | The design is too complicated — simplify the interface |
| Must mock everything | The code is too coupled — use dependency injection |

## Red Flags — Stop and Start Over

- Code written before the test; test passes immediately; can't explain why it failed
- "I'll add tests later" / "I already manually tested it" / "keep it as reference"
- Assertions on mocks; expectations computed by the code under test

## Rationalizations

| Excuse | Reality |
|--------|---------|
| "Too simple to test" | Simple code breaks; the test takes 30 seconds |
| "Tests after achieve the same" | Tests-after ask what it *does*; tests-first ask what it *should do* |
| "Already manually tested" | Ad-hoc: no record, no re-run, easy to miss cases |
| "Deleting hours of work is wasteful" | Keeping code you cannot trust is the waste |

## Final Rule

```
Production code → a test exists and failed first
Otherwise → not TDD
```
