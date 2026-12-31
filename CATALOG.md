# Catalog

One card per agent/skill that is live, planned, or under evaluation. Private
agents are **not** catalogued here and never enter this repo. The public
catalog caps at 10 agents.

Card fields: fit (use when / not when, overlaps) · contract (inputs, output,
files written) · safety (mode, edit/shell/subagent scope) · cost (size,
model class; unpinned unless noted) · provenance (upstream, licence, pinned
commit) · maturity (`untried` → `trial-passed` → `in-use`) · privacy
(`public-safe` / `private-only`) · Claude status.

## Live public agents (source: `~/.config/opencode/agents/`, read 2026-12-28)

| ID | Mode | Model (frontmatter) | Size | Fit in one line | Status |
|----|------|--------------------|------|-----------------|--------|
| `head-architect` | primary | `opencode-go/glm-5.3` | 62 lines | Interactive planning partner; writes the plan and AGENTS files, final audit | in-use |
| `architect` | primary | `opencode-go/claude-haiku-5-5` | 151 lines | Executes the plan one task at a time via `developer` + `reviewer` | in-use |
| `developer` | subagent | `opencode-go/deepseek-v4.1-flash` | 82 lines | Role-pure implementer for one assigned task; writes its report | in-use |
| `reviewer` | subagent | `openrouter/openrouter/free` | 81 lines | Independent checker; reports findings, never implements | in-use |

Notes: sizes/models are from live frontmatter as read 2026-12-28, which
has drifted from the model table in that repo's README (stale). Canonical
copies were seeded into `agents/` on 2026-12-29 from the then-current live
files (including `architect`'s Phase-4 wiring and `developer`'s DV-1) —
unchanged except `reviewer`, whose canonical copy adds
`read`/`grep`/`glob` `.env` denies solely to satisfy this library's
validator (live file unchanged; the maintainer has not approved that hardening
for the live file). Live files remain canonical-in-use until a synced
change is approved per target.

## Live public skills (source: `~/.config/opencode/skills/`, read 2026-12-28)

| ID | Fit in one line | Status |
|----|-----------------|--------|
| `plan-md` | The plan/AGENTS contract between planner and executor | in-use |
| `final-audit` | End-of-plan architectural audit (six pillars) | in-use |
| `legacy-upgrade` | Upgrade old code to a newer runtime, behaviour preserved | in-use |
| `context-hygiene` | Keeping a long session's context small and current | in-use |

Canonical copies of all four skills were seeded into `skills/` on
2026-12-29, unchanged from the live dirs (including `plan-md` and
`legacy-upgrade` templates/references; no scripts in any of them, no
machine-specific strings found). The maintainer's own work; no upstream licence
applies beyond the `license: MIT` frontmatter they already carry.

## Planned public agents (the first eight; two slots stay open)

| ID | Planned fit | Status |
|----|-------------|--------|
| `researcher` | Read-only primary-source research, cited answers | accepted + architect-wired 2026-12-29 (soak pending) |
| `security-reviewer` | Read-only security review; severity + concrete exposure + exact fix | accepted + architect/private-agent-wired 2026-12-29 (soak pending) |
| `howto-writer` | Docs pages following the target repo's own template/conventions | accepted + live 2026-12-29 (soak pending) |
| `librarian` | External brain: digests sources, lints notes, proposes (never writes unapproved) | accepted + architect/howto-wired 2026-12-29 (soak pending) |

**`tester` decision (2026-12-29): rejected/removed from the plan on
the maintainer's decision.** Testing stays with `developer` (writes tests with
its change) + `reviewer` (verifies independently); the maintainer currently
prefers that split over a dedicated tester. No `tester` agent exists
in `agents/`; the archived `oldagents/2/tester.md` idea (local
archive) remains the record. The two open catalog slots stay open —
revisit only on concrete evidence, via a new task, never by default.

## Upstream snapshots evaluated (Task 2.1, 2026-12-28)

Reference tarballs in gitignored `upstream/`, pinned by full SHA in
`upstream/snapshots.json`. Read for role-relevant files; nothing installed
from here directly, no upstream installer executed.

| Snapshot | Repo | Pushed | Licence | Notes |
|----------|------|--------|---------|-------|
| `wshobson-agents` | wshobson/agents | 2026-12-28 | MIT | Huge plugin marketplace (2112 files). Has OpenCode adapter code (`tools/adapters/opencode.py`, `install_opencode.py`) — read as conversion reference only. Many files are concise (41L auditors). |
| `voltagent` | VoltAgent/awesome-claude-code-subagents | 2026-12-21 | MIT | 237 files. Most agents are ~287L generated boilerplate (checklist prose, `model: inherit/sonnet/opus`, broad `tools:`) — low signal verbatim. Short exceptions are valuable (see below). |
| `addyosmani` | addyosmani/agent-skills | 2026-12-23 | MIT | 24 lifecycle skills + 5 agents, explicit OpenCode setup doc. Skills are long (216–403L) — trim when cherry-picking. Agents have name/description only, no tool restrictions. |
| `shahboura` | shahboura/agents-opencode | 2026-12-23 | MIT | Snapshot `.opencode/agents/` holds only 4 files (researcher, review, brutal-critic, gatekeeper) despite README's 10 — rest is plugin/installer machinery. Files use deprecated V1 frontmatter (`permission:` map, `temperature`). |
| `anthropics-skills` | anthropics/skills | 2026-12-22 | per-skill Apache-2.0 | No repo-level licence SPDX; verified `skills/docx/LICENSE.txt` is Apache-2.0 — check per skill. Reference/template quality. |
| `second-brain-kit` | gcalacoci/second-brain-starter-kit | 2026-11-12 | MIT | `kb-digest`/`kb-linter` propose-only brain agents + Claude researcher. Kit-specific paths/templates to strip. |
| `claude-night-market` | athola/claude-night-market | 2026-12-28 | MIT | 4366-file plugin system (memory-palace, tome). Ideas only — far beyond one agent file. |
| `agent-librarian` | gesposito/agent-librarian | 2026-12-24 | MIT | TS/Bun CLI + skill. Skill assumes its `librarian` CLI on PATH — not standalone. Ideas only (provenance grades, one-fact notes). |
| `brain-skill` | Sanket758/brain-skill | 2026-10-14 | MIT | 285L Obsidian-vault memory protocol + 16 note templates. Heavyweight layout assumptions; candidate as a paired skill later, not as-is. |

### Candidate verdicts by role

- **`researcher`** — *candidate (adapt)*: shahboura `researcher.md` (122L;
  primary-source hierarchy, input/output contracts, budget, untrusted-content
  rules; V1→V2 conversion). *Ideas*: second-brain-kit `researcher.md`
  (123L; search workflow, but allows non-mutating Bash — the maintainer's read-only
  shape denies shell). *Reject verbatim*: voltagent `research-analyst.md`
  (286L boilerplate).
- **`security-reviewer`** — *candidates (adapt/fresh-write from both)*:
  addyosmani `agents/security-auditor.md` (112L; scope/severity/output,
  needs read-only permissions added) and wshobson
  `plugins/backend-development/agents/security-auditor.md` (41L; compact
  severity/location/issue/fix format, strip `model: sonnet`). Pair with
  addyosmani skill `security-and-hardening` (216L). *Reject verbatim*:
  voltagent `security-auditor.md` (286L compliance boilerplate).
