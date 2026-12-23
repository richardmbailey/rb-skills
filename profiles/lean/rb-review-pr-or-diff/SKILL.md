---
name: "rb-review-pr-or-diff"
description: "Review a pull request or diff for defects, regressions, and test risks. Give severity, file references, impact, and fixes. For teaching-oriented explanations, use $rb-explain-diff."
---

# RB Review PR or Diff

Review only unless the human explicitly requests fixes. Inspect the full diff, including generated and deleted files. Read the surrounding code, public interfaces, migrations, tests, coverage, CI and relevant `AGENTS.md` and `CONTEXT.md`.

1. Follow changed behaviour into affected integrations. Examine architecture, security, numerical or performance risks where the diff raises them. For agentic workflows use `$rb-multi-agent-systems` to assess the simplest sufficient control model, agent/tool permissions, handoffs, state, typed outputs, traces, evals, retrieval, routing, durability and test matrix.
2. Check structured parsing for stable syntax and representative validation for meaning-dependent tasks. Flag heuristics with concrete failures or unsupported assumptions. An existing validated semantic method suffices. Check typed model outputs, validation, failure handling and held-out evals where practical.
3. Review the testing strategy against the likely regression boundary. Check local logic and invariants, real integration paths, public compatibility, existing-data migration and rollback, and critical workflows. Include stochastic, performance, security, concurrency, recovery or agent evals for material risks. Check relevant adverse paths for changed decisions, validation, external interactions and effects, including denial, timeouts, partial failures, duplicates, idempotency and corrupted responses.
4. Check test integrity across assertions, tolerances, seeds, fixtures, type checks and coverage thresholds. Flag tests deleted, skipped, quarantined, weakened or rerun to obtain green, and mocks bypassing the claimed boundary. Flag wrongly levelled tests when a plausible regression escapes. Inspect changed behaviour, branches, existing thresholds and diff coverage where available. Do not impose a universal numerical coverage target. Do not turn every uncertainty into a required test.

## Reuse evidence and limit follow-up review

Validate supplied results against the diff and execution conditions. Run focused checks for material uncertainty, changed conditions or required independent execution. Explain why. After fixes, revisit affected conclusions and new risks. One review may cover a coherent repair, tests and integration.

Require a separate operational assessment only for changed authority, uncertain effects, distinct recovery/deployment risks or explicit gates. A code review never substitutes for required fresh authority or cleanup checks. Use `$rb-working-diary` only for authorised durable continuity when its trigger applies. Skip it for an isolated review.

## Return a scoped verdict

Lead with evidence-backed findings in severity order. Give each a title, file and line where possible, impact and concrete fix. Assign P0 for data loss, security issue or complete breakage needing immediate repair, P1 for likely bug or serious regression, P2 for a correctness, maintainability or test gap requiring repair, and P3 for minor improvement.

For blockers, identify the affected requirement or gate, failure or missing evidence and action prevented. Verify unrelated defects affect acceptance before blocking. Separate uncertain risks and optional improvements. Report no actionable findings when applicable. For substantial reviews, follow with open questions, assumptions, tests and gaps, then a brief change summary. Include omitted checks and residual risk. Small reviews need only findings, material questions and verification limits.
