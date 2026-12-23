---
name: "rb-execute-plan"
description: "Use for linear execution of existing plans under standard conditions by default, with automated behavioural tests, risk-based review, CI-equivalent checks, and verified tasks. Use $rb-sprint for recurring PRD alignment or replanning."
---

# RB Execute Plan

Follow the approved order and own phase status. Use `$rb-create-implementation-plan` for initial planning, `$rb-sprint` for authorised adaptation and `$rb-implement-with-tests` directly for one bounded change.

## Authority and route

Honour a hold pending route choice until the human chooses or explicitly lifts it. A general request to resume preserves that condition. Apply the route default only to work authorised to start. Execute under the `standard` route unless the human explicitly specifies another route in the request or approved plan. Missing and `undecided` mean standard. Risk alone never selects constrained.

For an explicit constrained route, follow [constrained execution](references/constrained-execution.md) before phase work instead of the loop below. The constrained route retains its own verification and checkpoint requirements, including exact authority, assessment, independent review and static-only verification.

Reorder only when a dependency or executable verification requirement makes the next task impossible. Record why. If the strategy fails, stop affected work and report evidence. Ask only for an unresolved material decision, required approval or expanded authority. Keep adaptive replanning within explicit authority. Preserve scope, architecture, acceptance, permissions, migrations, rollout and accepted risk.

## Standard execution

1. Read the plan, requirements, repository instructions, worktree and current evidence. Preserve unrelated changes. Prefer a walking-skeleton approach when making an incomplete phase executable. Reuse the phase checklist. Split out detail only when needed. Record goal, scope, dependencies, tasks, acceptance and test/CI commands.
2. For multi-agent architecture use `$rb-multi-agent-systems`. Parse stable syntax structurally and use validated semantic methods for meaning. Match tests to the failure boundary, including adverse decisions and side effects. Preserve coverage thresholds.
3. Set the review gate before editing. Require an independent sub-agent review for substantial, high-risk, or cross-cutting changes and explicit plan or repository gates. Examples include permission changes, migrations, public contracts and independently owned components. For small local work without that gate, inline review is sufficient. Record why.
4. Use `[ ]` planned, `[x]` implemented and `[v]` verified. Give the next task’s scope, acceptance, context and required evidence to `$rb-implement-with-tests` or `$rb-tdd-scientific-code`. Inspect the implementation before recording `[x]`, test results and open findings.
5. Map results to phase acceptance. Reuse passing results while code, dependencies, configuration, fixtures and execution conditions relevant to them match. Rerun invalidated checks, test new interactions and inspect required final documents, database records and exports directly. Identify the uncertainty before adding checks. Use a current passing result from the closest available repository CI-equivalent command or run it. If impractical, run the largest relevant affordable subset and record omissions, reasons and risk.
6. Review the full diff for defects, integration, scope, hidden fallbacks and weakened tests. A reviewer independent of implementation may cover a group with task-specific verdicts. Supply requirements, scoped diff, results and limits for any missing or invalidated independent verdict. Require separate recovery/deployment review only for distinct risk or an explicit gate. Before side effects, check authority, state, cleanup and approvals.
7. Fix in-scope findings, rerun affected tests and re-review material fixes. For an affected verified task, return that task to `[x]`. Keep failures and diagnostics and do not weaken tests or rerun intermittent failures until green.
8. Mark `[v]` only when applicable behavioural evidence and review pass. Where required, wait until an independent sub-agent returns a favourable verdict for that task. If unavailable, retain `[x]` and report the blocker. For infeasible automation, document why, perform the alternative check and obtain explicit risk acceptance. Use artifact checks for non-executable changes. Lint, builds and smoke checks alone cannot verify behaviour.

Complete the phase only when every required task is `[v]`, exit criteria are met and integration, CI and review gates pass. Continue authorised work. If preparation stalls, reassess the dependency before another cycle. Record the missing outcome, evidence gained and smallest advancing action. Require dependencies only for acceptance, explicit gates or observed failures. Continue independent work.

Report delivered behaviour, task/phase status, test and review results, omissions, risks and next action. Link evidence. Use `$rb-working-diary` when continuity is needed.
