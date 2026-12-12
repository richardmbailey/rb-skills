---
name: "rb-end-session"
description: "Use when the user wants to pause or close the current work, prepare durable continuity notes, or create a handoff brief for another agent session. For an ongoing project status report, use $rb-where-are-we."
---

# RB End Session

Use this skill to close one working session cleanly and prepare a new agent/session to continue without guessing.

## Core Workflow

1. Inspect `git status --short` and `git branch --show-current`. Read recent commits, active plans, and existing handoffs when they help establish current state.
2. Fill the applicable fields below from current evidence. Surface uncommitted changes and keep agreed decisions, pending user choices, agent investigations, and nonblocking risks distinct. If a route choice is on hold, record the affected work and the decision that releases it.
3. For a requested durable project-local handoff, use the project's existing path or convention. Otherwise prefer `docs/end-session.md` and use `.rb-agent/templates/AGENT_BRIEF.md` as a template when present. Use `$rb-working-diary` for durable continuity when meaningful investigation, decisions, unresolved risks, or compaction-prone context need to carry forward. Update its `handoff.md` and, when useful, `working-diary.md`.
4. Provide a short paste-ready prompt containing the exact repository path, agreed decisions, and immediate authorised action. Name any unresolved consequential choice and the work it blocks. A new session does not itself require `$rb-discuss`.
5. Archive the chat only when the user explicitly requests archival. Ending a work session or preparing a handoff alone does not imply archival. In Codex desktop, use `set_thread_archived` when available.

## Handoff Brief Shape

Use this structure unless the project already has a stronger convention. Omit empty sections and link evidence already recorded in a plan or diary. Create one canonical handoff. When both the project and the diary have handoffs, link the canonical copy from the other location.

```markdown
# RB End Session Brief

## Current Goal

## Current Status

<!-- State what works and what remains. -->

## Recent Changes

## Files To Read First

## Testing And Verification

- Changed behaviours / test levels:
- Tests and checks run:
- Canonical CI-equivalent result:
- Coverage / fixtures / environment:
- Checks not run or stale:
- Residual regression risk:

## Git State

<!-- Include the exact repository path, branch, and any uncommitted changes. -->

## Constraints And Project Rules

## Decisions And Remaining Work

- Agreed decisions and authority:
- Pending user choices and dependent work:
- Investigations the agent can perform:

## Risks Or Caveats

## Next Recommended Step

## Prompt For Next Session
```

## Rules

- Attribute results supplied by the user to the user and retain their stated context. For an earlier CI or test receipt, cite the run or log, outcome and tested revision. Compare the covered work, including local edits, and any environment differences that affect the check. Attribute matching evidence to that run and say it was not run here. Identify the affected checks and what could still fail when evidence is stale, mismatched or missing.
- Include the material verification result, its source, outstanding risk and next action in the final handoff message so it can be used without opening another file.
- Distinguish passed, failed, not run, unavailable, remote-only, and stale evidence.
- Do not collapse linting, building, source inspection, or smoke checks into behavioural-test evidence.
- Keep proposals distinct from user decisions. Do not turn technical investigations or nonblocking risks into requests to approve settled requirements again.
- Preserve project-specific workflow rules, especially phase checklist status, selected test levels, CI-equivalent commands, coverage thresholds, security constraints, and no-fallback rules.
