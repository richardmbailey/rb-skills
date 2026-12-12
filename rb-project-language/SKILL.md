---
name: "rb-project-language"
description: "Build or update CONTEXT.md for shared project terminology, units, assumptions and invariants. For a general repository tour use $rb-explain-codebase."
---

# RB Project Language

Use this skill to build or update `CONTEXT.md`, the shared vocabulary and domain-context artifact.

## Procedure

1. Inspect docs and source code.
2. Extract domain terms, variables, units, and recurring concepts.
3. Identify ambiguous or overloaded terms.
4. Resolve terms from authoritative project sources first. Ask only about ambiguity that changes interpretation, units, assumptions, or acceptance. Preserve competing definitions explicitly when the project has not resolved them.
5. Document established agent roles and handoffs as terms. Use `$rb-multi-agent-systems` when the human also asks to design, review, or debug the orchestration architecture.
6. Update `$rb-working-diary` with durable vocabulary and context decisions when the work is substantial.
7. Update or draft `CONTEXT.md`. Keep definitions concise and link to their source, implementation, or benchmark. Preserve established names unless renaming is authorised. Do not copy the architecture, plan, or full scientific specification into the glossary.

## Capture for scientific code

Include only concepts the project uses. Mark unknown units or assumptions as unknown. Do not invent entries to complete this checklist.

- state variables
- parameters
- units
- dimensions
- coordinate systems
- sign conventions
- boundary conditions
- forcing terms
- source and sink terms
- stochastic assumptions
- random seed policy
- conservation or balance laws
- benchmark cases
- observation operators
- calibration and validation assumptions
- data provenance
- trusted outputs
