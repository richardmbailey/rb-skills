---
name: "rb-diagnose"
description: "Use when a bug, regression, failing test, flaky test, or surprising output needs root-cause investigation before choosing a fix. Do not use for general diff review or when the cause and requested fix are already agreed."
---

# RB Diagnose

Investigate a failure before choosing a repair. Do not edit implementation or tests during diagnosis-only work. Preserve user changes in the worktree.

## Use the failure already available

1. State expected and observed behaviour. Start with retained logs, inputs, versions and execution receipts. Capture the failing output, input, configuration or seed, execution order, timing, platform and affected version or commit where relevant.
2. Read surrounding code, tests, recent changes, logs, configuration and integration boundaries. Test one hypothesis at a time with the smallest discriminating experiment. Run a new reproduction only if it supplies missing evidence or distinguishes remaining explanations. Preserve the smallest known failing case. Do not repeat a full workflow just to obtain another copy of a localised failure.
3. For a timeout, distinguish the phase that exceeded its allowance from the total operation time. Inspect phase timings and cancellation evidence before changing a general timeout. If the phase is unknown, state the limit and choose the smallest experiment that can identify it.
4. If a producer-to-consumer handoff failed, check the actual contract, parser or framework boundary before repeating upstream work. Preserve failed outputs without repairing or replacing them. For text handling, distinguish parsing defects from failures to understand meaning. Use structured parsers for stable syntax. Inspect errors and acceptance criteria before choosing a validated semantic method. Do not extend brittle keyword or regex heuristics to hide errors.
5. For intermittent failures, do not rerun until green. Preserve the failing seed, ordering, timing, concurrency, environment and output. Check for races, leaked state, statistical instability, resource dependence or external causes. Do not delete, skip, quarantine or weaken a test to obtain a pass. Change assertions, errors, tolerances, seeds, coverage thresholds or fixtures only when evidence shows the previous expectation was wrong.
6. For multi-LLM-agent failures, use `$rb-multi-agent-systems` to localise issues across agents, tools, state, retrieval, provider routing, budgets or recovery.
7. If successive attempts fail through the same mechanism or need similar ad hoc repairs, reassess the proposal. Compare fixing the original failure boundary with adding another downstream workaround. Avoid unrelated refactors and silent fallbacks or broader exception handling unless the product explicitly requires that failure behaviour.

## Decide and report

Stop once evidence supports the requested repair decision and its regression test. Reopen diagnosis only when a new failure or contradiction warrants it. If the cause remains uncertain, report the leading hypotheses and next discriminating check.

A bug fix must normally include an automated regression test that fails against the defective behaviour and passes after the repair. Do not create or edit that test during diagnosis-only work. Specify the test level where the regression escaped, such as unit, integration, contract, migration, workflow, stochastic or end-to-end. If automation is infeasible, give the technical reason, the best executable or manual check and the remaining regression risk. Lint, build, import and smoke checks cannot replace behavioural coverage.

If the user already requested a fix, use `$rb-implement-with-tests` or `$rb-tdd-scientific-code` once diagnosis supports the repair. Do not seek approval again solely for the skill transition. Do not claim a fix without running or specifying the regression test and broader check.

Report expected and observed behaviour, the smallest reproduction or best available feedback loop, hypotheses tested and their results, evidence for the cause, why existing tests did not catch the defect, and the proposed fix and test level. If implementation was requested, report regression results before and after the fix. Include checks run, omitted checks and residual risk.

Use `$rb-working-diary` only when its trigger applies and the user has authorised durable continuity. Do not write diary entries for an isolated one-turn diagnosis.
