# <Project name>

<!-- Every agent reads this before working, so every line costs tokens in every
     session. Keep it under about 60 lines. Include only what an agent cannot
     learn quickly from the code: decisions, limits, commands, conventions.
     No status, progress or history (git has that). Delete these comments and
     any section that does not apply; never leave a placeholder. -->

## What this is

<Two or three sentences: what it does, for whom, and what matters most (for
example correctness over speed, or a small readable codebase).>

## Goals and non-goals

- Goals: <what it must do well>
- Non-goals: <what it deliberately does not do or guard against: features,
  platforms, scale, failure modes. Reviewers and architects use this to judge
  whether an extra check, option or test is needed.>

## Language and environment

- Language and version: <e.g. R 4.3 or later>
- Runs on: <operating systems, online or offline, who runs it and how>
- Dependencies: <the few that shape the code, and when adding one is acceptable>

## Public interface

<What users call or see: exported functions, commands, endpoints, file formats.
Everything else is internal and may change freely.>

## Where to start

<Entry points only, one line each (main module, where the public interface is
defined, where tests live). Not a file tree.>

## Decisions

- <Repo-wide choice and the reason, one line each, so it is not reopened per
  task (e.g. "SQLite only: single-user, no server to run").>

## Commands

- Tests: `<command>`; one file: `<command>`; full suite takes <duration>
- Lint, type check, build: `<commands>`
- Expected baseline: <known failing or slow tests, or "all green">

## Code conventions

- <Only where the project differs from the language's usual practice: naming,
  layout, error handling, comments and documentation.>

## Tests

- <Project-specific only: where tests live and how files are organized (by what a
  user does, not by source file), fixtures, shared helpers, slower tiers.>
