---
name: "rb-tdd-scientific-code"
description: "Use for test-driven implementation of scientific, numerical, modelling, simulation, or domain-sensitive code, including scientific verification and review. For ordinary software changes, use $rb-implement-with-tests."
---

# RB TDD Scientific Code

Confirm requirements from the request, PRD or plan. Use `$rb-discuss` for unsettled, undelegated scientific assumptions that need human judgement. Investigate technical unknowns. Inspect available context, docs, benchmark fixtures, tests, coverage, CI and code. Missing `CONTEXT.md` alone never blocks work. For multi-agent behaviour, use `$rb-multi-agent-systems` for contracts, tool boundaries, traces, evals, failure cases and reproducibility.

## Design and implement a testable increment

Identify the smallest meaningful behaviour and its scientific failure modes. Specify units, tolerances, seeds, reproducibility policy, benchmark provenance and acceptance before writing tests. Select the required test levels for the claim.

- Unit/property tests check invariants such as dimensions, conservation, ordering, limits and sign.
- Integration tests exercise actual solvers, data loaders, files, libraries and coupled stages. Check invalid inputs, calibration, coordinates, stability and scaling where they affect results. Exercise the full workflow for claims that depend on combined stages.
- Compare trusted reference fixtures or published results with verified provenance.
- **Statistical tests for stochastic components.** Set distributional acceptance before testing and use enough independent seeds or replications. A fixed seed checks reproducibility.

Run the failing test first when possible. Keep regression evidence. When execution is unavailable, specify the executable test and report that limit. Make the smallest change, rerun and refactor while passing. Check other regimes when one fixture could mask failure. Exercise changed branches and error paths. Inspect existing coverage and diff coverage where available. Preserve thresholds unless explicitly approved.

Use a current passing result from the closest available repository CI-equivalent command or run it. Include applicable tests, lint, typing, builds, benchmarks and reproducibility checks. If impractical, run the largest relevant affordable subset and name omissions.

## Reuse scientific evidence without overstating completion

Reuse results only while relevant code, data, configuration and environment match. Before reusing a benchmark, check that the artifacts also match assumptions, algorithm, units, parameters, tolerances and execution conditions. Rerun or replace invalidated comparisons. For each proposed experiment, identify the conclusion or decision it could change. Use consequences of an established mechanism directly unless correctness or acceptance requires testing. If neither possible outcome advances the research question, proceed to the next unresolved question.

Check required final reports, committed database records and export values, provenance and receipts directly. Benchmark agreement supports reproduction under the tested conditions. Empirical validity and operational forecasting accuracy require separate evidence.

## Test Integrity Rules

Justify tolerance changes from numerical scale, domain knowledge, reference uncertainty or corrected specification. Preserve units, coordinates, sign, calibration, seeds and provenance or explain changes. Preserve validated outputs unless the human agrees to a documented change. Check broader invariants and retain real numerical paths when stubbing external boundaries. Never delete, weaken, skip or quarantine a failing test for a pass. Do not repeatedly rerun a stochastic or intermittent failure until it passes. Retain seeds, sample sizes, order, platform and failing distributions. Diagnose instability.

Review the diff, scientific assumptions, units, tolerances, seeds, benchmark provenance, integration and validation gaps. Use `$rb-review-pr-or-diff` for substantial, risky or cross-cutting changes, otherwise review inline. Unless asked to stop earlier, fix findings, rerun affected checks and re-review material fixes. Blocking findings require explicit acceptance of residual risk before claiming completion. Move to the next missing acceptance criterion after checks and review pass.

Report behaviour, assumptions, provenance, actual checks, findings, omissions and uncertainty. Distinguish numerical verification from model validity. Use `$rb-working-diary` at meaningful cross-session checkpoints. Skip it for an isolated change.