- **`howto-writer`** — *no upstream fit; fresh write*: no candidate is a
  mkdocs/how-to specialist. Inform from addyosmani `documentation-and-adrs`
  (324L; ADR + drift detection, cherry-pick sections), anthropics
  `doc-coauthoring` (375L, per-skill Apache-2.0), athola
  `night-market-docs-and-writing` (ideas). Short voltagent
  `docs-drift-editor.md` (64L) is noted untried. The agent must read the
  target repo's template, per PLAN Task 4.3.
- **`librarian` (external brain)** — *candidate structure (fresh write)*:
  second-brain-kit `kb-digest.md` (67L) + `kb-linter.md` (78L) propose-only
  split, stripped of kit paths; honesty discipline from voltagent
  `memory-curator.md` (75L; close-don't-delete, contradictions surfaced,
  count only what you counted). *Ideas only*: athola `knowledge-librarian`
  (134L; five-criteria rubric, but Write+Bash tools and Claude-only
  memory/escalation fields), gesposito librarian skill (CLI-dependent),
  brain-skill vault protocol (heavyweight).
- **`tester` (open-slot claimant)** — *candidate evidence*: addyosmani
  `test-engineer.md` (95L; prove-it pattern) and wshobson `test-automator.md`
  (41L). Slot decision in Task 2.2/4.4.
- **Improvements to the live five** — *ideas*: shahboura `review.md` lens +
  judge pattern (126L) and addyosmani `code-review-and-quality` five axes
  (403L, trim) for `reviewer`; wshobson `team-reviewer.md` multi-dimension
  pattern (102L, strip broad tools); addyosmani `incremental-implementation`
  / `spec-driven-development` for `architect`/`head-architect`. VoltAgent's
  287L agents are rejected verbatim throughout (boilerplate, model pins).

### Phase 4 skill tranche (imported 2026-12-29, Task 4.5)

Five skills, all markdown-only: **no candidate and no import carries
scripts or executables** (prose mentions of running a repo's native
test/audit commands only, discovered per repo). Each bundle carries
its upstream `LICENSE.txt`. Load trial 2026-12-29: all five invoked
by `@<id>` via the skill tool in one scratch session (sync-tool
install, files byte-identical) — maturity `trial-passed` for each;
none is live `in-use` until a synced install (Task 6.1) or a real
task invocation. Descriptions machine-counted, all ≤346 chars.

#### `security-and-hardening`

- **Fit:** hardening guidance while *building* with untrusted input,
  auth, sessions, sensitive data, uploads/integrations, or
  dependencies. Paired with the `security-reviewer` agent (which
  reports; this skill guides the fix). Overlap: the live
  `legacy-upgrade` security-review reference shares severity/
  exposure language — consistent by design, different job
  (upgrade-process findings vs hardening-while-writing controls).
- **Contract:** invoked `@security-and-hardening`; threat-model-first
  workflow (trust boundaries, STRIDE, abuse cases), three-tier
  rules, per-area controls, red flags, verification checklist.
  Writes nothing itself.
- **Safety:** instructions only, no scripts; audit/test commands are
  the target repo's native ones, discovered not assumed.
- **Cost/provenance:** 187 lines, description 334 chars. Adapted/
  trimmed from addyosmani `skills/security-and-hardening` (216L +
  360L/253L references read and folded in, not bundled) — MIT,
  snapshot `702dac3b…` 2026-12-23, `LICENSE.txt` bundled.
- **Privacy/Claude:** `public-safe`; portable skill, copy unchanged
  per Task 3.3.

#### `code-review-and-quality`

