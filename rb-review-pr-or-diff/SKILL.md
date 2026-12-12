---
name: "rb-review-pr-or-diff"
description: "Review a pull request or diff for defects, regressions, and test risks. Give severity, file references, impact, and fixes. For teaching-oriented explanations, use $rb-explain-diff."
---

# /rb:review - review a PR or diff

## Purpose

Review changes for actionable defects, regressions, missing or inadequate tests, and maintainability risks. Default to review only; do not edit code unless the human explicitly asks for fixes.

## Procedure

1. Inspect the diff or PR scope, including added, modified, deleted, and generated files.
2. Read relevant surrounding code, tests, coverage configuration, CI workflows, migrations, and public interfaces touched by the change.
3. Read `AGENTS.md` and `CONTEXT.md` when present and relevant, especially for domain logic, scientific assumptions, deployment, testing conventions, or project-specific rules.
4. If the diff affects multiple LLM agents, an agentic workflow, or an orchestration layer, also use `$rb-multi-agent-systems` to review whether the control model is the simplest sufficient architecture, along with agent boundaries, tool permissions, handoffs, state, structured outputs, tracing, evals, retrieval, provider routing, durability, and the required test matrix.
5. For text-handling changes, check that stable syntax uses structured parsing and semantic tasks use a method validated against representative meaning-dependent cases. Flag brittle heuristics when concrete failures or unsupported assumptions threaten correctness. Do not require an LLM solely because another validated semantic method was used. Check model-backed paths for typed outputs, validation, failure handling, and held-out evals where practical.
6. Review the testing strategy against the likely regression boundary:
   - unit or property tests for local logic and invariants;
   - integration tests for database, filesystem, network, queue, framework, solver, process, or service boundaries;
   - contract tests for public APIs, schemas, events, tools, and compatibility;
   - migration and rollback tests for existing data or state changes;
   - end-to-end tests for critical user or operational workflows;
   - stochastic, performance, security, concurrency, recovery, and multi-agent evals where those risks are material.
7. Check that new decisions, validation rules, external interactions, and side effects include relevant negative, boundary, timeout, permission-denial, partial-failure, duplicate, idempotency, rollback, or corrupted-response cases.
8. Check test integrity:
   - no deleted, skipped, quarantined, or weakened test merely to make the suite green;
   - no unjustified assertion, tolerance, seed, fixture, type-check, or coverage-threshold weakening;
   - no repeated rerun-until-green treatment of an intermittent failure;
   - mocks do not bypass the behaviour supposedly under test;
   - important integration paths are not represented only by isolated mocks.
9. Expand into architecture, security, migrations, numerical behaviour or performance only when the changed behaviour creates that risk. Use `$rb-working-diary` only when its trigger applies and the human has authorised durable continuity. Do not write diary entries for an isolated one-turn review.

## Reuse evidence and limit follow-up review

Check supplied passing results against the actual diff and conditions. Run a focused check when a material uncertainty remains, a relevant condition changed, or the project explicitly requires independent execution. Explain which condition applies. After a fix, review the changed parts and any conclusions it could invalidate. A single review may cover a coherent repair, its tests and integration. Reopen other accepted parts only if the fix exposes a new risk.

Require separate operational assessment only when authority changes, side effects are uncertain, recovery or deployment creates risks outside code review, or an explicit gate requires it. Routine status, same-scope renewal and handoff do not require separate review packages. A code review never substitutes for required fresh authority or cleanup checks.

Judge issues by evidence and impact. Flag wrongly levelled tests when a plausible regression could escape. Do not impose a universal numerical coverage target. Check changed behaviours and branches, project thresholds and diff coverage where available. Do not turn every uncertainty into a required test.

## Output

Lead with supported findings ordered by severity. Give each a title, tight file and line reference when possible, user-visible or developer-visible impact, and concrete fix. Say when there are no actionable findings. For a blocker, identify the affected requirement or gate, the failure or missing acceptance evidence, and the action that cannot proceed. Check whether an unrelated defect actually affects the requested behaviour or gate before treating it as a blocker.

In a substantial review, follow findings with questions or assumptions, tests and gaps, then a brief change summary. Keep uncertain risks and optional improvements separate from blockers. Include checks omitted and residual risks. For a small review, omit empty sections and report the findings and verification limits directly. Return the scoped verdict with any blockers and unanswered material questions. If none remain, finish without creating another review artifact or repeating the test inventory.

Severity guide:

- `P0` requires immediate repair due to data loss, a security issue or complete breakage.
- `P1` indicates a likely bug or serious regression.
- `P2` indicates a correctness, maintainability or test gap that should be fixed.
- `P3` indicates a minor improvement or cleanup.
