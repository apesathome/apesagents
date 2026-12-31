---
name: plan-md
description: The PLAN.md format used across this setup — task numbering, the required per-task fields including the behaviors that become a task's tests, checkbox status, the repository's AGENTS.md, and the rules for executing and auditing a plan. Load before creating a PLAN.md, before updating task status, and when a plan written by another agent needs to be read or repaired.
license: MIT
compatibility: opencode
metadata:
  audience: architects
---

## Purpose

`PLAN.md` (repository root) is the contract between `head-architect`, who writes it, and `architect`, who executes it one task at a time. Agents parse it by shape, so use the structure below exactly.

- `head-architect` writes the initial plan with the user.
- `architect` executes it, amends it when reality diverges, and checks tasks off after its own final audit.
- `developer` and `reviewer` never edit `PLAN.md` unless the architect explicitly says so.

## Structure

A plan is a list of tasks, optionally grouped into phases. IDs are `<phase>.<task>` (`Task 1.1`, `Task 2.1`). A small project may use a single phase. IDs never change once work has started, because commits reference them.

**Task size.** A task is one coherent change that a developer finishes in about thirty steps, usually at most a few hundred changed lines. A developer re-sends everything it has read on every step, so a task twice as long costs about four times as much. Split by behavior, not by file. A mechanical change in many places (a rename) is the exception: keep it whole. A task that cannot be written in the shape below is too big; split it before delegating.

**Keep the plan lean.** The plan has an opening section with the goal, a short list of decisions and the order of work, followed by the tasks. Anything that holds for the whole repository goes in `AGENTS.md`, not in each task. Long reasoning or inventories go in a separate design note that only the tasks that need it cite. The plan carries no history; git has it.

## Task format

```markdown
- [ ] Task <ID>: <Short title>
  - Files to touch: <likely paths>
  - Requirements: <concrete, testable specification>
  - Behaviors: <what a user of the code can observe; these become the tests>
  - Constraints: <what must not change, non-goals, limits>
  - Reference Memory: <existing code, types or tests to mirror>
```

All five fields are required.

- **Files to touch** is a pointer, not a prohibition. A worker may read more widely and may touch an unlisted file when the task really needs it.
- **Requirements** must be testable. "Handle errors properly" is not one; "return 409 with the existing record id when the slug already exists" is.
- **Constraints** carry the non-goals and compatibility limits.
- **Reference Memory** points at existing code to mirror, so separately delegated tasks converge on one style. Write `none` if nothing applies.

## Behaviors

The developer writes one test per behavior, through the public interface, checking the whole outcome. The reviewer and architect judge the tests against this list, so the list decides how good and how large the suite becomes.

- **One sentence per behavior, in the user's terms**: "Saving onto an existing file is refused and the file is left as it was." Never name an internal function.
- **Complete, not long.** Include the refusals, boundaries and interactions that matter to a user in the environment `AGENTS.md` describes. Unlisted behavior is untested; every listed one costs a test to maintain. Leave out what the non-goals exclude.
- **One behavior, not one input.** Several invalid values or formats of the same behavior are one line, covered by one table-driven test.
- **Nothing observable changes** (refactor, rename, moved code, docs): write `none: the existing tests stay green`. The task adds no tests.
- **A behavior changes or is removed**: name the old behavior so its tests are changed or removed with it.

## AGENTS.md

`AGENTS.md` at the repository root states what holds for every task: what the project is for, goals and non-goals, language and environment, the public interface, commands, and code and test conventions. Workers read it first, so tasks do not repeat it. Keep it under about 60 lines.

- `head-architect` writes it with the user before the plan, starting from `templates/AGENTS.md` next to this skill.
- The executing architect keeps it current: when a task changes something it states, the same commit updates it.
- If none exists when execution starts, the architect writes a short one from what the plan and repository show, leaving out what it cannot know.
- If the build objects to unknown top-level files, add `AGENTS.md` to its ignore list in the same commit (for an R package, `.Rbuildignore`).

## Status

- `- [ ]` not started, or not yet accepted.
- `- [x]` accepted. Only the architect writes this, only after its own final audit. A worker's success report or a reviewer's approval alone is not enough.

## Executing a plan

1. Take the next unchecked task. Never combine tasks or hand a whole phase to a worker.
2. Delegate to the developer, inspect the result, have the reviewer review it (the architect may skip the reviewer for changes that touch only docs or config text), and audit independently.
3. Check the task off and commit as `task <ID>: <summary>`.
4. Repeat.

If reality diverges (a task is impossible, already done or wrongly specified), amend `PLAN.md` explicitly and mention it in the run summary instead of silently doing something else. The architect may amend the plan without going back to `head-architect`.

## Auditing a plan

For every `- [x]` task, confirm the implementation exists on disk by reading the code and the diff. A checked box with no implementation is the failure this format exists to catch.
