# Upgrade notes

## Inventory

| Item | Now | Declared in |
| --- | --- | --- |
| Language and version | | |
| Version in production (from the user) | | |
| Build tool and version | | |
| Test framework and command | | |
| Runtimes on this machine | current: yes/no, target: yes/no | |

**Target:** <language> <version>, given by <who>, <date>.

**Deployment and use:** internal or internet-facing, who provides input,
which data it handles, what it connects to.

**Entry points:**

| Entry point | Input | Output | Covered by |
| --- | --- | --- | --- |

**Dependencies that need attention** (no release for the target, native
code, unmaintained):

| Dependency | Version now | Lowest release for the target | Note |
| --- | --- | --- | --- |

## Baseline

On <current version>, command `<test command>`, <date>: <n> run, <n>
passed, <n> failed, <n> skipped. Tests that already failed:

## Safety net

Characterization tests in `<folder>`, recorded on <version>, <date>, with
locale <...>, time zone <...>, encoding <...>.

Normalizations (each one can hide a change):

| What | Why |
| --- | --- |

**Not covered** (the reviewer reads these parts of every diff with extra
care):

## Steps

| Step | From → to | Task | Status |
| --- | --- | --- | --- |

Status: not started, done (tests green on the new version), blocked (say
why).

## Decisions

Choices that differ from the skill's defaults or that the skill leaves to
the user: parts that are not a pure upgrade, replaced dependencies, accepted
behaviour changes, accepted risks.

| Date | Decision | Why | Decided by |
| --- | --- | --- | --- |

## Security findings

Reviewed: <what was read, and what was not>. Scan reports used: <none, or
which>. Reading code finds a good share of problems, not all of them.

| ID | Rating | Title | Status |
| --- | --- | --- | --- |

Detail per finding below, in the format from the skill's
`references/security-review.md`.

## Other issues

## Open questions

Questions for the user that block or shape the upgrade.

## Still to do after this upgrade

Remaining deprecation warnings, dependencies close to their end of support,
parts that could not be upgraded, the next end-of-life date.

## Candidate findings

Anything learned here that a later upgrade would need: a change between
versions the skill does not describe, or describes wrongly. A person reviews
these and moves the confirmed ones into the skill's `references/findings.md`.

```markdown
### <language> <from> → <to>: <one-line rule>

- Seen in: <file and lines>, <date>
- What changed: <what broke or behaved differently on the new version>
- How it showed: <failing test, error message, different output>
- Kept the behaviour by: <the change that made the old behaviour hold>
- Evidence: <test name, input, number of cases affected>
```
