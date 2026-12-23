---
name: "rb-explain-codebase"
description: "Use when the user needs orientation to an unfamiliar repository: its structure, control flow, data flow, dependencies, and change hotspots. Do not use for architectural critique or to explain one specific diff."
---

# RB Explain Codebase

Orient the reader without editing unless edits are separately authorised. Scale inspection to the question and follow dependencies only as far as they matter.

1. Read `AGENTS.md`, `CONTEXT.md`, and relevant README or setup documents. Inspect entry points and configuration.
2. Trace one representative operation from entry to output, including control, data, state changes, and a failure path. Add flows only when they change the explanation.
3. For multiple LLM agents, use `$rb-multi-agent-systems` to map roles, handoffs, tools, state, retrieval, observability, evals, providers, and durability. Design or structural critique needs a separate request.
4. Explain the system and area inspected. Cite files and symbols for ownership, behaviour, and dependencies. Include relevant run, build, and test commands, configuration, integrations, likely change hotspots, and test seams. Mark unknowns and give a safe next investigation when useful.

Use `$rb-working-diary` only when its trigger applies and durable continuity is authorised. Skip diary entries for one-turn orientation.