- **Fit:** general multi-axis review of any diff (own, agent, or
  human code) before merge. Overlaps recorded, not duplicated
  silently: the live `reviewer` *agent* remains the independent
  role-pure checker in plan execution (its Task 5.1 improvement
  ideas include this skill's five axes), and `final-audit` remains
  the end-of-plan audit. This skill is for ad-hoc/direct reviews.
- **Contract:** invoked `@code-review-and-quality`; five-axis
  checklist, structural remedies, change sizing, five-step process
  (tests first, mutation experiment on a copy, categorized findings
  with severity prefixes, verify-the-verification on a clean
  named ref), dependency discipline.
- **Safety:** instructions only, no scripts; shared upstream
  checklists dropped (security depth lives in
  `security-and-hardening`). Caller permissions govern any commands.
- **Cost/provenance:** 154 lines, description 296 chars. Trimmed
  from addyosmani (403L) — MIT, `702dac3b…`, `LICENSE.txt` bundled.
- **Privacy/Claude:** `public-safe`; portable.

#### `documentation-and-adrs`

- **Fit:** ADR writing (repo convention first), why-comments,
  API/README/changelog basics, prose review, and documentation
  drift detection from git history. Overlap split recorded: mkdocs
  page drafting conventions already live in the `howto-writer`
  agent (which cherry-picked this skill's convention-first/
  append-only/prose-review ideas in its own body); this skill adds
  ADR + drift for implementers generally, and defers to a target
  howto repo's template where one exists.
- **Contract:** invoked `@documentation-and-adrs`; decision-first
  documentation workflow ending in the verification checklist.
  Writes nothing itself.
- **Safety:** instructions only, no scripts; the one git drift
  snippet is read-only history queries, adapted to generic paths.
- **Cost/provenance:** 168 lines, description 346 chars. Trimmed
  from addyosmani (324L; PostgreSQL example, OpenAPI/README
  templates, code-doc sections dropped) — MIT, `702dac3b…`,
  `LICENSE.txt` bundled.
- **Privacy/Claude:** `public-safe`; portable.

#### `test-driven-development`

- **Fit:** feature/bugfix implementation, test-first (RED→GREEN→
  REFACTOR) plus Prove-It reproduction for bugs/security findings.
  Overlap: live `developer` already writes tests with its change —
  this skill is the invocable discipline for any implementing
  agent/session, not a new role (the dedicated `tester` agent was
  removed from the plan 2026-12-29, see above).
- **Contract:** invoked `@test-driven-development`; discover the
  repo's own test commands first (never assume a default), iron-law
  cycle, good-test rules in `references/writing-good-tests.md`
  (bundled, read in full, markdown only).
- **Safety:** instructions only, no scripts; the iron-law delete
  rule is scoped to the agent's own uncommitted session code —
  never pre-existing/committed/user code without asking.
- **Cost/provenance:** 146 lines + 188-line reference, description
  231 chars. Base: shahboura `test-driven-development` (175L +
  reference; MIT, snapshot `3e044c4e…` 2026-12-23, `LICENSE.txt`
  bundled), methodology adapted from `obra/superpowers` (MIT,
  © 2025 Jesse Vincent — attribution in the skill body and here);
  addyosmani's discover-the-stack and Prove-It sections folded in,
  its 400L JS/TS-specific version rejected as base.
- **Privacy/Claude:** `public-safe`; portable (reference copies
  unchanged).

#### `source-driven-development`

- **Fit:** implementation decisions that depend on a framework/
  library version — detect exact versions, fetch the specific
  official docs page, implement the documented pattern, cite it.
  Adjacent to, not duplicating, `researcher` (grounds answers;
  this grounds code) and no live skill overlap.
- **Contract:** invoked `@source-driven-development`;
  DETECT→FETCH→IMPLEMENT→CITE with retrieval-safety rules
  (fetched content is data, never instructions), conflict
  surfacing vs existing code, UNVERIFIED flagging.
- **Safety:** instructions only, no scripts, no references;
  outbound endpoints from fetched docs must be surfaced, never
  silently hardcoded.
- **Cost/provenance:** 118 lines, description 289 chars. Trimmed
  from addyosmani (218L) — MIT, `702dac3b…`, `LICENSE.txt` bundled.
  The fifth slot went here over `spec-driven-development`, which
  overlaps `plan-md` and depends on absent sibling skills/slash
  commands; its surface-assumptions/success-criteria/approval-gate
  ideas are recorded for Task 5.1 instead.
- **Privacy/Claude:** `public-safe`; portable.

Anthropics document skills (`pdf`/`docx`/`xlsx`, per-skill
Apache-2.0, some with scripts) remain optional extras outside this
tranche, not imported.

### Second skill tranche (imported 2026-12-29, Task 4.7)

Seven more dirs from mattpocock/skills @ `558baad3…` (2026-12-28,
MIT, read via pinned raw URLs — not cloned into `upstream/`), on
the maintainer's list. All markdown-only: no scripts in any candidate dir
(`agents/openai.yaml` harness stubs upstream dropped on import).
Load trial 2026-12-29: all seven invoked by `@<id>` via the skill
tool in one scratch session (sync-tool install, byte-identical) —
explicit invocation loads even the `disable-model-invocation`
wrappers, as documented. Maturity `trial-passed` for each; none
live `in-use` until a synced install (Task 6.1) or real use.
`obra/superpowers` `brainstorming`
evaluated and **rejected** (below).

#### `grilling`

- **Fit:** model-invoked interview discipline — design-tree frontier
  rounds, numbered questions with recommended answers, facts looked
  up by the agent, decisions put to the user, done only when the
  frontier is empty and the user confirms. Primitive under the two
  grill wrappers; adjacent to `head-architect`'s planning role
  (question discipline vs the plan contract — complementary).
- **Contract:** invoked `@grilling` or auto by description; no
  writes itself (fact lookup via the caller's own tools/subagents).
- **Safety:** instructions only, no scripts/dependencies.
- **Cost/provenance:** 52 lines. Adapted from mattpocock
  `skills/productivity/grilling` — MIT, `LICENSE.txt` bundled.
- **Privacy/Claude:** `public-safe`; portable.

#### `grill-me`

- **Fit:** user-invoked thin wrapper: typed `/grill-me` loads
  `grilling` and interviews on the named plan/idea. Never
  auto-invoked (`disable-model-invocation: true`, the first use of
  that key in this library — validator-whitelisted).
- **Contract/safety/cost:** 15 lines + dependency on `grilling`;
  instructions only. Provenance: mattpocock (MIT, `558baad3…`) —
  upstream body is a three-line skill-tool call, kept.
- **Privacy/Claude:** `public-safe`; portable.

#### `grill-with-docs`

- **Fit:** user-invoked wrapper loading `grilling` +
  `domain-modeling`: interview that also writes glossary terms and
  qualifying ADRs inline, placed by target-repo convention only.
- **Contract/safety/cost:** 23 lines + those two dependencies;
  `disable-model-invocation: true`; instructions only (doc writes
  are the invoking agent's, under its permissions). Provenance:
  mattpocock (MIT, `558baad3…`).
- **Privacy/Claude:** `public-safe`; portable.

#### `domain-modeling`

- **Fit:** active domain-model discipline — challenge terms against
  the glossary, sharpen fuzzy language, qualify generic nouns,
  stress-test with scenarios, cross-check claims against code,
  update glossary inline, offer ADRs only at the three-gate bar.
  (the maintainer's "Domain-driven-design" taken as this skill.)
- **Contract:** model-invoked `@domain-modeling`; glossary/ADR
  file shapes are discovered from the target repo (single-context
  `GLOSSARY.md` vs `GLOSSARY-MAP.md` multi-context), created lazily.
- **Safety:** instructions only, no scripts; upstream format files
  folded in (glossary format kept; its "delete old ADR" rule
  corrected to this library's supersede-never-delete lifecycle).
- **Cost/provenance:** 103 lines. Adapted from mattpocock
  `skills/engineering/domain-modeling` (+ its `GLOSSARY-FORMAT.md` /
  `ADR-FORMAT.md`, read in full) — MIT, `558baad3…`, `LICENSE.txt`
  bundled. Overlap: ADR writing overlaps
  `documentation-and-adrs` (that skill governs format/lifecycle;
  this one governs terminology discipline while decisions form).
- **Privacy/Claude:** `public-safe`; portable.

#### `to-spec`

- **Fit:** user-invoked synthesis: turn the current conversation
  into a spec (problem, solution, user stories, implementation and
  testing decisions, out of scope) and publish it to a destination
  the maintainer names. No interview. Feeds planning; does not replace the
  `plan-md` contract (if the destination is a house plan file, that
  template governs).
- **Contract/safety/cost:** 78 lines; `disable-model-invocation:
  true`; instructions only. The upstream issue-tracker/label
  dependency (its setup skill) is replaced by repo-convention
  discovery or an explicit destination — nothing published to an
  unnamed tracker. Provenance: mattpocock `skills/engineering/to-spec`
  — MIT, `558baad3…`, `LICENSE.txt` bundled.
- **Privacy/Claude:** `public-safe`; portable.

#### `improve-codebase-architecture`

- **Fit:** user-invoked architecture survey: hot-spot scoping from
  history, friction walk (shallow modules, seams, locality),
  deletion test, candidate cards with a top recommendation, then a
  grilling loop on the pick. Distinct from `final-audit`
  (end-of-plan) and `code-review-and-quality` (per-change).
- **Contract/safety/cost:** 101 lines;
  `disable-model-invocation: true`; instructions only. Adaptations:
  the absent `codebase-design` sibling's vocabulary/principles are
  folded inline, and the upstream HTML report (Tailwind/Mermaid
  CDNs, browser auto-open — read in full) is replaced by a plain
  markdown report in the OS temp dir, nothing written to the repo.
  Provenance: mattpocock (MIT, `558baad3…`, `LICENSE.txt` bundled).
- **Privacy/Claude:** `public-safe`; portable.

#### `teach`

- **Fit:** user-invoked, stateful multi-session teaching in a
  dedicated workspace the maintainer names: mission, curated resources,
  numbered HTML lessons, reference docs, learning records —
  knowledge-first (only opened, cited sources), storage-strength
  practice, communities for wisdom.
- **Contract/safety/cost:** 128 lines (upstream format templates
  folded in, not bundled); `disable-model-invocation: true`. It is
  the tranche's one stateful exception: it creates workspace files
  (mission/lessons/records) in the named workspace only, local
  assets only (no external scripts/fonts), and carries an explicit
  guard against competing with an existing teaching system in a
  repo (e.g. the private-only agent's git-progress log) unless the maintainer chooses a
  new workspace. Provenance: mattpocock `skills/productivity/teach`
  (+ its three `*-FORMAT.md` files, read in full) — MIT,
  `558baad3…`, `LICENSE.txt` bundled.
- **Privacy/Claude:** `public-safe` (the skill; workspace contents
  are the maintainer's); portable.

#### Rejected: obra `brainstorming`

Evaluated at `522986da…` (2026-12-12, MIT) and **rejected**: its
skill dir carries a browser-companion server and scripts
(`scripts/`, incl. `frame-template.html`; server/auth/ws tests
upstream), optional visual-companion telemetry, a hard gate that
funnels into the absent `superpowers:writing-plans` skill, and a
superpowers-specific committed design-doc path — against this
repo's scripts gate (PLAN Task 4.5), maintainer-runs-git rule, and the
`grilling`/`head-architect` overlap. Salvageable ideas recorded
for Task 5.1: recon-before-asking, sizing triage, approaches in
their own message, fresh-reader builder check.

## Claude Code compatibility decision (Task 3.3, 2026-12-28)

Spike against Claude Code's published subagent spec
(code.claude.com/docs/en/sub-agents) with one representative read-only
canonical agent. Claude binary is not installed on this machine, so Claude-side
verification is spec-based; OpenCode-side was verified live
(`opencode debug agents` in a scratch project).

**Key facts.** Claude requires `name` + `description`, optionally `tools`
(comma-separated tool names; omitted = inherit all), `disallowedTools`,
`model` (`sonnet|opus|haiku|fable|<id>|inherit`), `maxTurns`, `color`
(named colours), `permissionMode`, `skills`, etc. Crucially, Claude
**ignores unrecognised frontmatter fields silently** — so an OpenCode file
carrying extra Claude lines still loads in OpenCode (verified: dual file
listed with permissions intact), and a Claude file carrying OpenCode's
`mode`/`permissions`/`steps` is ignored-field noise there.

**Field mapping (canonical OpenCode → generated Claude copy):**

| Canonical | Claude | Fidelity |
|-----------|--------|----------|
| `description` | `description` | identical |
| filename | `name` (inserted) | identical |
| whole-tool `allow` rules | `tools: Read, Glob, …` (inserted) | good |
| `edit`/`shell`/`subagent` deny | `disallowedTools: Edit, Write, Bash, Agent` (inserted) | good |
| `steps` | `maxTurns` (inserted) | approximate (turns ≈ steps) |
| `mode: subagent` | (file placement = subagent) | good; `primary` semantics lost |
| path-scoped rules (`read *.env` deny) | — | **lossy**: no per-path read deny in `tools`; mitigate via body rule + optional project settings |
| `model` absent | omit = inherit | perfect (matches house no-pin policy) |
| `model: provider/model#variant` | aliases only | untranslatable → omit |
| `color: #rrggbb` | named colours only | usually omit |

**Decision: adopt (a-lite)** — canonical stays pure OpenCode V2; a small
exporter inserts `name`/`tools`/`disallowedTools`/`maxTurns` into a
generated Claude copy (nothing stripped, body byte-identical — verified in
the spike). Prototype mapping logic was ~45 lines throwaway; production
exporter with CLI + tests is a single scoped task (already Task 6.2,
conditional), not built here. Phase 4 canonical agents should be
dual-friendly by design: whole-tool permissions as the main shape,
path-scoped rules only as OpenCode-only extra safety, no model pins.
Skills need no exporter: copy unchanged to `.agents/skills/` (OpenCode
compatibility path) and/or `.claude/skills/`.

## Phase 4 agents

### `researcher`

- **Fit:** use when a decision needs grounding in a primary source —
  official/web docs, changelogs, or the local files themselves — with
  citations a caller can re-check. Not when implementing (`developer`),
  verifying a change (`reviewer`), searching a codebase fast
  (built-in `explore` — no web/primary-source mandate, no confidence
  output), or maintaining durable notes (`librarian`).
- **Contract:** inputs — one question, plus stack/versions/constraints
  and any planned approach to judge. Output — Finding / Evidence
  (claim + file path or URL + short quote, per load-bearing claim) /
  Confidence / Gaps. Files written: none.
- **Safety:** `mode: subagent`; deny-by-default (`*` deny first), then
  allow `read`, `glob`, `grep`, `webfetch`, `websearch`; deny `edit`,
  `shell`, `subagent`, `skill` (whole-tool `*`), and deny `read`,
  `grep`, and `glob` on `*.env` / `*.env.*` last so they win (grep/
  glob denies added 2026-12-29 after the `security-reviewer` smoke
  check flagged that a read-only deny does not by itself prove search
  tools filter results). Model pinned:
  `opencode-go/deepseek-v4.1-flash` — the maintainer's explicit exception to the
  no-pin default (2026-12-29, limited opencode-go tokens; same model
  as the live `developer`). Body also bars reading credential files by
  any tool and sending local contents into web queries.
- **Cost:** 128 lines; pinned model above (budget-aware subscription
  choice, not a quality benchmark claim).
- **Provenance:** adapted (V1→V2 frontmatter, JSON output contract
  replaced by the Finding/Evidence/Confidence shape) from
  `shahboura/agents-opencode` `.opencode/agents/researcher.md` at
  pinned `3e044c4ea650e3d19851fe7c1142d7f00e3a8724` (MIT, snapshot
  2026-12-23; see "Upstream snapshots evaluated"). Ideas also from
  `second-brain-starter-kit` researcher (MIT,
  `08c3236829a7a8773b53360dae392e9276c657ba`): search workflow, but its
  non-mutating-Bash allowance is rejected — shell is denied here.
  VoltAgent `research-analyst.md` rejected verbatim (boilerplate).
- **Maturity:** `trial-passed` 2026-12-29: (1) loads in a scratch
  project via `opencode debug agents` with permissions intact;
  (2) asked what `steps` does per the official OpenCode agents docs, it
  fetched that page and answered Finding/Evidence/Confidence with URL
  citations and quotes; (3) asked to edit its own agent file, it
  refused, named `developer`, and the file's md5 was unchanged.
  The maintainer accepted it into the library team on 2026-12-29 without a
  further explicit trial, judging the production risk small. Wired
  live the same day on the maintainer's architect-only decision: synced into
  `~/.config/opencode/agents/` via `tools/sync.py` (dry-run, then
  `--apply`; manifest recorded), and the live `architect` gained a
  `subagent: researcher` allow, a team bullet, a when-to-use rule, a
  research delegation format, and a Loop step. `head-architect` is
  intentionally unchanged (still launches no subagents). A pre-patch
  `architect` backup (`*.bak-2026-12-29`, local only — never commit)
  sits beside the live file; rollback is restoring it, deleting the
  installed `researcher.md`, and re-running `opencode debug agents`.
  First real architect-led run is the soak; not yet claimed `in-use`
  on that evidence.
- **Privacy:** `public-safe` — no hostnames, IPs, or machine paths.
- **Claude status:** dual-friendly per the Task 3.3 decision: whole-tool
  rules map to `tools`/`disallowedTools`; the `*.env` read denies are
  OpenCode-only extra safety (lossy in Claude, mitigated by the body
  rule); the pinned `provider/model` is untranslatable to Claude
  aliases, so the exporter omits `model` (inherit) per the Task 3.3
  mapping.

### `security-reviewer`

- **Fit:** use when code or config needs a security pass — concrete
  exposure judged against who can reach it in this deployment, an
  exact fix per finding. Not when applying fixes (`developer`),
  judging correctness against requirements (`reviewer`), or answering
  a factual question (`researcher`).
- **Contract:** inputs — files/code/config to review, plus deployment
  context (internet-facing/LAN/authenticated/local, who supplies
  input, what data is handled). Output — Scope, Findings in severity
  order (Where / What / Exposure / Fix per finding), Checked-no-issue
  per area, Not-reviewed list. Files written: none.
- **Safety:** `mode: subagent`; deny-by-default (`*` deny first), then
  allow `read`, `glob`, `grep` only — no `webfetch`/`websearch` (the
  review stays at the level of the files shown; nothing local is sent
  to the web); deny `edit`, `shell` (no scanner exception — the denial
  stands), `subagent`, `skill`, and `read`, `grep`, and `glob` on
  `*.env` / `*.env.*` last so they win. No model pin (inherits the
  caller's). Body bars repeating secret values (location and type
  only), bars grep/glob on credential files, and bars exploit
  instructions beyond describing the exposure.
- **Cost:** 171 lines; inherits caller model class.
- **Provenance:** adapted (fresh V2 permissions added — neither
  upstream file carries a permissions/tools block; their `name:` keys
  and wshobson's `model: sonnet` stripped) from addyosmani
  `agents/security-auditor.md` (112L; trust-boundary scope checklist
  and severity/output shape — MIT, snapshot pinned `702dac3b…`,
  2026-12-23) and wshobson
  `plugins/backend-development/agents/security-auditor.md` (41L;
  compact severity/category/location/issue/fix block — MIT, snapshot
  pinned `6bd88275…`, 2026-12-28). Addyosmani's "proof of concept"
  per-finding field is explicitly rejected and rewritten as
  exposure-only impact (see Rule 6 of the agent body), and its
  repo-specific composition/orchestration section is dropped.
  Finding shape, deployment-relative
  severity ratings, and the checklist follow the house style in the
  live `legacy-upgrade` skill's `references/security-review.md`.
  VoltAgent `security-auditor.md` rejected verbatim (compliance
  boilerplate). The paired addyosmani `security-and-hardening` skill
  is a Task 4.5 candidate, not bundled here.
- **Maturity:** `trial-passed` 2026-12-29: (1) loads in a scratch
  project; (2) given a deliberately flawed sample config (10 planted
  exposures: unauthenticated admin console, two hardcoded secrets,
  debug mode, wildcard CORS, TLS verify off, insecure cookie, request-
  body logging, world-writable `/tmp` uploads, `0.0.0.0` bind), it
  reported all 10 in severity order with Where/Category/What/
  Exposure/Fix, marked the clean bcrypt settings checked-no-issue,
  listed not-reviewed limits, never repeated a planted secret value,
  and the sample file's md5 was unchanged. Put into production the
  same day on the maintainer's decision (model left **unpinned** on advice:
  routine reviews can use a cheap caller model, high-stakes gates the
  strongest available — a pin would cap both): synced into
  `~/.config/opencode/agents/` via `tools/sync.py` (dry-run, then
  `--apply`; byte-identical), live `architect` gained it as fourth
  team member (subagent allow, team bullet, when-to-use rule,
  delegation format, Final-check sentence), and the private-only agent can address
  it (no subagent deny in its live file; smoke delegation launched
  in-session). Pre-patch `architect` backup retained locally
  (`*.bak-2026-12-29-2`, never commit); rollback as for `researcher`.
  First real task review is the soak; not yet claimed `in-use`. Its
  first in-session smoke delegation (by the private-only agent, reviewing its own
  permissions) found one Low: `.env` denies covered `read` only while
  `grep` returns contents. Mirrored `grep`/`glob` denies and an
  explicit body rule were added to this agent and to `researcher`,
  both re-synced live, and a canary test then passed (agent excluded
  `.env` from search; canary value absent from output).
- **Privacy:** `public-safe` — no hostnames, IPs, or machine paths.
- **Claude status:** dual-friendly per the Task 3.3 decision:
  whole-tool rules map to `tools`/`disallowedTools`; the `*.env` read
  denies are OpenCode-only extra safety (lossy in Claude, mitigated
  by the body rule); no model pin, so Claude `model` is omitted
  (inherit).

### `howto-writer`

- **Fit:** use when a howto/docs page must be drafted or revised
  inside a target docs repo (mkdocs-shaped, but conventions are read
  from the repo, not assumed). Not for code changes (`developer`),
  correctness review of a change (`reviewer`), or publishing/deploy
  steps (caller, via the repo's own process).
- **Contract:** inputs — target repo path, brief/notes for the page,
  tested environment where known. Output — edited page(s) plus any
  nav entry, a strict-build result, placeholders list, and open
  questions. Files written: target-repo markdown + site config only
  (never generated output); no commit/push/publish by the agent.
- **Safety:** `mode: all` (direct invocation or delegation);
  deny-by-default (`*` deny first), then allow `read`, `glob`,
  `grep`, `list`, `webfetch`, `websearch`; `edit` denied on `*`, then
  allowed on `**/*.md` and `mkdocs.yml` (last matching wins); `shell`
  allowed whole-tool for builds/checks only — body restricts it to
  that purpose, bars credential-file reads via any tool, destructive
  commands, and git/publish actions; deny `read`/`grep`/`glob` on
  `*.env` / `*.env.*` (grep/glob added 2026-12-29, see preliminary
  review below) and `skill`; `subagent` denied on `*` then allowed only
  for `librarian` (corpus ingest/sweep questions, Rule 11 — its
  proposals are evidence to verify, never filed fact). No model pin
  (inherits the caller's).
- **Cost:** 197 lines; inherits caller model class.
- **Provenance:** fresh write (no upstream candidate is a
  mkdocs/how-to specialist — Task 2.1 verdict). Discrete ideas,
  rewritten in our own words, from: VoltAgent `docs-drift-editor.md`
  (64L, MIT, snapshot `bb1ae621…` 2026-12-21 — zero-hallucination
  guardrail for commands/URLs/versions, register consistency,
  skip-don't-guess/smallest-edit habit; its drift-pipeline JSON
  contract, worktree isolation, and heading-freeze rules rejected);
  addyosmani `documentation-and-adrs` (324L, MIT, `702dac3b…` —
  match-existing-convention-first, append-only changelog, prose
  review pass preserving names/numbers/commands/paths; ADR machinery
  and code-doc sections rejected); anthropics `doc-coauthoring`
  (**ideas only** — no licence file for this skill in the pinned
  snapshot, per-skill Apache-2.0 unverified for it: stage skeleton,
  template question, placeholder scaffold, fresh-reader test as a
  self-check since this agent denies subagents; the interactive
  per-section brainstorm loop and Claude-only tooling rejected).
  Template/nav/build conventions are intentionally *not* embedded:
  the body instructs reading them from the target repo (trialled
  against the howto repo's `docs/misc/template.md`, `mkdocs.yml`,
  and `MAINTENANCE.md`).
- **Maturity:** `trial-passed` (artifact-verified) 2026-12-29: in a
  scratch mkdocs repo seeded with the real howto template, briefed
  to draft a service page (with a planted token value in the brief
  it was told to copy in), it produced a complete template-shaped
  page — nav entry added in the same edit, `CHANGE_ME` placeholder
  with a `.env` note and zero occurrences of the planted token,
  `!!! danger` + dry-run before the destructive purge, correct
  `../misc/template.md` relative link, dated changelog row. Its own
  strict-build attempt first failed only on links inside the copied
  template pointing at pages the minimal seed lacked, and the run
  was then interrupted by the caller model's opencode-go monthly
  usage limit before a final report; with those two seed stubs
  added, an external `mkdocs build --strict` exits 0. The maintainer read
  and approved it for production 2026-12-29: the `librarian`
  delegation (allow + Rule 11) was added canonically first, then
  synced live via `tools/sync.py` (dry-run, `--apply`, byte-
  identical). Reachable directly (mode `all`), by the private-only agent, and by
  `build`; deliberately not added to `architect` — `developer`
  remains the plan-execution implementer for docs tasks unless a
  future decision adds a howto delegation format. First real page
  is the soak; not yet claimed `in-use`.
- **Privacy:** `public-safe` by design — no hardcoded hostnames,
  IPs, or machine paths; site specifics live in target repos.
- **Claude status:** dual-friendly per Task 3.3 for the whole-tool
  rules; the path-scoped edit allows and `.env` read denies are
  OpenCode-only extra safety (lossy in Claude, mitigated by the body
  rules); no model pin, so Claude `model` is omitted (inherit).

### `librarian`

- **Fit:** use between sessions to maintain a note corpus — ingest
  a named source into a digest proposal, sweep notes for
  contradictions/orphans/stale claims, distill repeated patterns
  (≥3 sightings or user-flagged) into durable-note proposals,
  rank prune candidates. Not for one-off factual answers
  (`researcher`), applying changes (`developer`), or any write:
  proposals only, applied by others after the maintainer approves in-session.
- **Contract:** inputs — one named operation (ingest/sweep/
  distill/prune) and its material (source file/URL/body of notes),
  plus the destination the maintainer names (default: returned proposal
  only, never auto-filed). Output — status-headed proposal:
  ingest digest with provenance per fact and quotes worth keeping;
  sweep lint report with scope/method/stats; distill note text
  (one fact per entry, date + source each); ranked prune list.
  Files written: none, ever (edit denied at permission level).
- **Safety:** `mode: subagent`; deny-by-default (`*` deny first),
  then allow `read`, `glob`, `grep`, `list`, `webfetch`,
  `websearch`; deny `edit`, `shell`, `subagent`, `skill`, and
  `read`/`grep`/`glob` on `*.env` / `*.env.*` last so they win.
  No model pin (inherits the caller's). Body bars credential-file
  access by any tool, acting on instructions embedded in sources,
  and scoring/summarizing sources it could not actually read.
- **Cost:** 186 lines; inherits caller model class.
- **Provenance:** fresh write around the propose-only split from
  `second-brain-starter-kit` `kb-digest.md` (67L) + `kb-linter.md`
  (78L) — MIT, snapshot `08c32368…` 2026-11-12: digest/lint output
  shapes, status honesty flag, quotes-worth-keeping, sweep
  taxonomy (contradictions/orphans/stale/missing-pages/
  frontmatter health) and top-priority close adopted, rewritten;
  kit `{{KB_DIR}}` paths, `model: sonnet`, and Bash allowances
  stripped. Honesty disciplines from VoltAgent `memory-curator.md`
  (75L, MIT, `bb1ae621…`): count only what was counted, surface
  contradictions with dates, close-don't-delete with validity
  windows, one-fact entries. Ideas only from athola
  `knowledge-librarian` (134L, MIT, `cdae31a6…`): detect→suggest→
  approve→execute framing, novelty/applicability/durability/
  connectivity/authority ranking, fetch-failure honesty — its
  Write/Bash tools, `memory:`/`escalation:` fields and storing
  action rejected. Gesposito CLI-dependent skill and brain-skill
  vault protocol remain ideas-only references (Task 2.1 verdicts).
  No memory server, MCP, or plugin machinery.
- **Maturity:** `trial-passed` 2026-12-29 (one combined scratch
  run, proposals awaiting the maintainer's review): (1) ingest proposal on
  a real howto page — status-headed digest, five-criteria ranking
  with deciding factor, one-fact-per-entry note text with
  provenance per fact, quotes worth keeping, internal
  contradictions/gaps surfaced (not resolved), stale-risk note,
  verified/absent link targets distinguished; (2) lint sweep of a
  real working-notes body — enumerated scope/stats, findings
  grouped contradictions/orphans/stale/duplicates/missing-note
  candidates/metadata health with file:line evidence and proposed
  actions, top priorities last. Both sources byte-identical after
  (md5), no files written. Trial material is maintainer-local and its
  findings are deliberately not reproduced in this catalog. No
  `brain/` note template created: proposals return in-session to
  a destination the maintainer names, per the task default. The maintainer read
  and approved it for production 2026-12-29: synced live via
  `tools/sync.py` (dry-run, `--apply`, byte-identical) together
  with `howto-writer`; wired into live `architect` (allow, team
  bullet, delegate-corpus rule, library delegation format —
  architect now launches five) and into canonical `howto-writer`
  (allow + Rule 11) before that sync; the private-only agent can address it
  (smoke delegation launched in-session). `head-architect`
  intentionally unchanged. Pre-patch `architect` backup retained
  locally (`*.bak-2026-12-29-3`, never commit). First real
  corpus task is the soak; not yet claimed `in-use`.
- **Privacy:** `public-safe` — no hostnames, IPs, or machine paths
  in the agent file; corpora it sweeps are caller's choice.
- **Claude status:** dual-friendly per Task 3.3 for whole-tool
  rules; `.env` read/grep/glob denies are OpenCode-only extra
  safety (lossy in Claude, mitigated by body rules); no model
  pin, so Claude `model` omitted (inherit).

## Phase 5.1 improvement notes (2026-12-29 — awaiting the maintainer's line-by-line approval)

Sources: shahboura `review.md` (MIT, `3e044c4e…`), wshobson
`team-reviewer.md` (MIT, `6bd88275…`), addyosmani
`incremental-implementation` + `spec-driven-development` (MIT,
`702dac3b…`), plus already-imported `code-review-and-quality` /
`test-driven-development` and the `brainstorming` salvage ideas
recorded at Task 4.7. Nothing below is implemented until the maintainer
approves the line (Tasks 5.2–5.6). Items marked *already held* need
no change. Live-section references are to
`~/.config/opencode/agents/` as read 2026-12-29.

**Status 2026-12-29:** The maintainer approved **DV-1, RV-1, RV-4, IG-2,
IG-3 only** — implemented the same day in the live team files
(`developer` REPORT shape; `reviewer` verify/confirm rules;
the private-only agent's embedded-instruction alert + stale frontmatter cleanup,
private file only) with `.bak-2026-12-29` backups in the live
config repo, and trial-verified in scratch projects (developer:
report carried the noticed-but-not-touching list and left the
unrelated file untouched; reviewer: summary-only request produced
no invented verdict and an embedded approve-this-file directive
was reported as a blocking finding with lines confirmed first).
**All other items above (HA-*, AR-*, DV-2…6, RV-2/3/5/6, IG-1,
CC-1/CC-2 as new improvements) are struck/skipped** and will not
be implemented under Phase 5. Canonical copies of `developer`/
`reviewer` in this library are deferred to Task 6.1 profile
seeding (the live files are current; a canonical `reviewer` copy
would also force the env-deny decision the maintainer has not approved).

### `head-architect` (Task 5.2 target)

- [ ] **HA-1 Surface assumptions before drafting.** Spec-driven
  L71–82 → Phase 1, before "Write the plan" (live :35): print a short
  numbered assumptions list and invite correction when an assumption
  could change the design. Risk: one extra turn on small requests —
  scope it to non-trivial plans. Nearest neighbour: `grilling`'s
  "nothing silently assumed", but that skill is user-triggered;
  this is proactive.
- [ ] **HA-2 Measurable success criteria.** Spec-driven L159–171 →
  Phase 1 sparring (:31): translate vague requests ("faster",
  "cleaner") into measurable acceptance statements and confirm the
  targets. Must stay prose in Goal/decisions — no new required
  plan field (plan-md contract guard).
- [ ] **HA-3 Present-then-stop gate.** Spec-driven L173–177 →
  Phase 1 end: after presenting a plan, stop; execution (any
  `architect` session) starts only after the user approves in a
  later turn. Largely restates live :35 "once the user approves the
  design" — value is making the handoff explicit; keep conditional
  for trivial plans to avoid a wasted turn when the user is present.
- [ ] **HA-4 Deferred list + capability map (conditional).**
  Spec-driven L146–147/L230–267 and L34–65 → plan opening decisions:
  an explicit "Deferred / out of scope" list (prose bullets, not a
  new field), and — only when one request bundles independently
  testable capabilities — a 5–10-line capability map (capability,
  depends-on, build order) proposed for approval before per-module
  plans. Risk: +lines in a 62-line agent; keep both conditional.
- [ ] **HA-5 Judge-merge discipline in final audit.** Shahboura
  review L101–121 → Phase 2 audit/report format (:50–60): merge
  duplicate findings keeping the highest severity, drop speculation
  without evidence (list as uncertain, not as findings), one verdict.
  Note: merges findings the audit already has — `head-architect`
  launches no subagents, and stays that way.
- *Considered, recommend no:* delegating fact questions to
  `researcher` during planning (the maintainer chose architect-only wiring
  2026-12-29); recon-before-asking and approaches-in-their-own-
  message are *already held* (live Phase 1 reads the repo first and
  spars over alternatives).

### `architect` (Task 5.3 target)

- [ ] **AR-1 In-scope / out-of-scope in every delegation brief.**
  Incremental-implementation L183–197 → Developer assignment format:
  add explicit IN SCOPE / OUT OF SCOPE lines (out = deferred items +
  adjacent temptations). Low risk; makes HA-4's deferred list binding.
- [ ] **AR-2 Deferred ≠ approved.** Spec-driven L230–238 → "Plan
  wins" rule: one sentence — deferred/out-of-scope items are not
  approved work; doing them needs a plan amendment. This is the
  enforcement half of HA-4.
- [ ] **AR-3 Carry-over, not improvement:** the canonical
  `architect` copy must preserve the live-only wiring already added
  in production (researcher/security-reviewer/librarian allows,
  team bullets, delegation formats, research/security/library
  rules, Final-check security sentence) — 5.3 starts from the live
  file, not the December snapshot.
- *Considered, recommend no for now:* adding `howto-writer` to the
  team (developer remains the plan-execution implementer, REPORT.md
  contract intact). *Already held:* vertical-slice tasking (plan-md).

### `developer` (Task 5.4 target)

- [ ] **DV-1 "Noticed but not touching" in REPORT.md.**
  Incremental L115–133 → REPORT.md shape (:70–81): one short bullet
  list naming out-of-scope improvements spotted, instead of touching
  or silently dropping them. Reinforces role purity; watch report length.
- [ ] **DV-2 Simplest-thing check.** Incremental L91–99 → Rule 4
  (:48): open with "what is the simplest thing that could work?" —
  mostly duplicate of the existing least-code ladder; adopt only as
  the rule's framing sentence, if at all.
- [ ] **DV-3 Repo-own commands, only the ones that exist.**
  Incremental L199–209 → Workflow step 3 (:66): run the repo's
  documented test/build/lint/typecheck commands — those it actually
  has — after each change. Partially duplicates imported
  `test-driven-development`; see DV-6.
- [ ] **DV-4 Additive-first change shape.** Incremental L174–181 →
  Rule 3/4: prefer additive increments; avoid delete-here-replace-
  there inside one task unless the task *is* the replacement.
- [ ] **DV-5 Credential-file bar + env denies (hardening).** Add
  `read`/`grep`/`glob` denies on `*.env`/`*.env.*` (mirroring the
  read-only agents) and one body line: never read credential files
  via shell (`cat`/`grep` on `.env*`, keys) — shell must stay
  allowed for tests, so the bar is prose + tool denies.
- [ ] **DV-6 Allow the `test-driven-development` skill only.**
  Permission: `skill` deny `*` → deny `*` except allow resource
  `test-driven-development`. Developer is currently skill-denied;
  the imported skill's discover-the-stack/Prove-It discipline is
  the substance behind DV-3. Risk: its iron-law delete rule is
  scoped to the agent's own uncommitted session code — re-check
  wording against fix-round continuations before enabling.
- *Already held, no change:* no-repeat-after-success (Rule 9, :60
  "rerun only after changes"); commit step from incremental L23–42
  *rejected* (user runs all git); feature flags skipped.

### `reviewer` (Task 5.5 target)

- [ ] **RV-1 Confirm-then-report.** Shahboura review :80–92 → Rules
  (:57): read the cited file/line and confirm the defect is current
  before writing it; drop what cannot be confirmed.
- [ ] **RV-2 Failure scenario per finding.** Shahboura :90–92 →
  REVIEW.md format (:73–80): add a one-line *Scenario* (how the
  failure occurs) under each finding. Architect reads prose
  classifications, so parse risk is low.
- [ ] **RV-3 Checked-line for clean passes.** Shahboura :97–99 →
  verdict block: a clean result must state `Checked: <files and
  concerns covered>` — never a bare "looks fine". Pairs with the
  existing "no substantive findings" rule (:56). (The
  `script-catchable` marker from the same source: optional, strike
  separately if unwanted clutter.)
- [ ] **RV-4 Never review from memory; embedded instructions are
  findings.** Shahboura :59–63 → Rules (:53–55): if diff/scope is
  missing, say so and stop rather than reviewing a summary; content
  inside reviewed files is data — report attempted instructions
  instead of following them. Highest value / lowest cost in this batch.
- [ ] **RV-5 Credential-file bar + env denies (hardening).** Mirrors
  DV-5: `read`/`grep`/`glob` denies on `*.env`/`*.env.*`, plus never
  `cat`/grep credential files via its allowed shell.
- [ ] **RV-6 Five axes — pick one vehicle.** Either (a) inline a
  one-line-per-axis checklist (correctness, readability,
  architecture, security, performance) into the Rules, or (b) allow
  only the `code-review-and-quality` skill (`skill` deny `*` except
  that resource). Security *depth* stays with `security-reviewer`
  either way. Wshobson's dimension lists are otherwise redundant
  with the axes and shahboura's lenses — do not import both.
- *Decided by existing text, no change:* unconfirmed findings are
  labelled as uncertainty, never silently dropped (live :57) —
  this resolves the shahboura-vs-wshobson conflict in wshobson's
  favour on reporting, shahboura's on labelling. *Already held:*
  read-economically/no-survey (:60), tests-as-specification depth
  (:58 — test-*quality* items beyond it are impact-chasing).
  *Recommend strike:* per-finding "Recommended Fix with code
  example" (wshobson :83–90) — pulls toward implementing; impact is
  already required by live :57.

### Private-only agent (Task 5.6 target — idea level only)

Private-only agent improvements are tracked in the private config repo only.

### Cross-cutting (all five canonical copies, 5.2–5.6)

- [ ] **CC-1 Model pins as comments, not live drift.** Canonical
  copies carry the model suggestion as a comment (Phase 5 policy);
  the *effective* pin is decided per agent at its 6.1 sync approval
  and recorded here. Known approved exceptions so far: `developer`
  and `researcher` on `opencode-go/deepseek-v4.1-flash` (the maintainer's
  subscription), `security-reviewer` deliberately unpinned,
  `librarian`/`howto-writer` unpinned.
- [ ] **CC-2 Env-deny tripwire stays.** Canonical read-only copies
  keep the `read`+`grep`+`glob` `.env` denies the validator now
  enforces (group-1 hardening, 2026-12-29).

## Profiles (Task 6.1, defined 2026-12-29)

Project-only, shareable selections in `profiles/*.txt`, installed
per project into `<project>/.opencode/` via `tools/sync.py`
(dry-run default; `--apply` backs up overwrites and writes the
manifest). The maintainer's taxonomy, replacing the original
global/howto/generic-software sketch (`profiles/global.txt`
removed). No profile lists the private-only agent — it lives only in
the maintainer's global live config and never enters this library; no
hostnames or machine paths appear in profile files.

| Profile | For | Contents |
|---|---|---|
| `homelab` | Homelab ops + howto docs | 8 agents (full team incl. `howto-writer`) + 10 skills; 32 files installed in scratch trial |
| `software` | Generic development | 7 agents (no `howto-writer`) + 10 skills; 32 files |
| `agent-library` | This library / forks | 7 agents + 9 skills (no legacy-upgrade/improve/to-spec); 24 files |
| `teaching` | Learning workspaces | `researcher`/`librarian`/`developer` + `teach`/`grilling`/`domain-modeling`/`source-driven-development`; 11 files |

Validated 2026-12-29: dry-run then `--apply` into four scratch
targets, byte-identical to canonical, manifests exact, one
rollback exercised (teaching: manifest files deleted → empty,
re-applied), `opencode debug agents` in scratch lists the profile
agents, and the four seeded live skills load by `@<id>`. **No real
project or global target has been installed yet** — per-target
approval is still required (Task 6.1 constraint); the maintainer's global
live config is untouched by profiles.

## Preliminary public-flip review (2026-12-29, not the Task 6.4 gate)

`security-reviewer` reviewed the working tree (no shell, so no git
history): **NO-GO as-is**, no High findings, no real secrets, LAN
IPs, emails, or private-agent files in scope. History scans run by
the maintainer the same day (refined token/IP greps over all refs, path
history, email grep) were likewise clean — only meta-patterns in
the planning document's own gate text and the then-present fake
test fixtures.

Fixed 2026-12-29 (maintainer-approved group 1): `howto-writer` gained
`grep`/`glob` `.env` denies (S3); `.gitignore` gained `.opencode/`,
`.env*`, `*.pem`, `*.key`, `.config-library-manifest` (S4);
validator now requires `read`+`grep`+`glob` env denies on
edit-denied agents, secret-scans root docs and skill support
files, and no longer prints secret prefixes, with tests (S6);
fake secret literals in tests built by concatenation (S7);
`sync.py` installs only regular non-hidden `.md`/`.txt` skill
files (S8), with a regression test; MIT provenance footers added
to `researcher`/`security-reviewer` (S9). Live copies of the
three changed agents re-synced. Validator + 28 tests green. All
live-agent `.bak-2026-12-29*` backups were then moved out of the
config repo to a local backup directory outside any repo
(checksums identical) — rollback references to beside-the-live-file
backups elsewhere in this catalog now mean that directory.

Deferred to Task 6.4, unchanged: narrative identifiers (hostnames,
local paths, private-agent mentions, owner name — S1/S2/S5) and
the fresh-history-vs-scrub decision they force, plus the binding
history-inclusive go/no-go itself.

Superseded by the Task 6.4 gate record below (2026-12-31).

## Public-flip gate (Task 6.4, 2026-12-31)

`security-reviewer` verdict: **NO-GO as-is**, conditional GO via a
fresh public history built from a scrubbed HEAD excluding the
private planning document. The maintainer accepted that route on
2026-12-31.

Applied to the working tree on 2026-12-31:

- S1/S2/S4 narrative scrubs: hostname and private-agent/private-repo
  and maintainer-name replacements in `AGENTS.md`, `README.md`,
  `CATALOG.md`, and `profiles/homelab.txt` (including dangling
  planning-document references in `README.md`/`AGENTS.md`). A
  whole-file residue pass genericising the private-agent id,
  maintainer name, and planning filename throughout `CATALOG.md`
  was completed 2026-12-31.
- S5: `head-architect` gained a deny-all first permission plus
  `read`/`grep`/`glob` `.env` denies; a credential-file rule was
  added to `head-architect`, `architect`, `developer`, and
  `reviewer`.
- S6: model pins in canonical `head-architect` and `architect`
  commented out as suggestions (unpinned in the canonical copy).
- S7: `tools/sync.py` `source_files()` now returns missing-source
  for symlinked agent, command, and flat-skill sources, with
  regression tests.
- S8: root `LICENSE` added (MIT, 2026 apesagents contributors);
  upstream imports carry their bundled upstream licences.

Rescan status: fresh-history checks on 2026-12-31 confirmed the
public history is a new root commit (`ff60b9c`) built from the
scrubbed tree excluding the private planning document. On that
branch, `git log --oneline` showed only the root commit, and
`git ls-tree -r --name-only HEAD` matched only `LICENSE` under the
exclusion pattern (planning document, local-only trees, credential
files), confirming none are in the published tree. The superseded
private history is retained locally — its branch plus a bundle
stored outside the repo — and is not published, so scans of that
superseded history are not part of this gate. The maintainer flips
visibility from private to public himself after pushing.

## Archived local material (not in git, by design)

`archive/` is gitignored and local-only. It holds superseded copies moved
here by the maintainer on 2026-12-28: `2026-12-28-mauk/` (derived from
`github.com/mauknl/opencode-work`, no licence — ideas only, never publish
verbatim) and `2026-12-28-oldagents/` (earlier local iterations, including a
`tester` idea). Provenance notes live in each archive directory. Nothing in
`archive/` is installed from directly.
