# The safety net: proving the behaviour stays the same

An upgrade is only as safe as the tests that would notice a change. Old
software often has few tests, so before the upgrade the agents add tests that
record what the software does now: characterization tests. They do not judge
whether the behaviour is right. They pin it, bugs included.

## The baseline

1. Run the existing tests on the current version and record the result in
   UPGRADE-NOTES.md: how many ran, passed, failed and were skipped, and the
   command used.
2. Tests that already fail are listed, not fixed. After the upgrade the same
   tests may fail, and no others.
3. Check that the runner actually runs tests: a count of zero, or far fewer
   than the files suggest, means the test discovery is broken.

## Characterization tests

Test through the entry points, not internal functions: what goes in and what
comes out is what must not change, and internals may need to change for the
new version.

- **Command-line tools and batch jobs**: run them on sample inputs and record
  the output files, standard output, standard error and exit code.
- **Services and web endpoints**: call them with recorded requests and record
  status, headers that matter and body.
- **Libraries**: call the public functions with representative arguments and
  record the return values and raised errors.
- **Database or file side effects**: record the resulting rows or files.

Record the outputs as files next to the tests (golden files, approved files,
snapshots: whatever the project's test framework calls them). The test
compares exactly.

**Which inputs.** Real inputs from production give the best coverage; ask the
user for sample files or requests, and keep them out of git if they are
confidential. Add inputs that exercise what upgrades tend to change:

- text outside ASCII (accents, other scripts, emoji) and different line
  endings;
- dates around month and year ends, daylight saving changes and leap days,
  in more than one time zone;
- numbers that round on a half, very large and very small values, division
  by zero;
- empty inputs, missing fields, the largest input that is still realistic;
- inputs that make the software fail, so its errors are recorded too.

## Non-determinism

Output that changes from run to run must be made stable before it can be
recorded:

- **Time and randomness**: fix them where the code allows it (an injectable
  clock, a seed, an environment variable). Change code for this only in the
  smallest way and only if the test cannot do it from outside.
- **Ordering**: hash and dictionary order, file listing order, query results
  without ORDER BY, parallel output. Sort in the test only where the order
  truly is not part of the behaviour.
- **Environment**: run with a fixed locale, time zone and encoding, and
  record which in UPGRADE-NOTES.md. Then run the safety net once more with a
  different locale and time zone if the software is used in more than one,
  because defaults for those change between versions.
- **Generated values** such as IDs and temporary paths: replace them with a
  placeholder in the comparison.

Every normalization is a place a change can hide. List each one in
UPGRADE-NOTES.md with its reason, and normalize only the value that varies,
never a whole field or line around it.

## Rules

- Record on the current version, before any upgrade step. Commit the
  recorded outputs (unless confidential) so the diff shows if they change.
- **Never re-record on the new version to make a test pass.** A difference is
  either explained (a default changed and the code is fixed to keep the old
  behaviour) or reported to the user. If the user accepts a changed
  behaviour, the output is re-recorded in its own commit and the decision
  goes into UPGRADE-NOTES.md.
- The safety net must be able to run on both versions while the upgrade is
  in progress, so a failure can be checked on the old version too.
- Write down what it does not cover: entry points without tests, code paths
  no input reaches, external systems that could not be called. The reviewer
  reads those parts of every diff with extra care.

## Without the current version

If the current version cannot be run on this machine, outputs cannot be
recorded from it. Do not record them on the new version instead. Ask the
user for one of these:

- installing the current version locally or in a container for the
  recording;
- the user recording the outputs on a machine that has it (give them the
  exact commands and inputs);
- existing outputs from production for known inputs (report files, exports,
  logs), used as the expected results.

If none is possible, say so in UPGRADE-NOTES.md: the upgrade then rests on
the existing tests and review alone, and the user decides whether to go on.
