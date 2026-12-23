---
name: "rb-working-diary"
description: "Use when long-running or context-heavy work, including accumulated small turns, needs durable decisions, evidence, status, and next actions preserved across compaction, sessions, or handoffs. Do not use for an isolated one-turn task with no accumulated project state."
---

# RB Working Diary

## Canonical Location

Use `${CODEX_HOME:-$HOME/.codex}/diary/`, its index `diary.md` and `diary_<project-slug>/`. Use lowercase ASCII, replacing non-alphanumeric runs with hyphens.

## When To Use

Preserve long-running investigations, substantial reading or experiments, conclusions, compaction-prone work, explicitly requested continuity, or existing diary state needed for a multi-step task. A sequence of individually small turns can accumulate decisions, evidence, implementation, verification or unresolved work worth preserving. For isolated one-turn tasks, skip diary reads and writes unless explicitly requested.

## Start Of Work

Match the absolute project path in the existing index, using its name only when identity is clear. Read relevant records starting with `handoff.md`, then recent `working-diary.md` entries. If continuity is needed and no diary exists, create and index it.

## Project Diary Files

Create files as needed. Use `working-diary.md` for dated progress, `investigations.md` for findings and failures, `decisions.md` for decisions, reasons and constraints, `open-questions.md` for unresolved questions, assumptions, risks and follow-ups, and `handoff.md` for where to resume.

## What To Write

Record facts and useful synthesis, not a transcript. Keep each result or decision in one authoritative place. Link plans, sprint records, local handoffs and task history such as `progress.md`. Distinguish agreements and authorised next actions from recommendations, pending user choices and dependent work, agent investigations and nonblocking risks. When awaiting a route choice, record which work is on hold and what will release it.

For an implementation plan using the optional constrained route, read `references/constrained-continuity.md` before its terminal handoff or resume. A resume pointer does not authorise execution. Ordinary notes need no constrained identities or status overlays. Do not store secrets, credentials, private tokens or large raw logs. Summarise or link evidence.

## Update Rhythm

Update after material investigation, decisions or verification, especially failed or omitted checks. Record changes to CI-equivalent results, selected test levels, coverage or residual risk. Update before switching tasks, ending a session or likely compaction that could lose context. Update the matching `Last touched` date in `diary.md` with each change.

## Record progress without creating another verification cycle

Write one compact update per natural checkpoint. Give the user-visible outcome, blocker and authorised next action. Link the relevant test, review or execution receipt. Include the canonical CI-equivalent command, result and residual regression or scientific risk where relevant. For previous tests or CI, identify run or log, outcome, revision and checks not run here. Identify applicable data, configuration and environment and what would invalidate the evidence.

Preserve failures, partial outputs, protected state and recovery boundaries. Link retained evidence. Writing an entry alone does not require another check or review. Measure progress by delivered outcomes and resolved uncertainty.

If progress is unexpectedly slow or the user questions efficiency, use available timings for tests, model or workflow execution, review, recovery, installation and administration. Label estimates and leave unmeasured costs unknown. Never invent time percentages. Claim savings only against a comparison. Use existing records unless the task requires separate measurement.

## Index Entry Shape

In `diary.md`

```markdown
## Projects

- **Project Name** - `/absolute/project/path`
  - Diary: `diary_project-slug/`
  - About: one short sentence.
  - Last touched: YYYY-MM-DD.
```

## Entry Shape

For dated entries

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

Omit empty fields.
