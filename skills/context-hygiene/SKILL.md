---
name: context-hygiene
description: Keeping an agent's context small and current during long tasks: how to read, run commands and log output, handle stale reads after edits, and what can be let go once a task is accepted and committed. Load at the start of a long or multi-task session, or when a context window is filling up.
license: MIT
compatibility: opencode
metadata:
  audience: all
---

## Why it matters

Everything an agent reads or prints stays in its context and is sent again on
every model call. A long session fills the window with output that no longer
matters: an old file that has since been edited, the full log of a test run
that passed, the output of a task that was committed an hour ago. The model
then works slower, and it is more likely to reason from stale text. The goal is
to keep only what the current step needs, and to be able to fetch anything
again when it is needed.

## Reading files

- Locate before you read. `grep -n` for the symbol or pattern, then read only
  those line ranges. In files longer than about 500 lines, never read the whole
  file.
- Read a file once per task. If you need it again and nothing has changed, use
  what you have.
- After you edit a file, earlier reads of that file are stale. Reread only the
  changed range, not the whole file.
- Do not read a plan or a report in full. Find the one section you need.

## Running commands

- Keep output to the summary and the failures: `| tail -n 40`, `| grep -E
  "FAIL|Error|passed|failed"`, or a quiet flag where the tool has one.
- Any run that takes more than a couple of minutes: run it once with the full
  output saved to a log file (`> /tmp/opencode/<name>.log 2>&1`), then answer
  every further question with `grep` or `tail` on that log. Rerun only after
  the code or tests have changed.
- Do not print whole generated files, lock files, minified code, or binary
  output. Check their size first with `wc -l` and read a slice.

## Between steps in one task

- Keep the working notes short. Summarize a finding in a sentence instead of
  pasting what produced it.
- Do not restate the task, the rules or earlier answers back into the
  conversation.
- When a step is finished, its raw output is no longer needed. Its result is.

## Between tasks

Once a task is accepted and committed, its evidence is in git and in the
task's artifacts. The context does not need the detail any more.

- The architect records each accepted task with one line (ID, title, commit).
  That line is what carries forward, not the developer's and reviewer's full
  output.
- REPORT.md and REVIEW.md hold the current state of the task just finished.
  Read them again only if the task needs reopening.
- Start the next task from the plan and the repository, not from the previous
  task's transcript.

## Subagents

A subagent starts with fresh context. Give it only its assignment and the
paths it needs, not the whole conversation. Ask it for a short result: its
handoff note and the artifact it writes (REPORT.md, REVIEW.md), not a dump of
everything it read.

## What must stay

Clearing is never a reason to lose the current task's requirements,
acceptance criteria, unresolved findings or the open question to the user.
Keep those in the working context until they are met or answered.

## Automatic clearing

Some setups clear old tool output automatically (for example an OpenCode
plugin that replaces stale file reads and finished-task output with a
placeholder). When that is present, a cleared result can be fetched again by
running the tool again. Do not depend on it: the habits above work without it,
and they are what keep the context small when it is not.
