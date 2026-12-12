---
name: "rb-continue-project"
description: "Use when resuming a mature project from existing instructions, diary, handoff, and Git state, with a quick orientation before editing. Do not use for first onboarding. If the deliverable could instead be a standalone status artifact, clarify."
---

# RB Continue Project

## Purpose

Continue work in an existing or mature repository without losing prior context.

Use this when the human wants continuity from durable project context rather than first-time onboarding.

## Inputs

- Target repository path. Default to the current working directory.
- Optional current task from the human.
- Existing project context such as `AGENTS.md`, `CONTEXT.md`, README/docs, working diary files, handoff notes, plans, and git state.

## Recover the handoff and current state

1. Use the requested repository or the current working directory. Ask only when the target is uncertain. Read `AGENTS.md` when present and tool-specific instructions when relevant.
2. Use `$rb-working-diary` to find the project in its diary index. Match the absolute path first, then use the name only if the match is unambiguous. Read the handoff first, then relevant recent notes. Open decision, investigation, or open-question records only when needed. Check project-local handoffs, context, plans, issues, repository configuration, or setup documentation when they resolve gaps for the next task.
3. Inspect the current branch and `git status --short`. Read relevant diffs and recent commits when they affect the handoff or next task. Preserve existing changes.
4. Recover any explicit instruction to wait for a route choice. Keep affected implementation on hold across a general request to resume. When the user chooses a route or explicitly lifts the hold, apply that decision within existing authority and meet any approvals required by that route. With no hold, authorised work defaults to standard execution for a missing or `undecided` route. A pending user choice blocks only work that depends on it.
5. Recover `Pipeline State` if the project uses it. Read the current stage and status, completed or not-required gates and their evidence or reasons, PRD applicability, status, and path, active artifact and approval, blocking decisions and owners, next gate, and successor as relevant to this task. Reconstruct absent or stale fields only from available evidence and flag every inference or gap.

## Brief before editing

Link the relevant handoff or plan. Briefly state the objective, prior work, current branch and worktree, settled decisions, pending choices, agent investigations, risks, next action and, where applicable, the recovered pipeline stage and gate.

Recover the testing context established by prior work for the task at hand. Include relevant test levels and commands, the canonical CI-equivalent command, coverage thresholds and fixture or environment requirements, known flaky or quarantined tests, and checks available only remotely.

For a prior test or CI receipt, cite the run or log, outcome and tested revision. Attribute user-reported results to the user. Compare the covered work, including local edits, and the relevant environment. Say which checks were not run here. Distinguish passed, failed, not run, unavailable, remote-only, and stale checks. If evidence is missing or mismatched, identify what could still fail and rerun affected checks when current evidence is needed.

## Routing

Follow the authorised task or recorded next action when it is clear. Use the pipeline table and focused routes in `$rb-start-project` only when the next workflow is unclear. If one bounded ordinary change is already agreed, go directly to `$rb-implement-with-tests`; use `$rb-tdd-scientific-code` for scientific or domain-sensitive changes.

Do not insert `$rb-discuss` merely because a change is substantial. Resuming a session, unfinished work, and technical uncertainty are not interview triggers. Reopen a settled decision only when the user changes it or new evidence undermines its assumptions. Explain why and investigate technical unknowns in the owning workflow.

Before entering the selected workflow, update `Pipeline State` if the project uses it. Persist the updated record through `$rb-working-diary` at a material stage change or before a cross-session handoff. A bounded maintenance task does not need the full onboarding pipeline.

Treat `/continue_project` and `/continue_session` as invocation phrases for this skill. Keep the continuity pass read-only for product code. If the next workflow is already authorised, continue after the brief. Preserve explicit stop points and permission boundaries for destructive commands, dependency changes, migrations, and broad refactors. Ask only for a missing material decision or authority.
