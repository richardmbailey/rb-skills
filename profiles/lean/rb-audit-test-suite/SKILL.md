---
name: "rb-audit-test-suite"
description: "Use when independently testing whether a project's tests detect specified defects, preserve regressions and propagate failures. Pair with rb-build-test-suite for reliable test-suite construction. Exclude routine test runs, general diff review and agent-skill evaluations."
---

# RB Audit Test Suite

Test whether assertions detect specified faults and known regressions. A direct audit authorises findings and executable challenges only. For authorised construction or repairs through `$rb-build-test-suite`, follow the [paired workflow](references/paired-workflow.md). If you built the tests, use documented host delegation to invoke a separate auditor within existing service authority. Report incomplete independent audit if unavailable.

The builder owns production tests. The auditor owns challenge tests and findings. Use disposable copies for deliberate faults. The host owns dispatch and scope. Deterministic commands determine results and loop state. Report limits of independence and shared access. Describe any enforced limits on writes and access to reference answers, especially when agents share files.

1. Read requirements, interfaces, numerical bounds, historic failures, saved commands, policy and candidate source/test/configuration identity. Before reading developer tests, record a bounded plan with requirement IDs, required fault classes, independent oracles and expected observations. Leave missing or disputed criteria as gaps. Follow [challenge design](references/challenge-design.md) and the builder’s scientific guidance for numerical code. Use independently derived values. The [numerical example](examples/numerical/README.md) demonstrates healthy, weak and repaired cases with model-specific tolerances.
2. Inspect code, fixtures, exclusions, mocks and entry point. Label subsequent discoveries. Verify build/import origins, actual nonempty collection and execution, exact IDs, skips/xfails, assertions, tolerances, randomness controls and real integration paths. Identify tests that can pass without checking the claimed behaviour.
3. Write deterministic audit tests. Require healthy control success and targeted defect failure on the relevant assertion. Preserve expected IDs and raw native results. A crash, import error, missing test or timeout invalidates the experiment. Audit tests return zero only when expected observations hold.
4. Run all required historical challenges. Record each inherited failure’s disposition and justify any inapplicable case. Do not replace an exact known failing input with a nearby example or weaken/remove required tests for a pass.
5. In a fresh owned temporary directory exercise the saved command with early test, lint or type failure, missing required tool and timeout where applicable. Verify later successes cannot hide earlier failures. Keep partial output and the real candidate intact.
6. Bind findings to the candidate. Give the requirement, counterexample, raw evidence, proposed correction and blocking status. Distinguish test defects, application defects, invalid challenges and unresolved requirements.
7. For standalone audits freeze the candidate, run all required project and audit commands, then review that exact result. Edits invalidate affected evidence. Missing or altered command logs block acceptance. Retain raw audit evidence as CI artifacts on ephemeral runners. Do not repeatedly run an unchanged failing candidate until it passes.

Deliver audit tests, challenge/requirement map, findings, receipts and exact rerun commands. Report verified scope, unresolved findings, surviving faults, invalid and unrun cases and actual coordinator terminal state if used. Reuse the builder’s note and HTML report for paired work. The [behavioural evaluation plan](evals/eval-plan.json) defines routing and judgement trials. Claim completed trials only with execution evidence.

Invoke `$rb-audit-test-suite` in Codex or `/rb-audit-test-suite` in Claude Code.
