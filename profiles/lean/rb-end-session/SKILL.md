---
name: "rb-end-session"
description: "Use when the user wants to pause or close the current work, prepare durable continuity notes, or create a handoff brief for another agent session. For an ongoing project status report, use $rb-where-are-we."
---

# RB End Session

## Core Workflow

1. Inspect `git status --short` and `git branch --show-current`. Read relevant commits, plans and handoffs. Record uncommitted changes, agreements, pending choices and blocked work, agent investigations and nonblocking risks. For a route hold, say what will release it.
2. For a requested project-local handoff, follow project convention, otherwise prefer `docs/end-session.md` with `.rb-agent/templates/AGENT_BRIEF.md` if present. Use `$rb-working-diary` for substantial investigation, decisions, risks or context vulnerable to compaction. Update `handoff.md` and, when useful, `working-diary.md`. Link one canonical handoff from the other location.
3. Supply a short paste-ready prompt with the exact repository path, agreed decisions, immediate authorised action, remaining consequential choices and dependent work. A new session does not itself require `$rb-discuss`.
4. Archive only on explicit request, using `set_thread_archived` when available in Codex desktop.

## Handoff Brief Shape

Use project convention or this structure. Link evidence and omit empty sections.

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

For prior tests or CI, cite the run or log, outcome and tested revision. Compare the covered work, including local edits, and relevant environments. Attribute matching results to that run and say they were not run here. Attribute user reports to the user with their context. Distinguish passed, failed, not run, unavailable, remote-only and stale. For missing, stale or mismatched evidence, identify affected checks and what could still fail.

Do not collapse linting, building, source inspection, or smoke checks into behavioural-test evidence. Keep proposals separate from agreements. Preserve phase checklist status, test levels, CI commands, coverage thresholds, security constraints and no-fallback rules. The final message must give the material verification result, source, outstanding risk and next action.
