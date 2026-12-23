---
name: "rb-continue-project"
description: "Use when resuming a mature project from existing instructions, diary, handoff, and Git state, with a quick orientation before editing. Do not use for first onboarding. If the deliverable could instead be a standalone status artifact, clarify."
---

# RB Continue Project

## Purpose

Restore the handoff before editing. Accept `/continue_project` and `/continue_session` as invocation phrases. Clarify if the user might want a standalone status report.

## Inputs

Use the requested repository or current directory. Ask only if the target is uncertain.

## Recover the handoff and current state

1. Read `AGENTS.md` and relevant tool instructions. Use `$rb-working-diary` to match the absolute path, falling back to an unambiguous name. Read the handoff, then relevant recent notes. Consult decisions, investigations, open questions, local handoffs, `CONTEXT.md`, plans, issues, configuration or setup docs as needed.
2. Inspect the branch and `git status --short`. Check relevant diffs and commits. Preserve existing changes and keep product code read-only during orientation.
3. Recover any explicit wait for a route choice. Keep affected implementation on hold across a general request to resume. Once the user chooses or explicitly lifts the hold, follow the route's approval rules. Without a hold, authorised work with a missing or `undecided` route defaults to standard. A pending user choice blocks only work that depends on it.
4. Recover `Pipeline State` where used, including stage, status, completed or unnecessary gates and evidence or reasons, PRD applicability, status, and path, active artifact and approval, blockers and owners, next gate and successor. Reconstruct missing or stale fields only from available evidence and flag inferences and gaps.

## Brief before editing

Link the handoff or plan. Give the objective, prior work, branch, worktree, agreed decisions, pending choices, investigations, risks, next action and applicable stage and gate.

Recover the testing context established by prior work, including test levels and commands, canonical CI-equivalent command, coverage thresholds, fixtures, environment, flaky or quarantined tests and remote-only checks. For prior evidence cite the run or log, outcome and tested revision. Attribute user reports, compare coverage of local edits and environment, and identify checks not run here. Distinguish passed, failed, not run, unavailable, remote-only and stale. Explain residual risks and rerun affected checks when current evidence is needed.

## Routing

Follow the authorised task or recorded next action. Use the pipeline table and focused routes in `$rb-start-project` only when the next workflow is unclear. If one bounded ordinary change is already agreed, go directly to `$rb-implement-with-tests`. Use `$rb-tdd-scientific-code` for scientific or domain-sensitive work.

Do not insert `$rb-discuss` merely because a change is substantial. Resuming a session, unfinished work, and technical uncertainty are not interview triggers. Investigate technical unknowns in the owning workflow. Explain before reopening a settled decision, and do so only when the user changes it or evidence undermines its assumptions.

Before entering the selected workflow, update `Pipeline State` where used. Persist it through `$rb-working-diary` at a material stage change or before cross-session handoff. Bounded maintenance needs no full pipeline. If the next workflow is already authorised, continue after the brief. Respect explicit stops and permissions on destructive commands, dependency changes, migrations and broad refactors. Ask only for missing material decisions or authority.
