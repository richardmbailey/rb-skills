---
name: "rb-project-language"
description: "Build or update CONTEXT.md for shared project terminology, units, assumptions and invariants. For a general repository tour use $rb-explain-codebase."
---

# RB Project Language

## Procedure

Use authoritative documentation and source code to build or update `CONTEXT.md`, the shared vocabulary and domain-context artifact. Define recurring domain terms, variables, units and invariants concisely. Identify ambiguous or overloaded names. Link definitions to sources, implementations or benchmarks. Ask only when ambiguity affects interpretation, units, assumptions or acceptance. Keep unresolved competing definitions and preserve names unless renaming is authorised.

Document established agent roles and handoffs as terms. Use `$rb-multi-agent-systems` when the human also asks to design, review, or debug the orchestration architecture. Link wider specifications, plans or architecture instead of copying them. Record substantial vocabulary decisions through `$rb-working-diary`.

## Capture for scientific code

Include concepts the project uses. Mark unknown units or assumptions as unknown.

- State variables, parameters, units, dimensions, coordinate systems and sign conventions.
- Boundary conditions, forcing, sources and sinks, conservation or balance laws.
- Stochastic assumptions and seed policy.
- Benchmarks, observation operators, calibration and validation assumptions, data provenance and trusted outputs.
