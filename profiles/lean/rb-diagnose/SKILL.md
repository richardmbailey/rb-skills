---
name: "rb-diagnose"
description: "Use when a bug, regression, failing test, flaky test, or surprising output needs root-cause investigation before choosing a fix. Do not use for general diff review or when the cause and requested fix are already agreed."
---

# RB Diagnose

Do not edit implementation or tests during diagnosis-only work. Preserve user changes and failed outputs.

## Use the failure already available

1. State expected and observed behaviour. Collect available logs, receipts, failing inputs, configuration, seed, timing, order, platform and version. Inspect surrounding code, changes, tests and boundaries. Preserve the smallest failing case. Test one hypothesis at a time using the smallest experiment that supplies missing evidence or distinguishes explanations.
2. For timeouts, distinguish the phase that exceeded its allowance from total runtime. Inspect timings and cancellation before adjusting timeouts. If the phase is unknown, identify the smallest observation that locates it.
3. For handoff failures, inspect the actual producer/consumer contract, parser or framework before repeating upstream work. Retain malformed output as received. Separate syntax from meaning. Use structured parsers for syntax and use observed errors and acceptance cases to choose a validated semantic method. Avoid keyword or regex patches for meaning.
4. For intermittent failures, do not rerun until green. Preserve failures, concurrency, environment and execution conditions. Investigate races, leaked state, statistical instability, resource dependencies and external causes. Do not delete, skip, quarantine or weaken a test to obtain a pass. Change assertions, errors, tolerances, seeds, thresholds or fixtures only with evidence the previous expectation was wrong.
5. Use `$rb-multi-agent-systems` for failures involving agents, tools, state, retrieval, routing, budgets or recovery. If the same mechanism causes repeated failures or ad hoc repairs, compare repairing the original boundary with downstream workarounds. Avoid unrelated refactors, hidden fallbacks and wider exception handling unless explicitly required.

Stop when evidence supports the repair decision and regression test. Reopen only for a new failure or contradiction. If uncertain, report leading hypotheses and the next discriminating check.

A bug fix must normally include an automated regression test that fails before repair and passes after. Specify the level at which the defect escaped, from unit or contract to migration, stochastic or end-to-end checks. If infeasible, explain why, specify the best executable or manual alternative and name residual risk. Lint, builds, imports and smoke checks alone cannot verify the repair.

When a fix is already requested, continue with `$rb-implement-with-tests` or `$rb-tdd-scientific-code` without another approval for changing skills. Before claiming a fix, run or specify the regression test and broader check.

Report expected and actual behaviour, smallest reproduction or feedback loop, hypotheses and results, causal evidence, why existing tests did not catch the defect, proposed fix and test level. For implementation, give before/after results. Include omissions and risk. Use `$rb-working-diary` only for authorised continuity when its trigger applies. Do not write diary entries for an isolated one-turn diagnosis.
