# Upgrade: <project name>

This repository is being moved from <language> <current version> to
<target version> with the same behaviour, and reviewed for security risks.
Every agent working here loads the `legacy-upgrade` skill before planning,
implementing or reviewing anything, and follows it. Where this file or
UPGRADE-NOTES.md says otherwise, they win.

- **Same behaviour.** The software must do exactly what it does on
  <current version>. Behaviour changes only with the user's approval,
  recorded in UPGRADE-NOTES.md.
- **Proof:** the baseline tests and the characterization tests, run with
  `<test command>`. Recorded outputs live in `<folder>` and are never
  re-recorded to make a test pass.
- **Smallest change:** dependencies only as far as the target needs; no
  refactoring, renaming or reformatting.
- **Security fixes** are separate tasks, after the user has approved the
  finding.
- **Confidential data:** <none, or which folders are kept out of git and
  must not be quoted in reports, plans, commit messages or comments>.
- **Inventory, steps and findings:** see UPGRADE-NOTES.md.
