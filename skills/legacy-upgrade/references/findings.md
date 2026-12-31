# Findings from our upgrades

What earlier upgrades taught us, beyond `languages.md` and the other
references. Grep it for the language or version at hand
(`grep -n -i 'java 17' findings.md`).

Only confirmed findings go here: a candidate from a project's
UPGRADE-NOTES.md is copied in after a person has checked it. A finding about
a language also updates its section in `languages.md` (and removes a
*(verify)* mark it confirms); a finding that refutes a rule corrects it
there.

## Entry format

```markdown
### <language> <from> → <to>: <one-line rule>

- Seen in: <project or repository>, <file and lines>, <date>
- What changed: <what broke or behaved differently on the new version>
- How it showed: <failing test, error message, different output>
- Kept the behaviour by: <the change that made the old behaviour hold>
- Evidence: <test name, input, number of cases affected>
```

Newest first. Keep each entry short enough to read in passing; link to the
project's UPGRADE-NOTES.md for detail.

## Findings

None yet.
