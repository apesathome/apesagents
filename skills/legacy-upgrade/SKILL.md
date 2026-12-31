---
name: legacy-upgrade
description: Keeping old software running on a newer language or runtime version with the same behaviour, and reviewing its code for security risks and other issues. Works for any language; the stack is read from the codebase and the user gives the target version. Load when planning, implementing or reviewing such an upgrade or security review, or when a repository's AGENTS.md says it is one.
license: MIT
compatibility: opencode
metadata:
  audience: all
---

## The job

The software works and the users depend on what it does. The job is to make
it run on the version the user names (a newer Python, Java, .NET, Node, PHP
...), keep its behaviour exactly as it is, and report security risks and
other issues found on the way. It buys time until the software is replaced;
it is not a rewrite or a modernisation.

- **Same behaviour, proven.** Before anything is upgraded, tests record what
  the software does now (`references/safety-net.md`). Every upgrade step must
  keep them green. Outputs recorded on the old version are never re-recorded
  on the new one to make a test pass.
- **The smallest change that works.** Upgrade a dependency only as far as the
  target version requires, not to its latest release. No refactoring, renaming,
  reformatting or "while we're here" improvements: they make the diff harder
  to review and can change behaviour.
- **Security and other issues are reported, then fixed separately.** A fix
  that changes behaviour (rejecting input that used to be accepted, a stricter
  TLS setting) is its own task, done only after the user approves it, never
  mixed into an upgrade step.
- **The user decides** the target version, anything that is not a pure
  upgrade (a part with no equivalent on the target, an abandoned dependency
  that must be replaced) and which findings get fixed. Ask instead of
  guessing.
- **No online services.** Security review is done by reading the code. If the
  user gives the output of a scanner they ran themselves, use it as input
  (`references/security-review.md`). Installing packages uses whatever
  registry or mirror the machine is already set up with; if nothing can be
  installed, stop and ask.

## Files in this skill

Paths are relative to this skill's base directory. Read only what the task
needs: `grep -n '^### ' references/languages.md` lists the languages covered,
so read just the section for the stack at hand.

| File | What it holds | Who reads it |
| --- | --- | --- |
| `references/upgrade-steps.md` | Inventory, how to cut the upgrade into steps, dependencies, what counts as not a pure upgrade | architect, developer |
| `references/safety-net.md` | Recording current behaviour as tests, non-determinism, what to do without the old runtime | everyone |
| `references/languages.md` | Per language: where the version is declared, how to show deprecation warnings, what breaks between versions | developer, reviewer |
| `references/security-review.md` | The checklist for reading code, severity, how to use a scan report the user gives, how findings are written | developer, reviewer, architect |
| `references/findings.md` | What the team learned in earlier upgrades | everyone; grep it for the language and version at hand |
| `templates/AGENTS.md`, `templates/UPGRADE-NOTES.md` | Starting files for the repository being upgraded | architect, setup task |

**Personal or project overrides.** If this skill's folder has a `local/`
subfolder, read it too: `local/findings.md` adds to the findings, and any
other file there overrides the reference file of the same name where they
differ. The installer never ships or touches `local/`. A repository's own
AGENTS.md or UPGRADE-NOTES.md overrides both for that repository.

If reading one of these files is refused, say so in your report instead of
guessing what it says.

## In the repository being upgraded

The skill adds two files at the repository root and changes nothing else
until the plan says so:

- `AGENTS.md` (from the template): says this is an upgrade, names the target,
  points here. If the repository already has one, add a section to it.
- `UPGRADE-NOTES.md` (from the template): the inventory, the safety net and
  what it does not cover, the steps, decisions, security findings, open
  questions and candidate findings.

Characterization tests go where the project's own tests live, using the test
framework it already has. If it has none, use the language's standard one
(see `references/languages.md`) and keep them in one clearly named folder.

## By role

**architect, planning.** Start with the inventory (see
`references/upgrade-steps.md`) and write it into UPGRADE-NOTES.md: language,
the version it runs on now and where that is declared, build tool,
dependencies, entry points, existing tests and whether they pass, and how
the software is deployed and used (that sets the severity of security
findings). If the files disagree on the version, or the target is not given,
ask the user. Then plan:

