---
name: "rb-working-diary"
description: "Use when long-running or context-heavy work, including accumulated small turns, needs durable decisions, evidence, status, and next actions preserved across compaction, sessions, or handoffs. Do not use for an isolated one-turn task with no accumulated project state."
---

# RB Working Diary

Use this skill to preserve operational memory across compaction and future sessions.

## Canonical Location

Resolve the root as `${CODEX_HOME:-$HOME/.codex}/diary/`. Paths below are relative to this root. The global index is `diary.md`. Each project's notes live under `diary_<project-slug>/`, using a lowercase ASCII slug with non-alphanumeric runs replaced by hyphens.

## When To Use

Use the diary when any of these are true:

- the task is long-running, investigative, or likely to span compaction;
- you read many files, run meaningful experiments, or form conclusions future-you should not rediscover;
- a sequence of individually small turns has collectively accumulated substantial decisions, evidence, implementation state, verification results, or unresolved work;
- the user explicitly asks for durable continuity or cross-session notes;
- the repository has an existing diary entry whose state is needed for the current multi-step work.

For isolated one-turn tasks, skip diary reads and writes unless the user explicitly asks for them. Do not treat the immediate request as isolated when the surrounding project or conversation has already accumulated state that future work should not reconstruct.

## Start Of Work

1. Read `diary.md` if it exists. Match the current project by absolute path first. Use the name only when you can confirm the entry refers to the same project.
2. If a project diary exists, read only the files relevant to the current task. Start with `handoff.md` when present, then recent entries in `working-diary.md`.
3. If no project diary exists and the task is likely to need continuity, create it and add an index entry.

## Project Diary Files

Create files only as needed:

- `working-diary.md` - dated, compact notes about active work and current state.
- `investigations.md` - durable findings from code reading, experiments, benchmarks, failures, or root-cause work.
- `decisions.md` - decisions made, why they were made, and constraints they rely on.
- `open-questions.md` - unresolved questions, risks, assumptions, and follow-ups.
- `handoff.md` - where future-you should resume.

## What To Write

Write facts and useful synthesis, not a transcript. Keep one authoritative record for each decision or result. Link plans, sprint records, and local handoffs rather than repeating their contents.

Use the entry shape below to select applicable facts.

In continuity notes, distinguish agreed decisions, pending user choices and the work they block, investigations the agent can perform, and nonblocking risks. Keep recommendations separate from user agreements. If the user asks to wait for a route choice, record which work is on hold and what will release it. Preserve the authorised next action so a new session can continue without reopening settled choices.

For an implementation plan using the optional constrained route, read `references/constrained-continuity.md` before recording its terminal handoff or resuming it. A resume pointer does not authorise execution. Ordinary project notes do not need constrained identities or status overlays.

Do not store secrets, credentials, private tokens, or large raw logs. Link to files or summarise outputs instead.

If another skill or project convention keeps a local progress file, such as `progress.md`, treat that file as project-local task history. Use the working diary for cross-session operational memory: summarise key state, decisions, and where to resume, and link to the project-local file rather than duplicating it.

## Update Rhythm

Update the diary:

- after substantial investigation or an important decision;
- before switching tasks or ending a session;
- before a likely compaction point when useful context is only in chat;
- after verification, especially if tests fail or are not run;
- whenever a CI-equivalent result, selected test level, coverage status, or residual risk materially changes.

Update the matching `Last touched` date in `diary.md` whenever a project diary is changed.

Prefer one compact update at each natural checkpoint over constant logging.

## Record progress without creating another verification cycle

At a natural checkpoint, record the user-visible outcome reached, the current blocker and the next authorised action. Link the existing test result, review or execution receipt that supports each important conclusion. Include the canonical CI-equivalent command and result when relevant, with any residual regression or scientific risk. For prior test or CI evidence, identify the run or log, outcome and tested revision. Say which checks were not run here. Keep reusable evidence identifiable by its relevant version, data, configuration or environment. Record what would invalidate it when that is not obvious, so a later session can decide whether a rerun is needed.

Preserve failures, incomplete outputs, protected state and recovery boundaries. Summarise their significance and link the retained evidence instead of copying the full history into each entry. A new diary entry does not itself require another test, review or evidence report.

When progress is unexpectedly slow or the user raises efficiency concerns, use available timings to distinguish time spent on tests, model or workflow execution, review, recovery, installation and administration. Mark estimates as estimates, and leave unmeasured costs unknown. Do not invent a percentage breakdown or claim savings without a comparison. Use the existing diary or task record; do not create a separate measurement system unless it is needed for the task.

Measure progress by completed user outcomes and uncertainties resolved. Increasing test counts, review counts, commits or sprint numbers does not by itself show that the requested deliverable is closer to completion.

## Index Entry Shape

Use this shape in `diary.md`:

```markdown
## Projects

- **Project Name** - `/absolute/project/path`
  - Diary: `diary_project-slug/`
  - About: one short sentence.
  - Last touched: YYYY-MM-DD.
```

## Entry Shape

Use this shape for dated entries:

```markdown
## YYYY-MM-DD - Short Title

- Objective:
- Status:
- Findings and important files / symbols:
- Decisions and why they were made:
- Changed behaviour / selected test levels / commands and results:
- CI-equivalent gate / coverage / fixtures and environment:
- Blockers / risks / checks omitted, stale, or remote-only:
- Next:
```

Omit empty fields. Keep entries brief enough that future-you can scan them quickly.
