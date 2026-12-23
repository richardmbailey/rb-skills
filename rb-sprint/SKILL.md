---
name: "rb-sprint"
description: "Use for adaptive delivery of an existing plan through PRD-aligned sprints, evidence-backed replanning, tests, and review. Do not use for initial planning, linear execution, or one bounded change."
---

# RB Sprint

Use this skill to deliver an existing multi-step implementation plan through an adaptive review, plan, build, verify, and replan loop. The product requirements define the intended outcome. The implementation plan is a changeable technical strategy for reaching it.

Use `$rb-create-implementation-plan` first when no top-level plan exists. Use `$rb-create-prd` when the project needs an authoritative product requirements document or when product decisions must change. Use `$rb-execute-plan` when the human wants the approved plan followed linearly without recurring PRD reconciliation or plan restructuring. For one bounded ordinary change without plan-state ownership, use `$rb-implement-with-tests` directly.

Own sprint and phase status, PRD alignment, in-scope plan changes, verification and the next sprint decision.

## Required Inputs

If the user instructed you to wait for a route choice, keep the affected sprint work in `awaiting_human_decision`. Resume it when the user chooses a route or explicitly lifts the hold. Preserve the approvals required by the selected route.

Before starting the first sprint, locate or obtain:

- an authoritative PRD or equivalent requirements artifact, including its decision or approval status;
- the current top-level implementation plan and any phase files;
- stable requirement and phase identifiers where the source artifacts provide them;
- the current repository and implementation state;
- the test architecture, coverage conventions, and canonical CI-equivalent command;
- recorded decision authority, constraints, accepted risks, and rollout or rollback boundaries;
- existing sprint, diary, handoff, decision, and plan-change records.

If no authoritative requirements artifact exists, do not infer product intent from the implementation plan. Use `$rb-discuss` for consequential requirements that need the user's judgement, or `$rb-create-prd` when durable product requirements are needed. Investigate technical unknowns within the sprint; preserve settled or delegated choices. If the implementation plan is missing, use `$rb-create-implementation-plan`.

Apply the artifacts in this order when they conflict:

1. applicable higher-priority instructions and current authorised human decisions;
2. the authoritative PRD or equivalent requirements artifact;
3. the approved implementation plan;
4. the current sprint record.

The repository implementation and test results describe observed state. They provide evidence for changing a plan, but they do not override an approved requirement. A lower-level artifact must not silently change a higher-level artifact. A current instruction from an authorised decision-maker can change the product baseline. Record that decision and update the affected requirements before adapting the plan; do not ask for the same approval again. If authority or material consequences remain unresolved, ask only about that gap.

## Delivery defaults

- Prefer a walking skeleton and vertical slices that produce runnable, user-observable progress.
- Preserve project conventions unless evidence supports an authorised change. A degraded mode must be deliberate, visible, tested, auditable and within approved requirements.
- For agentic systems and workflows, use `$rb-multi-agent-systems` for control model, boundaries, state, handoffs, failure containment, observability, evaluation, budgets, durability and the test matrix.
- For text processing, use structured parsing for stable syntax and validated semantic methods where meaning determines correctness.

## Adaptive Workflow State

Use these states and transitions:

```text
review -- NO_CHANGE ------------------------> sprint_ready -> building -> verifying -> review
   |
   +-- REPLAN -----------------------------> replan -> sprint_ready
   +-- AWAITING_HUMAN_DECISION ------------> awaiting_human_decision
   +-- BLOCKED ----------------------------> blocked
   +-- all completion conditions satisfied -> complete
```

The sprint record is the current-state artifact. The implementation plan and its change log preserve delivery strategy and history. The working diary preserves cross-session continuity when the work is long-running.

Do not begin `building` until the sprint is `sprint_ready`. Do not begin another sprint until the preceding sprint reaches `review` with verification evidence or an explicit blocked outcome.

## Sprint Loop

### 1. Review the baseline and current state

At the start of every sprint, and immediately after a material discovery:

1. Establish the authoritative requirements, current plan, active sprint, repository instructions, Git state, and relevant test evidence. On later checkpoints, inspect changes and affected dependencies; do not reread unchanged artifacts already available in context.
2. Compare the implemented system and remaining plan with the applicable product requirements and acceptance evidence.
3. Identify requirements that are satisfied, partially satisfied, not started, blocked, contradicted, or no longer covered by the remaining plan.
4. Identify new evidence, invalidated assumptions, failed checks, architecture drift, emerging risks, duplicated work, obsolete tasks, and missing verification.
5. State whether the current plan remains suitable before selecting more implementation work.

### 2. Apply the plan-change gate

Start every review with `NO_CHANGE`. Tests, reviews, experiments, failures, repository inspection and operational observations can establish evidence. Unsupported reflection does not justify a change. If evidence supports the current plan, record only `NO_CHANGE`, the plan revision or checkpoint, evidence checked (or `none_new`) and the next increment. Proceed directly to sprint selection.

For a proposed plan change, unresolved governed decision or blocker, follow `references/plan-change-gate.md`. Existing explicit authority counts. Record the gate result before editing the plan. Only `REPLAN` authorises the smallest adequate change to remaining work, with recorded evidence, authority and verification impact. Preserve completed history. For `AWAITING_HUMAN_DECISION` or `BLOCKED`, record what would permit another review and leave the affected plan and work untouched.

### 3. Select the sprint

Select one coherent vertical increment from the current plan. Use the next work in dependency order unless risk reduction or learning value justifies a recorded reordering.

Create or update one sprint record using the project's existing convention. If none exists, create `SPRINT-<stable-id>.md` next to the implementation plan. Do not create a new tracking hierarchy only to imitate a project-management ceremony.

The sprint record must contain:

- sprint ID, state, goal, and applicable requirement and phase IDs;
- reviewed product baseline and implementation-plan paths;
- evidence and plan deltas considered at sprint entry;
- the compact `NO_CHANGE` checkpoint or a link to the full change/decision/blocker record;
- scope, non-scope, dependencies, and expected learning;
- bounded `[ ]` task checklist;
- changed behaviours and likely failure modes;
- selected test levels, tests to add or run, coverage expectations, and CI-equivalent command;
- verification and review checklist;
- sprint exit criteria and conditions that require an immediate review checkpoint.

A sprint must be small enough that its implementation, behavioural verification, integration checks, and review can reach one evidence-backed outcome before unrelated work begins. Do not use an arbitrary task count or simulated calendar duration as the boundary.

### 4. Build the sprint

For each selected task:

1. Use `$rb-implement-with-tests` for ordinary work and `$rb-tdd-scientific-code` for scientific, numerical, modelling, simulation, stochastic or domain-sensitive work.
2. Supply the task goal, scope, non-scope, applicable requirements, relevant evidence, changed behaviour, failure modes, selected test levels, coverage expectations, and CI-equivalent checks.
3. Mark the task `[x]` only after implementation is complete. Leave it `[x]` until the separate sprint verification pass confirms the required behaviour.
4. If implementation reveals material new evidence, finish or safely stop the current bounded operation, record the evidence, and return to `review` before starting affected work.
5. Leave unresolved or blocked work `[ ]`. Record the blocker and the tasks that depend on it. A sprint-wide hold stops all building. After review of a partial blocker in standard work, continue only independent, already authorised tasks in this sprint when ready to build. Keep completed tasks at `[x]` until the combined verification pass.

### 5. Verify and review the sprint

After every sprint task is `[x]`, assess the combined increment and required evidence before marking any task `[v]`.

1. Check task evidence against each applicable product requirement and the complete sprint diff. Use automated behavioural tests by default. Select checks at the failure boundary, including local logic, integrations, contracts, existing-data migration, workflows, stochastic behaviour, performance, security, concurrency or recovery where the change creates those risks. Lint, import, build, smoke and source checks cannot replace behavioural coverage when a regression could escape.
2. Reuse current evidence when the relevant code and execution conditions match. Rerun invalidated results and check newly exposed interactions. Use a passing result from the closest available repository CI-equivalent command or run it. If the complete command is impractical, run the largest relevant affordable subset and record each omission, its reason and residual risk. If needed behavioural automation is infeasible, record why, define the best executable or manual check, and obtain explicit acceptance of the residual risk before `[v]`.
3. Review the diff for defects, integration gaps, scope drift, hidden fallbacks and test weakening. Require independent sub-agent review for substantial, high-risk or cross-cutting changes and existing explicit gates. Use `$rb-review-pr-or-diff` for that review. One independent review may cover the coherent increment with verdicts for its tasks. Small local changes without that gate can use inline review. Reuse valid reviews and re-review material fixes after rerunning affected checks. If a required review cannot run, retain `[x]` and report the blocker. Mark `[v]` only after the applicable tests and review pass. Treat flakiness as a defect. Do not rerun until green, skip, quarantine or weaken checks to finish.
4. Check the required final document, committed database write or export directly after accepting its upstream results. Require a separate operational review only for a distinct risk such as deployment or recovery, or an explicit project gate. Do not create more sprints, reviews or approvals solely because the work passes from diagnosis to implementation to verification.