1. A setup task: AGENTS.md and UPGRADE-NOTES.md from the templates, the
   inventory filled in, the existing tests run on the current version and
   the result recorded as the baseline (failing tests are recorded, not
   fixed).
2. Safety-net tasks: characterization tests for the entry points that matter,
   recorded on the current version. List in UPGRADE-NOTES.md what they do not
   cover.
3. A deprecations task: fix the warnings the current version already gives
   about things the target removes, still on the current version.
4. One task per upgrade step (`references/upgrade-steps.md`): dependencies
   the step needs, the version switch, then build files, CI, Dockerfiles and
   docs that name the version. Each task's Requirements say "all
   characterization tests and the baseline tests pass on <version>".
5. A security review task (it may run before the upgrade steps): findings
   written into UPGRADE-NOTES.md, no code changes.
6. After the user has chosen which findings to fix: one fix task per finding
   or per group of closely related findings.
7. A final task: everything green on the target version, no references to
   the old version left in build, CI or deployment files, and the report in
   UPGRADE-NOTES.md brought up to date.

Anything that is not a pure upgrade goes to the user as an open question
before it is planned.

**architect.** Give each delegation the version step, the tests that must
stay green and any decision from UPGRADE-NOTES.md that applies. Reject work
that re-records outputs, skips or deletes tests, upgrades further than the
step needs, or contains changes the step does not need.

**developer.** Read the language section for the versions involved, then
the matching findings. For an upgrade step: make the change, run the full
safety net on the new version and fix breakage by understanding it. When a
difference stays unexplained, stop and report it with the test, the input and
both outputs; do not adjust the test. For a security review: follow
`references/security-review.md` and change no code. Add anything a later
upgrade would need to the candidate findings in UPGRADE-NOTES.md.

**reviewer.** Check that the diff contains only what the step needs, and read
each change for behaviour it could alter: defaults that changed between
versions (encoding, locale, ordering, rounding, time zones), replaced
libraries, error handling. Look hardest at the parts UPGRADE-NOTES.md says
the safety net does not cover. Rerun the tests on the new version yourself
and check that none were skipped, deleted or re-recorded. For a security
review: check each finding is real and reachable, and read the code for what
was missed.

## The traps that bite most often

1. Re-recording expected outputs on the new version. The test then proves
   nothing; any difference must be explained instead.
2. Upgrading a dependency to its latest major version when an older one
   already supports the target. Each major version brings its own changes.
3. Defaults that changed without any code changing: file encoding, locale and
   date formats, string comparison, hash and dictionary ordering, float
   formatting, time zone data. Tests that only use ASCII and one locale miss
   them.
4. Silenced deprecation warnings. They list what the next version removes.
5. The code is upgraded but production is not: Dockerfiles, CI, install
   scripts, service definitions and docs still name the old version.
6. Native extensions and binary dependencies, which need a rebuild or a newer
   release for the new version and often fail only at run time.
7. Tests that pass because they did not run: not collected, skipped on the
   new version, or a test runner that exits 0 with no tests.
8. A removed standard-library module replaced by a package that behaves
   slightly differently.
9. A security fix or a cleanup slipped into an upgrade commit.
10. A version bump in a build file that changes language semantics on its
    own (for example the `go` line in go.mod, the Rust edition, the C++
    standard), not only which version is used.

## Growing this skill

Findings reach the skill in two steps, so nothing unverified becomes a rule:

1. During an upgrade, agents add candidate findings to UPGRADE-NOTES.md: the
   language and version step, what broke or changed, the fix that kept the
   behaviour, and the evidence (which test, which output).
2. A person reviews them and copies the confirmed ones into
   `references/findings.md` (team-wide) or `local/findings.md` (just you). A
   finding about a language also updates its section in
   `references/languages.md`; a new language gets a new section there.

Rules marked *(verify)* come from the release notes as remembered when this
skill was written, not yet from one of our upgrades. Whoever confirms or
refutes one removes the mark or corrects the rule, and notes the evidence in
findings.md.
