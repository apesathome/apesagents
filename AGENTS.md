# opencode config library

## What this is

A staging and curation library for OpenCode agents, skills, and commands.
Candidates are researched, adapted to OpenCode V2, validated, and only then
installed into a live config (`~/.config/opencode/` or a project's
`.opencode/`). The goal: for any project, select the optimal agents, and keep
them state of the art by maintaining them here.

Published as `apesathome/apesagents` on GitHub: created **private**, made
public only after the security-reviewer's go (see the gate record in
`CATALOG.md`). The public catalog holds at most **10 agents**, chosen to
be browsable.

## Goals and non-goals

- Goals: one canonical source per agent/skill with provenance; cherry-picked
  best ideas from upstream; Claude Code compatibility where it costs little.
- Non-goals: being a mirror of any upstream collection; bulk-importing
  hundreds of agents; replacing the private live-config repo;
  touching agents on other machines without the maintainer's explicit go-ahead.

## Language and environment

- Agent/skill files: Markdown with YAML frontmatter (OpenCode V2; skills also
  follow the portable Agent Skills spec, so `name` equals directory name).
- Tools: Python 3 standard library only, plus shell. No new dependencies
  without the maintainer's approval.
- Runs on: arm64 now; the library content is machine-independent.

## Public interface

- `agents/<id>.md` — canonical agent definitions (body is the system prompt).
- `skills/<id>/SKILL.md` — canonical skills, optionally with `scripts/`,
  `references/`, `assets/`.
- `commands/<id>.md` — canonical commands.
- `profiles/<name>.txt` — one `kind:id` per line; a named selection for a target.
- `CATALOG.md` — provenance and verdict for every item: upstream source, licence,
  pinned commit, last checked, kept/adapted/rejected and why.
- `tools/validate.py`, `tools/sync.py` — checks and installation (see README).

## Where to start

- `CATALOG.md` — what exists, where it came from, and what was decided.
- `README.md` — layout, cherry-pick workflow, install and rollback.

## Decisions

- Clean slate in `~/opencode/config/`; the live agents in
  `~/.config/opencode/agents/` stay canonical-in-use until a synced change
  is approved.
- Private-only agents are private-only: they live solely in the
  maintainer's private live-config repo and never enter this repo — not
  even while this repo is private, because a later public flip exposes
  full history. The same applies to host names, IPs, and internal paths
  in any file here.
- `archive/` is local-only and gitignored: it holds superseded copies
  (including unlicensed Mauk material and homelab agents) that must never
  be committed to this repo.
- Cherry-pick only: read every file before it enters the library; ideas may be
  rewritten in the maintainer's own words (e.g. `mauknl/opencode-work` has no
  licence: ideas only, nothing verbatim).
- No model pins by default (a pin bills even on a free parent session);
  a paid pin needs the maintainer's approval and a note in the catalog.
- Permissions deny by default; `.env` reads denied in read-only agents.
- No secrets, host credentials, or token-like strings anywhere in this repo.
- Git commands are run by the maintainer, step by step (teaching mode);
  agents prepare and show, the maintainer executes and confirms.

## Commands

- Validate: `python3 tools/validate.py` (must be silent-exit-0 before install)
- List what OpenCode loads: `opencode debug agents`
- Dry-run install: `python3 tools/sync.py <profile> <target>` (no `--apply`, nothing changes)
- Tests: `python3 -m unittest discover -s tests` — expected baseline: all green

## Conventions

- IDs are kebab-case and equal the file or directory name.
- Every agent/skill/command has a CATALOG entry before it is installed anywhere.
- `upstream/` holds shallow reference clones, is gitignored, and is never
  installed directly — only adapted copies under `agents/`, `skills/`, `commands/`.
- Superseded local copies go to `archive/<date>-<source>/` (gitignored,
  never committed) with a provenance note; nothing is deleted outright.
- The public catalog caps at 10 agents. A new agent displaces a weaker one
  or waits for a free slot; every catalog card carries fit, contract,
  safety shape, cost, provenance, maturity, and privacy class.
- Changing a live agent is one change at a time, with the rollback written
  down before the change (see README).
