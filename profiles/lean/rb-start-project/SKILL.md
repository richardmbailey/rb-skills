---
name: "rb-start-project"
description: "Use when first onboarding a new or poorly understood project and the user needs repository discovery, setup questions, goals, constraints, testing and CI conventions, and workflow routing before coding. For a mature project with diary or handoff context, use $rb-continue-project."
---

# RB Start Project

## Invocation

Use `$rb-start-project` in Codex and `/rb-start-project` in Claude Code. Use the same invocation forms for downstream skills.

## Goal

Inspect the project, agree its first deliverable and identify the next authorised workflow.

## Required Behaviour

Do not write product code during onboarding. Use known answers. State material assumptions and never invent domain rules, units, users, targets, tests or success criteria. For one bounded task, record the goal, acceptance check and next workflow. For multi-stage work, update `Pipeline State` whenever the stage or next action changes. Record the reason and consequence of any changed goal or skipped stage.

Continue into workflows already authorised by the current request or recorded autonomy decision. For a material difference outside that authority, obtain explicit approval.

## New Project Pipeline

Give each stage one status: `not_started`, `in_progress`, `blocked`, `complete`, or `not_required`. Completion requires exit evidence or explicit human acceptance of the risk. Record why any `not_required` stage's evidence is unnecessary.

| Stage | Exit evidence and route |
| --- | --- |
| 1. Onboarding | Establish goal, users, project type, constraints, tests, CI, autonomy and first deliverable. Proceed to the applicable discovery gate. |
| 2. Research premise | Assess any scientific, algorithmic, modelling or novelty premise governing feasibility with `$rb-research-question-gate`. |
| 3. Requirements discussion | Resolve consequential behaviour, interface, permission, data, failure and acceptance decisions or record accepted risks. Use `$rb-discuss` when the user wants an interview or an unsettled, undelegated requirement needs their judgement. |
| 4. Product requirements | A required PRD is `decision-ready`. Use `$rb-create-prd` when the gate applies. |
| 5. Implementation planning | Record a top-level plan, route and execution approval. Use `$rb-create-implementation-plan` for sufficiently understood work that needs its first top-level plan. One bounded agreed change may skip planning. |
| 6. Implementation | Implement the agreed change or all approved phases at the selected test levels and record the evidence. Use `$rb-execute-plan` for linear delivery or `$rb-sprint` for repeated PRD-aligned delivery increments with evidence-driven replanning. For bounded changes use `$rb-implement-with-tests` for ordinary product work or `$rb-tdd-scientific-code` for scientific, numerical, modelling, simulation, or other domain-sensitive work. |
| 7. Review and release readiness | Resolve findings or record acceptance, record affected and CI-equivalent checks, and meet rollout or handoff conditions. |
| 8. Completion or continuation | Preserve outcome, residual risks, artifact paths, pipeline state and exact next action through `$rb-end-session`, `$rb-working-diary` or normal completion. |

Set Stage 4 to `in_progress` for a requested PRD, new product or service, or when behaviour, users, permissions, data policy, success measures or rollout need durable agreement across roles. Record `not_required` and the reason for a narrow fix, maintenance, internal refactor, one-off analysis or research without a product. Cite existing authoritative requirements if they already cover the decisions.

A request to implement or finish the work can approve execution of a plan and route meeting the agreed requirements. Onboarding or planning alone gives no execution authority. Preserve any explicit plan review, route choice, or other stop point.

## Pipeline State Record

```markdown
## Pipeline State

- Current stage: <1-8 and canonical stage name>
- Stage status: <not_started | in_progress | blocked | complete | not_required>
- Completed stages and evidence: <artifact paths, decisions, or check results>
- Not-required stages and reasons: <stage and reason>
- Active artifact: <path, status, and approval state>
- PRD: <required | not_required | decision-ready | approved, plus path or reason>
- Blocking decisions: <decision, owner, and effect>
- Approved transition: <exact next workflow or none>
- Next gate: <required exit evidence>
- Recommended next workflow: <$rb-name>
- Expected successor: <later workflow or completion condition>
```

Onboarding owns this record until the downstream workflow takes over. Update the durable diary before each stage change or cross-session handoff. `$rb-continue-project` restores it. Do not rely on conversation memory as the only pipeline record.

## Repository Inspection

Read `AGENTS.md`, `README.md`, `CONTEXT.md`, relevant docs and top-level configuration. Use `$rb-working-diary` to match the project path in `${CODEX_HOME:-$HOME/.codex}/diary/diary.md`. Inspect `.rb-agent/` for project resources. Reusable skills come from the global versioned pack.

Inspect build, test, packaging, lint, typing, formatting, coverage, pre-commit and CI files without editing. Summarise project type, important files, test levels and commands (unit through integration, contract, migration, end-to-end, benchmark and scientific), closest canonical CI-equivalent local command or gap, coverage thresholds, local versus CI-only checks, and fixture, data, service, secret, network, hardware or container needs. Identify which gates briefs, research, PRDs, roadmaps, decisions, plans, issues and handoffs already satisfy, and what setup information is missing.

## Question Sequence

Recover outcome, users, first deliverable, acceptance evidence, constraints, non-goals, open premises, existing requirements and plans, test commands and authority from the request and repository. Ask only for missing decisions that affect the next action. Bundle independent questions and ask dependent ones in sequence. Leave later decisions to their workflow. Use an interview for consequential user choices and investigate technical unknowns in the owning workflow.

## Workflow Routing

Choose the narrowest applicable stage. For an unknown cause use `$rb-diagnose`, for orientation `$rb-explain-codebase`, for structural critique or refactoring strategy `$rb-architecture-review`, and for defects in a diff, branch or PR `$rb-review-pr-or-diff`. Show expected later stages when useful. If a skill is unavailable, perform its bounded workflow inline and mention installation or session reload.

After implementation, require a review+fix cycle. Review small changes inline and substantial changes with `$rb-review-pr-or-diff`. Fix actionable findings, rerun affected focused, failure-path, integration and CI-equivalent checks, and re-review until blockers are resolved or the human accepts the risk.

## Handoff

Give the goal, constraints, test and CI commands, applicable stage, next action, missing decisions and verification limits. Link existing records. Use `$rb-working-diary` for cross-session state, artifact paths, decisions, evidence and next action. Proceed when authorised, otherwise ask one question about the missing decision or authority. Do not route an agreed task through `$rb-discuss` merely because it is substantial.
