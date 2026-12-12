---
name: "rb-tdd-scientific-code"
description: "Use for test-driven implementation of scientific, numerical, modelling, simulation, or domain-sensitive code, including scientific verification and review. For ordinary software changes, use $rb-implement-with-tests."
---

# RB TDD Scientific Code

## Procedure

1. Confirm requirements from the user, PRD or implementation plan. Use `$rb-discuss` if an unsettled and undelegated scientific assumption or requirement needs the user's judgement to decide the model or its acceptance. Investigate technical unknowns independently. Inspect available `CONTEXT.md`, docs, benchmark fixtures, tests, coverage, CI commands and code. A missing context file alone does not block work.
2. For multi-LLM-agent behaviour, use `$rb-multi-agent-systems` to define testable contracts, tool boundaries, traces, evals, failure cases and reproducibility expectations.
3. Identify the smallest meaningful behaviour and its scientific failure modes. Before writing a test, define units, tolerances, seed and reproducibility policy, benchmark provenance, test level and acceptance criteria.
4. Select the required test levels for the model and claim:
   - Unit or property tests for mathematical logic, transformations and invariants such as dimension, conservation, ordering, limiting cases or sign conventions.
   - Component or integration tests for solvers, loaders, databases, files, external libraries and coupled model or data stages. Test invalid inputs, calibration, coordinate systems, numerical stability or scaling at the boundary where they matter.
   - Benchmark regression tests against trusted fixtures or published results, with checks on data provenance.
   - Statistical tests for stochastic components. Set the distributional criterion before testing and use enough seeds or replications to assess it. A fixed seed can check deterministic reproducibility.
   - End-to-end checks when the result depends on several coupled stages.
5. Work in small increments. Write and run a failing test first when execution is available. For a defect, preserve the failing regression evidence. If execution is unavailable, describe the executable test and report the limit. Implement the smallest change, rerun the test and refactor while checks pass. Add checks when one fixture could pass while the model fails elsewhere.
6. Use existing coverage tooling and diff coverage where available. Exercise changed branches, error paths and scientific regimes. Preserve thresholds unless the user explicitly approves a change. Use `$rb-working-diary` for cross-session continuity and record scientific decisions and evidence once at meaningful checkpoints. Skip diary work for an isolated bounded change.
7. Use current passing evidence from the closest available repository CI-equivalent command, or run it. Include applicable tests, linting, typing, builds, benchmarks and reproducibility checks. If the full suite is impractical, run the largest relevant affordable subset and name the omitted checks.
8. Review the diff, tests, scientific assumptions, units, tolerances, seeds, benchmarks, provenance, integration boundaries and validation gaps. Use `$rb-review-pr-or-diff` for substantial, risky or cross-cutting changes; otherwise review inline. Fix actionable findings, rerun affected checks and re-review material fixes. The review and fix cycle applies unless the user explicitly asks to stop before it. Scientifically complete work has no blocking findings unless the user explicitly accepts residual scientific or validation risk.

## Reuse scientific evidence without overstating completion

Reuse passing checks only while the relevant code, data, configuration and environment match. Reuse a trusted benchmark only after the artifacts show that relevant data, assumptions, algorithm, units, parameters, tolerances and execution conditions match. Rerun or replace the affected comparison when any of those conditions changes. A new session or report draft alone does not require recomputation.

Before proposing another scientific experiment, identify which requested conclusion or decision could change. Use a result that follows from an established mechanism unless implementation correctness or explicit acceptance needs a check. If neither possible outcome advances the research question, proceed to the next unresolved question.

Check required final reports, committed database records and export values, provenance and receipts directly. Benchmark agreement establishes how closely the implementation reproduces the reference under the tested conditions. Claims of empirical validity or operational forecasting accuracy require their own evidence. Move to the next missing acceptance criterion once the applicable checks and review pass.

## Test Integrity Rules

- Do not loosen tolerances merely to make a test pass; justify tolerance changes from numerical scale, domain knowledge, benchmark uncertainty, or a corrected model specification.
- Do not overfit to a single benchmark fixture when an invariant or property should hold more broadly.
- Do not silently change units, coordinate systems, sign conventions, random seeds, calibration assumptions, or benchmark provenance.
- Do not delete, skip, quarantine, or weaken a failing scientific test merely to make the suite green.
- Do not repeatedly rerun a stochastic or intermittent failure until it passes. Preserve seeds, sample sizes, execution order, platform details, and failing distributions; diagnose flakiness or statistical instability.
- Do not use a single fixed seed as the only evidence for a stochastic claim when the requirement is distributional.
- Do not mock away the numerical or scientific behaviour being validated. Use stubs at external boundaries while retaining realistic integration tests for important coupled paths.
- Preserve existing validated outputs unless the human agrees they should change and the reason is documented.

## Output

Report the behaviour implemented, the scientific assumptions and provenance that affect it, and the checks actually run. Distinguish numerical implementation checks from evidence that the scientific model is valid. Include material review findings, omitted checks, and remaining uncertainty without listing irrelevant test categories.
