# Planning and doing the upgrade

## Inventory

Read the codebase before planning anything, and write what you find into
UPGRADE-NOTES.md. `references/languages.md` lists, per language, the files
that declare the version.

- **Language and current version.** Look in every place that can name it:
  the language's own project files, version files (`.python-version`,
  `.nvmrc`, `global.json` ...), lockfiles, Dockerfiles (`FROM ...`), CI
  configuration (`.github/workflows/`, `.gitlab-ci.yml`,
  `azure-pipelines.yml`, `Jenkinsfile`), install and deployment scripts,
  service definitions and the README. Record each place and what it says.
  The files say what was intended; what production actually runs can differ.
  If they disagree, ask the user which version runs in production.
- **Several languages.** A repository often has more than one (a backend, a
  front end, shell or SQL scripts). Record each, and ask the user which ones
  the upgrade covers.
- **Build tool and its version** (Maven, Gradle, MSBuild, npm, pip, Composer
  ...), including wrappers (`mvnw`, `gradlew`) that pin a version. Old build
  tools often do not run on a new runtime and must move first.
- **Dependencies**: direct ones with their pinned versions, and whether a
  lockfile exists. Note dependencies that look unmaintained or that depend on
  native code.
- **Entry points**: how the software is started and used (command line,
  service, web endpoints, scheduled job, library called by other software),
  with the inputs and outputs of each.
- **Tests**: what exists, how it is run, and the result on the current
  version (the baseline).
- **Runtimes on this machine**: run the version commands from
  `references/languages.md`. Note whether the current version and the target
  version are both available. Do not install a runtime system-wide; if one is
  missing, ask the user.
- **Deployment and use**: internal or internet-facing, who provides input,
  what data it handles, what it connects to. Ask the user what the code does
  not show. Security findings are rated against this.

## The target

The user gives the target version. If they give only a language ("newer
Java"), ask for the version. Check in `references/languages.md` whether the
jump crosses versions that removed things the code uses, and say so in the
plan.

## Cutting it into steps

- **Safety net first** (`references/safety-net.md`), recorded on the current
  version. No upgrade step starts before it is green.
- **Deprecations next, on the current version.** Turn the deprecation
  warnings on (`references/languages.md`) and fix the ones for things the
  target removes. Each fix must keep the behaviour; the safety net shows it.
  This makes the actual switch small.
- **One step per version hop where the ecosystem documents a migration.**
  For a large jump, hop through the intermediate versions that removed or
  changed something the code uses (for Java often 8 → 11 → 17 → 21, for
  .NET Framework → .NET one step but with its own migration work). Small
  jumps with nothing removed in between can be one step. A hop does not
  require running the intermediate version if it is not installed; it means
  checking that version's removals and changes.
- **Within a step**: the build tool if it needs to move, then the
  dependencies that need a newer release for the new version, then the
  version switch itself, then every file that names the version (build
  files, CI, Dockerfiles, scripts, docs).
- **Each step ends green**: the baseline tests and the safety net pass on the
  new version, with no new skips. The architect commits each step on its own,
  so it can be reverted alone.

## Dependencies

- Choose the **lowest release that supports the target version**, not the
  latest. Read its changelog between the current and the chosen release for
  changes that affect how the code uses it.
- Keep the lockfile in step: regenerate it for the changed dependencies only,
  and check that the diff contains only them and what they pull in.
- A dependency with **no release that supports the target**: list the
  options for the user (a maintained fork, a different package, copying the
  small part that is used into the code base, keeping an old release that
  still happens to work) with what each changes. Do not pick one yourself.
- **Native dependencies** (C extensions, node-gyp addons, JNI, P/Invoke
  libraries) need a release built for the new version, and break at load
  time rather than compile time; the safety net must load them.

## Not a pure upgrade

Some parts have no equivalent on the target: a framework that does not exist
for it (ASP.NET Web Forms on modern .NET, Python 2-only libraries with no
successor), a removed language feature used throughout, a platform API that
is gone. Porting those is a rewrite of that part, with its own risk.

Stop and put it to the user as an open question, with: which part, why it
does not carry over, how much code it touches, and the options (rewrite that
part, keep it on the old version in a separate process, drop the feature).
Plan it only after they decide, and record the decision.

## What the report says

UPGRADE-NOTES.md is kept up to date as the work goes, so that at the end it
says, for someone who was not there:

- the version before and after, and the dependencies that changed;
- what the safety net covers and what it does not;
- behaviour that changed on purpose, with the user's approval;
- security findings and what happened to each;
- what is left: deprecation warnings that remain, dependencies close to their
  end of support, parts that could not be upgraded.
