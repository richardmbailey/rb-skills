---
name: "rb-create-implementation-plan"
description: "Use to create the first top-level implementation plan with phases, risks, success criteria, testing architecture, validation, and optional constrained route. For existing plans, use $rb-execute-plan or $rb-sprint."
---

# /rb:create-implementation-plan - turn an idea into a practical implementation plan

Plan sufficiently understood work. For an existing plan, checklist, issue list or phase, use `$rb-execute-plan` for linear execution or `$rb-sprint` for adaptive delivery. If the user needs a durable product requirements document before implementation planning, use `$rb-create-prd` first. Without a requested PRD, use `$rb-discuss` for consequential user decisions. Investigate technical unknowns here and preserve settled or delegated choices.

## Procedure

1. Read available `CONTEXT.md`, requirements, architecture, plans, tests, coverage, CI and pre-commit configuration. Identify consequential gaps. Resolve only missing decisions affecting scope, users, constraints, compatibility, rollout, testing, validation or success. Bundle independent questions.
2. For multiple LLM agents, agentic workflows or orchestration, use `$rb-multi-agent-systems` before phasing. Choose the simplest sufficient control model and define agent/tool boundaries, state, handoffs, failure containment, observability, evaluation, budgets, durability and orchestration tests.
3. Produce the durable top-level plan using `assets/IMPLEMENTATION_PLAN.md` or the project or user template. Include relevant goals, non-goals, users, requirements, constraints, assumptions, risks, success criteria, validation, rollout and rollback. Link existing requirements and test records. Give each phase its goal, dependencies, tasks, checks and exit criteria.
4. Define the testing architecture at the top level using the asset's applicable test boundaries, including changed decisions, failure paths, fixture and data provenance, coverage expectations, canonical CI-equivalent commands and release or rollback checks. Require equivalent coverage in custom templates.
5. Include the legend below in every template. Prefix every actionable implementation task in every phase with exactly one state marker. Only tasks need markers. Start new work at `[ ]`. Cite implementation evidence for `[x]` and verification-gate evidence for `[v]`. Name the verifying workflow and any independent review required by it, material risk or existing gates.
6. Record `Execution Route: standard` unless the human explicitly selects `constrained` or requests `undecided`. Missing or undecided routes default to standard for authorised work. If told to wait, record `undecided` and state in the plan which work must wait until the user selects a route or explicitly lifts the hold. Never infer `constrained` from safety language or risk.
7. Only if requested or comparing routes, read `references/constrained-route.md` and explain the constrained static-only route and optional path policy. It cannot execute tests, builds, linting, typing, or application commands.
8. Route an approved plan to `$rb-execute-plan` for linear delivery. Route it to `$rb-sprint` for bounded increments, PRD reconciliation and evidence-driven replanning. Both own task selection, testing strategy, tracking, CI-equivalent checks and verification.
9. Use `$rb-working-diary` for planning decisions needed across sessions. For constrained execution include the route, current phase, every later phase ID, artifact links, test strategy, verification-mode limitation and exact next action.

Proceed into authorised execution unless an explicit review gate or new material decision requires approval.

## Task status legend

- `[ ]` planned
- `[x]` implemented
- `[v]` verified
