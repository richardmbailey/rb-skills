---
name: "rb-create-implementation-plan"
description: "Use to create the first top-level implementation plan with phases, risks, success criteria, testing architecture, validation, and optional constrained route. For existing plans, use $rb-execute-plan or $rb-sprint."
---

# /rb:create-implementation-plan - turn an idea into a practical implementation plan

Use this to create the first top-level plan for a sufficiently understood idea or goal. If the user needs a durable product requirements document before implementation planning, use `$rb-create-prd` first. If a consequential requirement needs the user's judgement and no PRD was requested, use `$rb-discuss`. Investigate technical unknowns within planning; do not reopen settled or delegated choices. If a plan, checklist, issue list, or phase already exists, use `$rb-execute-plan` for linear execution or `$rb-sprint` for adaptive delivery instead.

## Procedure

1. Read `CONTEXT.md`, relevant requirements, architecture notes, tests, coverage configuration, CI or pre-commit workflows, and existing plans when present. Note missing context that affects the plan.
2. Resolve only missing decisions that materially change scope, users, constraints, compatibility, rollout, validation, testing, or success criteria. Use known answers and existing authority; bundle independent questions when that reduces delay.
3. For systems with multiple LLM agents, agentic workflows, or orchestration layers, use `$rb-multi-agent-systems` to choose the simplest sufficient control model and define agent and tool boundaries, state, handoffs, failure containment, observability, evaluation, budgets, durability, and the required orchestration test matrix before choosing phases.
4. Define goals, non-goals, users, requirements, constraints, assumptions, risks, success criteria, implementation phases, rollout or rollback where relevant, and validation. Give every phase a goal, dependencies, a status-marked task list, verification checks, and exit criteria.
5. Define the testing architecture at the top level. Use the applicable test boundaries in `assets/IMPLEMENTATION_PLAN.md`, including changed decisions and failure paths, fixture and test-data provenance, coverage expectations, canonical CI-equivalent commands and release or rollback checks. A custom template needs equivalent coverage wherever those concerns apply.
6. Produce the durable top-level plan using that template or the project or user template. Omit irrelevant sections and link existing requirements and test records. Include the legend below in every template. Prefix every actionable implementation task in every phase with exactly one state marker; headings, criteria and notes only need markers if they are also tasks. Set new work to `[ ]`. Cite implementation evidence for carried-forward `[x]` and verification-gate evidence for `[v]`. Name the delivery workflow that owns verification. Record independent review requirements from that workflow, material risk or an existing gate.
7. Record `Execution Route: standard` unless the human explicitly selects `constrained` or requests `undecided`. A missing or `undecided` route defaults to standard for authorised work. If instructed to wait, record `undecided` and state in the plan which work must wait. Leave it unstarted until the human chooses a route or explicitly lifts the hold. Explain the specialist route only when requested or compared. Never infer `constrained` from risk or safety language.
8. Only when constrained execution is requested or being compared, read `references/constrained-route.md`. It describes the constrained static-only route, its optional path policy, and why it cannot execute tests, builds, linting, typing, or application commands.
9. Route an approved plan to `$rb-execute-plan` when the human wants linear phase execution. Route it to `$rb-sprint` when the human wants repeated bounded delivery increments with PRD reconciliation and evidence-driven changes to remaining plan work. Both workflows own granular task selection, testing strategy, execution tracking, CI-equivalent checks, and verification gates.
10. Update `$rb-working-diary` when the planning decisions need cross-session continuity. Include the route value, current phase, every later phase ID, artifact links, test strategy, constrained verification-mode limitation, and exact next action when the constrained route is selected.

Continue into already-authorised execution after the plan is ready. Ask for approval only when required by an explicit review gate or a material decision beyond the existing request.

## Task status legend

- `[ ]` planned
- `[x]` implemented
- `[v]` verified
