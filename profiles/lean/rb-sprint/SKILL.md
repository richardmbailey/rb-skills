---
name: "rb-sprint"
description: "Use for adaptive delivery of an existing plan through PRD-aligned sprints, evidence-backed replanning, tests, and review. Do not use for initial planning, linear execution, or one bounded change."
---

# RB Sprint

Deliver an existing plan in increments against an authoritative PRD or equivalent requirements artifact. Own sprint and phase status, verification and authorised changes to remaining work. Use `$rb-create-implementation-plan` for a missing plan, `$rb-execute-plan` for linear delivery and `$rb-implement-with-tests` for one ordinary change.

## Establish authority

If instructed to wait for a route choice, keep the affected sprint work in `awaiting_human_decision` until the human chooses or explicitly lifts the hold. Honour the selected route’s approvals.

Locate authoritative requirements and their approval status, phase files and identifiers, implementation state, test architecture, coverage conventions, canonical CI-equivalent command, decision authority, accepted risks, rollout/rollback limits and existing sprint, change and handoff records. Without authoritative requirements, use `$rb-discuss` for unsettled product decisions or `$rb-create-prd` for durable requirements. Investigate technical unknowns and preserve delegated choices.

Apply the artifacts in this order when they conflict. Follow higher-priority instructions and authorised human decisions, then requirements, approved plan and sprint record. Implementation and tests establish observed state. Record an authorised baseline change and update requirements before adapting the plan. Ask only about unresolved authority or consequences.

## Sprint Loop

```text
review -- NO_CHANGE --> sprint_ready -> building -> verifying -> review
       -- REPLAN -----> replan -> sprint_ready
       -- AWAITING_HUMAN_DECISION --> awaiting_human_decision
       -- BLOCKED ----> blocked
       -- all completion conditions met --> complete
```

1. **Review at entry and after material discoveries.** Inspect requirements, remaining plan, active sprint, repository instructions, Git state and relevant evidence. Reuse unchanged context. Identify satisfied, partial, unstarted, blocked, contradicted or uncovered requirements. Check drift, failures, obsolete work, risks and invalid assumptions before deciding whether the strategy still fits.
2. **Decide before editing the plan.** Start every review with `NO_CHANGE`. If evidence supports the current plan, record only `NO_CHANGE`, plan revision/checkpoint, evidence checked (or `none_new`) and next increment. Follow [the plan-change gate](references/plan-change-gate.md) for changes, governed decisions or blockers. Existing explicit authority counts. Only `REPLAN` permits the smallest adequate change to remaining work. Record evidence, authority and verification impact. Preserve history. For a decision or blocker, leave affected work untouched and record what permits fresh review.
3. **Select one runnable increment.** Prefer a walking skeleton in dependency order. Record any reordering justified by learning or risk. Bound the increment so it can reach a verified outcome before unrelated work. Preserve project conventions. Any degraded mode must be deliberate, approved, visible, tested and auditable. Use `$rb-multi-agent-systems` for agentic architecture and tests. Parse stable syntax structurally and validate semantic methods for meaning.
4. **Prepare the sprint record.** Reuse the project convention or create `SPRINT-<stable-id>.md` beside the plan. Record ID, state, goal, baseline paths, requirement and phase IDs, evidence, plan deltas and gate result/link. Include scope, exclusions, dependencies, expected learning, task checklist, changed behaviour, failure modes, test levels, coverage, CI command, review checks, exit criteria and immediate review triggers.
5. **Build from `sprint_ready`.** Give each task’s scope, requirements, risks and expected verification to `$rb-implement-with-tests` or, for scientific work, `$rb-tdd-scientific-code`. Use `[ ]` planned, `[x]` implemented and `[v]` verified. Leave incomplete tasks at `[ ]`. Record blockers and dependants. On material discovery, finish or safely stop the bounded operation and return to review. A sprint-wide hold stops all building. After reviewing a partial standard-route blocker, continue only independent, already authorised tasks in this sprint when ready.
6. **Verify together after every task reaches `[x]`.** Check the complete diff and evidence against requirements. Use automated behavioural tests by default across affected logic, integrations, contracts, existing data, workflows and material stochastic, security, performance, concurrency or recovery risks. Lint, builds and smoke checks alone cannot verify behaviour. Reuse current evidence when the relevant code and execution conditions match. Rerun invalidated checks and test new interactions. Use a current passing CI-equivalent result or run the closest command. If impractical, run the largest relevant affordable subset and explain each omission and risk. For infeasible behavioural automation, document why, identify the best alternative check and obtain explicit acceptance of the risk before verification.
7. **Review and fix.** Check integration, defects, scope, hidden fallbacks and test weakening. Require independent sub-agent review through `$rb-review-pr-or-diff` for substantial, high-risk or cross-cutting changes and explicit gates. One independent review may cover the coherent increment with task-specific verdicts. Review small local changes inline otherwise. Reuse valid reviews, rerun affected tests and re-review material fixes. Preserve `[x]` if required review is unavailable. Treat flakiness as a defect. Do not rerun until green, skip, quarantine or weaken checks. Inspect final documents, committed records and exports directly. Require separate operational review only for distinct risk or an explicit gate.

If repeated preparation or review delivers no accepted outcome and resolves no blocker, record the missing outcome, evidence gained and smallest advancing action in the existing sprint record. Defer optional hardening unless a requirement or failure makes it necessary.

## Close and continue

Mark tasks `[v]` only after tests and review pass. Close a sprint or phase only with all required tasks verified, requirements reconciled, integration/CI checks passed and findings resolved. Return to review with delivered behaviour, requirement IDs and gaps, evidence, assumptions, plan change decision/deltas, defects, omissions, blockers, residual risks and next state. Link the sprint record and any full gate record and explain the decision’s consequence. Keep `NO_CHANGE` compact.

Before starting another sprint, complete the preceding review with verification evidence or an explicit blocked outcome. Continue only if recorded authority covers another sprint and no governed decision is pending. Otherwise hand the checkpoint to the human. Complete the project only with current acceptance evidence for in-scope requirements, documented approved deferrals, verified plan work, passing CI/final review and applicable rollout, rollback, documentation, handoff and residual-risk conditions met.

For cross-session work, substantial evidence or decisions, or plan changes, use `$rb-working-diary`. Record baseline paths, sprint state, requirement coverage, accepted changes, test/CI evidence, open decisions, route and next action. The diary grants no authority.

## Optional Constrained Route

Read the plan’s `Execution Route`. For authorised work without a hold, missing means `standard` and `undecided` also uses `standard`. Never infer `constrained`. Follow `$rb-execute-plan` and its `references/constrained-execution.md` before constrained work. Only unchanged static phases using `static_file_state::<description>` qualify. Runtime checks, tests, builds, lint, typing and application commands are unavailable.

One verified constrained phase equals one increment. Adapt only before compilation or after verification and recorded coordinator handoff. Any proposed change to the current compiled or assessed phase invalidates that constrained continuation. Leave the bundle untouched. Obtain a new approved plan and route decision, then compile and assess a new bundle if constrained remains selected. Preserve hashes, lifecycle state, evidence and required human decision for rejected or incomplete runs in the canonical external diary. Replanning cannot revive them.
