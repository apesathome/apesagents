# apesagents — a curated library of OpenCode agents and skills

A staging library: agents and skills are researched upstream, adapted to
OpenCode V2, validated, and only then installed into a live config. This
repo was created **private** and is published only after a security
review passes (see the gate record in `CATALOG.md`).

The maintainer's planning document is private and not part of this public
repository.

The public catalog is capped at **10 agents** so it stays browsable. Private
agents are not catalogued here and never enter this repo.

Licence: the maintainer's own work in this repo is MIT (see `LICENSE`);
material imported from upstream carries its bundled upstream licence (see
`CATALOG.md`).

## Layout

| Path | What lives there |
|------|------------------|
| `agents/<id>.md` | Canonical agent definitions (Markdown body = system prompt) |
| `skills/<id>/SKILL.md` | Canonical skills (Agent Skills standard; `scripts/`, `references/`, `assets/` allowed) |
| `commands/<id>.md` | Canonical commands |
| `profiles/<name>.txt` | Named selections for a target: one `kind:id` per line |
| `CATALOG.md` | One card per item: fit, contract, safety, cost, provenance, maturity, privacy |
| `tools/` | `validate.py` (checks) and `sync.py` (install) |
| `upstream/` | Gitignored shallow reference clones. Never installed directly |
| `archive/` | Gitignored, local only. Superseded copies; never committed |

## Cherry-pick workflow

1. Find a candidate upstream. Note its licence and exact commit (SHA) in CATALOG.md.
2. Read the whole file. No licence = ideas only, rewritten in your own words.
3. Adapt: OpenCode V2 frontmatter, deny-by-default permissions, no model pin
   by default, no secrets, no machine-specific values.
4. Validate: `python3 tools/validate.py` must pass.
5. Trial: run it on a small real task in a scratch project; record the result
   in the catalog card (`untried` → `trial-passed` → `in-use`).
6. Install only via a profile and the sync tool (below), one target at a time.

## Install and rollback

```bash
python3 tools/sync.py profiles/software.txt <project>/.opencode          # dry-run: shows the diff, changes nothing
python3 tools/sync.py profiles/software.txt <project>/.opencode --apply  # installs, with .bak-<date> backups + manifest
opencode debug agents                                                    # verify what loads (in a fresh session in <project>)
```

Rollback: restore the `.bak-<date>` files (or delete the files listed in
the target's `.config-library-manifest`), then `opencode debug agents` again.
Replacing a live agent is staged: shadow install in one project first,
global last, never mid-task.

## Working on this repo

- Conventions: see `AGENTS.md`.
- Git commands are run by the maintainer, step by step; agents prepare and show.

## Maintenance: the monthly review

Agents and harnesses move fast; this library stays current through a
standing **monthly review**, led by the `architect` agent executing
it as ordinary plan tasks (one at a time, the maintainer approving each
cherry-pick, pin, install, and git step). `head-architect` owns the
planning/audit milestones around it; `librarian` sweeps the catalog
for staleness and proposes; `researcher` re-verifies upstream;
`developer` implements accepted updates; `reviewer` verifies;
`security-reviewer` gives the periodic working-tree pass. The
maintainer is the final approver throughout. There is deliberately
**no automation daemon**: the review runs in a session the maintainer
starts, on a machine that is on, with tokens budgeted for it.

Each monthly pass:

1. **Catalog freshness** (`librarian` proposes, `researcher` verifies):
   for every card — is the pinned SHA still what we read, has the
   licence or upstream repo changed, is the last-checked date ageing?
   Record a fresh last-checked date even when nothing changed
   ("checked, still current" is a finding worth keeping).
2. **Upstream & harness drift** (`researcher`): latest commits on
   each source repo vs our pins; OpenCode (and Claude, if built)
   spec changes to agents/skills/permissions/discovery; model
   availability for our pins. Bump a pin only after reading the
   diff and re-trialling the changed item.
3. **Quality gates** (`developer` + `reviewer`): `validate.py` and
   the test suite, scratch profile installs, `opencode debug agents`,
   one representative `@skill` load per changed skill.
4. **Lifecycle** (`librarian` + `architect`): soak outcomes move
   cards `untried → trial-passed → in-use` honestly; a trial failure
   sends the item back to `reject` (or to an improvement task) the
   same day, with the reason in its card. Retire candidates nobody
   will use; supersede, never silently delete.
5. **Security** (`security-reviewer`): working-tree pass on the
   gate criteria. The binding history-inclusive go/no-go was run
   once, right before the public flip (see the gate record in
   `CATALOG.md`).

**Event-driven checks** (any time, not just monthly): re-verify
licence + latest commit + pinned SHA before *every* cherry-pick;
re-check the relevant spec after any OpenCode/Claude upgrade; if a
pin stops resolving, fix the card and the file together.

**Baseline:** tranche-1 snapshots checked 2026-12-28; tranche-2
(mattpocock) pinned and checked 2026-12-29; live baselines seeded
2026-12-29; preliminary public-flip review 2026-12-29 (see CATALOG).
First monthly review therefore due **2027-01-29**.
