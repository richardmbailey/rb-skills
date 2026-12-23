---
name: "rb-implement-with-tests"
description: "Use for one bounded agreed change with automated behavioural tests, suitable test levels, executable checks, and review. For plan ownership, use $rb-execute-plan or $rb-sprint."
---

# RB Implement With Tests

Implement one agreed ordinary change. Use `$rb-execute-plan` for linear plan ownership and `$rb-sprint` for recurring PRD reconciliation and adaptation. Do not create, resequence, or mark a multi-phase plan complete. Return evidence to the owner of `[ ]`, `[x]` and `[v]`. Use `$rb-tdd-scientific-code` for scientific invariants.

## Select checks and know when to proceed

1. Establish user-visible acceptance. Use `$rb-discuss` only for unsettled, undelegated decisions about behaviour, scope, compatibility, authority or acceptance that need human judgement. Inspect the worktree, `AGENTS.md`, `CONTEXT.md`, relevant docs, code, tests, coverage and CI. Preserve user changes. Explain wider edits. Obtain explicit approval for new dependencies, migrations, destructive operations, secret-handling changes and broad architecture changes.
2. Select the test level for the likely failure boundary. Use unit/property checks for logic, integration tests for real boundaries, contracts for compatibility, migrations for existing data and rollback, and end-to-end checks for critical workflows. Add smoke, performance, security or concurrency checks when those failures are plausible.
3. Add or update an automated test unless existing coverage distinguishes correct from defective behaviour. Exercise a relevant negative, boundary or failure path for changed decisions, validation, interactions and side effects. Consider denial, timeouts, partial or corrupt responses, duplicates, idempotency and rollback. Check non-executable artifacts directly. For infeasible automation, document why, the alternative check and remaining risk before editing.
4. Run the focused baseline when possible. Preserve a failing regression at the actual defect boundary. If an SDK rejects malformed output before custom validation, exercise the SDK. Implement minimally, check intended and failure paths, then refactor while tests pass. Parse stable syntax structurally. Use validated semantic methods for meaning within project technology constraints. Bound model inputs, validate typed outputs and test representative errors and visible failure.
5. Check affected consumers, interfaces, persistence, integrations and workflows. Inspect changed branches and diff coverage where available. Preserve thresholds unless explicitly approved. Do not introduce a universal percentage target. Use the closest available repository CI-equivalent command or the largest relevant affordable subset. Record omissions, reasons and risk.
6. Reuse passing evidence while relevant code, dependencies, configuration, fixtures and execution conditions match. Rerun checks invalidated by edits. Before more checks or retries, identify the uncertainty and decision they affect. Use focused component or contract checks for local defects and end-to-end checks for coupled acceptance or release gates. Each additional live attempt must address a remaining uncertainty and follow retry and side-effect rules.
7. Review diff, tests, docs and behaviour. Use `$rb-review-pr-or-diff` for substantial, risky or cross-cutting changes, otherwise review inline. Complete the final review+fix loop unless asked to stop earlier. Fix findings, cover new failure paths, rerun affected checks and re-review material fixes. Leave unaffected accepted work closed.

Proceed once checks and review pass and acceptance is clear. Block affected work for unmet requirements, explicit gates or evidence an action is unsafe or incorrect. Continue independent authorised work. Record unrelated failures and optional hardening. Closing a blocking finding requires explicit risk acceptance. Recheck authority, state and required cleanup before side effects.

## Test Integrity Rules

Preserve failing tests and diagnostics, including seeds, timing, order and environment. Do not rerun an intermittent test until it happens to pass. Never delete, skip, quarantine or weaken a test for a pass. Change assertions, fixtures, thresholds, type checks or expected errors only with evidence the expectation was wrong and approval if behaviour changes. Test observable behaviour with realistic integration paths and stubs at genuine boundaries. Lint, builds, imports and smoke checks alone cannot establish behavioural coverage.

Report changed behaviour, tests and CI results, review findings, omissions and consequences. Limit claims to checks performed. Use `$rb-working-diary` for cross-session continuity.
