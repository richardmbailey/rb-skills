---
name: "rb-audit-test-suite"
description: "Use when independently testing whether a project's tests detect specified defects, preserve regressions and propagate failures. Pair with rb-build-test-suite for reliable test-suite construction. Exclude routine test runs, general diff review and agent-skill evaluations."
---

# RB Audit Test Suite

Assess the tests by running them against known behaviours and deliberate faults.
Produce executable evidence of gaps and retain the resulting regression cases.
A passing suite alone does not establish that its assertions detect wrong results.

## Selection and ownership

Use this skill for a direct test-suite audit or the paired workflow requested
through `$rb-build-test-suite`. A direct audit returns findings and executable
challenges; it does not authorize repairs to application code or developer tests.
If the current agent built the tests, invoke a separate auditor through the host's
documented delegation tools. If delegation or independence is unavailable, report
the required independent audit as incomplete. Use services within existing authority.
If the task includes authorized construction or repair of the suite, follow the
[paired workflow](references/paired-workflow.md) for dispatch and repair rounds.

The builder owns production tests. The auditor owns challenge tests and findings.
Both use disposable copies for intentional defects. The host owns dispatch and
scope; deterministic commands own execution outcomes and loop state. Shared files
and different agent names do not establish enforced write or oracle isolation.

## Inputs

Read requirements, interfaces, numerical bounds, known failures and saved test
commands. Obtain the candidate source/test/configuration identity and current
policy. Identify required fault classes and historical regressions before running
challenges. Missing scientific criteria or disputed requirements remain explicit
gaps; do not infer expected values from the implementation under test.

Read [challenge design](references/challenge-design.md). For numerical code, also
use the builder's scientific guidance and independently derived reference values.
The [numerical example](examples/numerical/README.md) supplies an executable
healthy/weak/repaired demonstration; its model-specific values are not universal
numerical tolerances.

## Procedure

1. Before reading the builder's tests, derive a bounded challenge plan from
   requirements and historical failures. Record requirement IDs, fault classes,
   independent oracles and expected observations. Then inspect the code, tests,
   fixtures, mocks, exclusions and execution entry point. Label later discoveries.
2. Review actual test collection and execution. Check exact IDs and imported/build
   origins, nonempty selection, skipped/xfail outcomes, assertions, tolerances,
   randomness controls and real integration boundaries. Identify tests that pass
   without exercising or checking the claimed behaviour.
3. Write deterministic audit tests. Each challenge establishes that the healthy
   control passes and the targeted defect fails for a relevant assertion. Keep
   exact expected test identities and raw native results. A crash, import error,
   missing test or timeout is an invalid experiment, not successful detection.
   Audit tests themselves return zero only when those expectations are satisfied.
4. Run all required historical regression challenges. Keep an explicit disposition
   for each inherited failure, including why a case does not apply to a changed
   interface. Do not replace an exact known failing input with a nearby example.
   Reject removal or weakening of a required historical test to obtain a pass.
5. Exercise the saved completion command with an early failed test, failed lint or
   type check, unavailable required tool and timeout, where those components exist.
   A later successful command cannot erase an earlier failure. Use a fresh owned
   temporary directory and retain partial output. Do not alter the real candidate
   to simulate these failures.
6. Return a candidate-bound review with requirement, counterexample, raw evidence,
   proposed correction and blocking status for each finding. Distinguish a test
   defect, application defect, invalid challenge and unresolved requirement.
7. For a standalone audit, freeze the candidate, run all required project and
   audit commands, and review that exact result. Candidate edits invalidate affected
   evidence. Missing or altered command logs block acceptance. Retain raw audit
   evidence in CI artifacts when using an ephemeral runner.

## Completion and limits

Report the verified scope, unresolved findings, surviving faults, invalid cases,
unrun checks and the coordinator's actual terminal state when used. Report any
limitations of independence or shared access.
Do not repeatedly run an unchanged failing candidate until it happens to pass.

Deliver the executable audit tests, challenge/requirement map, findings, receipts
and exact rerun commands. Reuse the builder's evidence note and HTML report for a
paired task rather than creating a second report application. The standalone
[behavioural evaluation plan](evals/eval-plan.json) tests this skill's routing and
judgements; its definitions are not evidence that those agent trials ran.

Invoke `$rb-audit-test-suite` in Codex or `/rb-audit-test-suite` in Claude Code.
