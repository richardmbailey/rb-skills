---
name: "rb-explain-codebase"
description: "Use when the user needs orientation to an unfamiliar repository: its structure, control flow, data flow, dependencies, and change hotspots. Do not use for architectural critique or to explain one specific diff."
---

# /rb:explain-codebase - understand the codebase

Orient the reader before they make changes. Scale inspection to their question. For a module question, follow dependencies only as far as they affect the answer.

1. Read `AGENTS.md`, `CONTEXT.md`, and the README or setup documents relevant to the question. Inspect the entry points and configuration that govern the area.
2. Trace one representative request or operation from entry point to output. Follow control, data, important state changes, and a failure path. Expand to another flow only when it changes the explanation.
3. When the system has multiple LLM agents, use the relevant mapping guidance in `$rb-multi-agent-systems` for agents, handoffs, tools, state, retrieval, observability, evals, providers, and durability. Keep the task to orientation. Design or structural critique requires a separate request.
4. Explain the project and the part examined. Cite files and symbols for ownership, behaviour, and dependencies. Include relevant run, build, and test commands, configuration, integrations, likely change hotspots, and test seams. Mark unknowns explicitly and identify a safe next investigation when useful.

Keep orientation read-only unless the human separately asks for edits. Use `$rb-working-diary` only when its trigger conditions apply and the human authorises durable continuity. Do not write diary entries for an isolated one-turn orientation.
