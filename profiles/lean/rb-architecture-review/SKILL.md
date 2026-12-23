---
name: "rb-architecture-review"
description: "Use when the user wants an architectural critique of a codebase, including boundaries, coupling, duplication, hidden assumptions, and improvement opportunities. For neutral orientation to an unfamiliar repository, use $rb-explain-codebase."
---

# RB Architecture Review

Inspect structural problems and opportunities for clearer boundaries. Refactor only if asked.

1. Read `AGENTS.md` and `CONTEXT.md` if present. Note missing context and continue. Identify the decision, then map major modules, responsibilities, and relevant data and control paths. Stop expanding if more inspection would not change the recommendation. Name material areas left uninspected.
2. Check for shallow modules, unclear names, duplication, implicit dependencies, hidden scientific assumptions, poor test seams, circular imports, scattered configuration, coupling, and ownership gaps. Distinguish structural risks from style preferences.
3. Propose deeper modules with simple interfaces and testable contracts where evidence warrants them. Explain the failure or change cost removed. Check that proposals preserve behaviour, public APIs, data contracts, deployment constraints, and user workflows. Keep project conventions unless a change has a clear payoff. Prefer the simplest sufficient design. Require evidence before moving from explicit state machines to dynamic planning or orchestration. Prefer small tested refactors over rewrites.
4. Use `$rb-multi-agent-systems` for multiple LLM agents, agentic state machines, or stateful orchestration. Use `$rb-working-diary` only when triggered and authorised for durable continuity. Skip diary entries for an isolated review.

Return the architecture map, risks ranked by impact and likelihood, trade-offs, non-goals, and open questions. When risks warrant action, give a prioritised sequence of safe increments and the tests or checks for each. Otherwise say no actionable risks were found and omit the plan.