If repeated preparation or review delivers no accepted outcome and resolves no blocker, record the missing outcome, evidence gained and smallest advancing action in the existing sprint record. Leave optional hardening out unless a concrete failure or approved requirement makes it necessary.

### 6. Close the sprint and choose the next transition

Return to `review` and record:

- delivered behaviour and affected requirement IDs;
- task, integration, coverage, CI-equivalent, and review evidence;
- new evidence and assumptions confirmed or invalidated;
- product-requirement coverage and remaining gaps;
- the plan-change gate result and plan deltas made or proposed;
- defects, omissions, blockers, and residual risks;
- the next state: `replan`, `sprint_ready`, `awaiting_human_decision`, `blocked`, or `complete`.

Set the project to `complete` only when every in-scope requirement has current acceptance evidence, every approved deferral is recorded, all required plan work is verified, the CI-equivalent and final review gates have passed, and rollout, rollback, documentation, operational handoff, and residual-risk conditions are satisfied where applicable.

Complete one sprint and its review checkpoint before beginning another. Continue automatically only when the human's recorded authority covers another sprint and no governed decision is pending. If either condition is false, hand the checkpoint to the human before continuing.

## Checklist Convention

Use these task states in sprint and phase files:

- `[ ]` planned
- `[x]` implemented
- `[v]` verified

Do not declare a sprint or phase complete until every required task is `[v]`, the applicable product requirements are reconciled, phase or sprint integration and CI-equivalent checks pass, and the review+fix cycle is complete.

## Optional Constrained Route

- Read the implementation plan's `Execution Route`. For authorised work with no pending instruction to wait, a missing route behaves as `standard`; `undecided` also uses `standard`; never select `constrained` implicitly.
- The first-release constrained route accepts only unchanged, statically verifiable phases whose requirements and checks use `static_file_state::<description>`. It cannot execute tests, builds, linting, type checking, application commands, or other runtime-dependent acceptance checks.
- Before constrained work, read and follow `$rb-execute-plan` and its `references/constrained-execution.md` for readiness, compilation, assessment, unchanged-bundle execution, verification, and phase-status rules. A sprint does not relax those gates.
- Treat one verified constrained phase as one sprint increment. Perform adaptive review only before a phase is compiled or after it reaches verified and the coordinator handoff is recorded.
- Any proposed change to the current compiled or assessed phase invalidates that constrained continuation. Do not edit, relabel, or execute the bundle. Stop for a new approved plan and route decision, then compile and assess the changed phase as a new bundle if `constrained` remains selected.
- A plan change after a rejected or incomplete constrained run does not make that run executable. Preserve its hashes, lifecycle state, evidence, and required human decision in the canonical external working-diary checkpoint.

## Continuity

Use `$rb-working-diary` when the sprint cycle spans sessions, produces substantial evidence or decisions, or changes the active implementation plan. Record the authoritative PRD and plan paths, current sprint state, requirement coverage, accepted plan deltas, test and CI evidence, unresolved decisions, route, and exact next action. A diary record preserves context; it does not grant authority for another sprint or a governed decision.

## Output

At a checkpoint, report the delivered behaviour, requirements coverage, verification/review outcomes, material risks or decisions, and next action. Link the sprint record. For a plan change, pending decision or blocker, link the full gate record and explain its consequence. For `NO_CHANGE`, use the compact checkpoint. Do not reproduce unchanged inventories or empty fields.
