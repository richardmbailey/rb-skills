---
name: rb-multi-agent-systems
description: "Design, review or debug coordination between multiple LLM agents. Exclude single-agent tool use and routine delegation of the current task."
---

# RB Multi-Agent Systems

Do not select this skill for a single-agent system merely because it uses tools, MCP, retrieval, structured outputs, provider routing, or durable execution.

## Modes

Resolve the requested design decision, review evidenced risks, or localise the failure. Preserve a working stack unless evidence supports a change. Ask only about unresolved decisions affecting behaviour, trust, side effects, duration, or acceptance.

## Architecture choices

Use the simplest architecture that can express the required behaviour. Consider deterministic tool vs embedded capability vs split agent vs orchestration layer.

- Use a function or typed tool when the operation needs neither semantic judgement nor conversation state. Keep a capability in the existing agent if it needs most of that agent's context.
- Split agents only for bounded responsibility, small inputs, independently checkable outputs, and a useful tool, state, or evaluation boundary. Reject relays with no independent criterion or a need for the parent's full context.
- Use a pipeline or dependency graph where sufficient. For non-trivial multi-agent systems, prefer a deterministic state-machine runner when explicit states and transitions are needed. Use an extended state machine for bounded contextual decisions. Justify a dynamic stateful workflow orchestrator only if simpler models are insufficient.

Choose control-flow complexity and runtime durability independently. Establish the need for persistence, scheduling, recovery, or durable retries. Measure the effect of new agents on cost, latency, context size, and failure containment.

## Ownership and enforcement

The runner owns state, transitions, dispatch, permissions, capability allocation, validation, budgets, and terminal conditions. Agents submit evidence and proposals. Validate against current state, authority, schemas, gates, and budgets before committing them. Use structured parsers for stable syntax and a validated LLM or semantic method for meaning. Avoid keyword and regex substitutes for semantic judgement. Model confidence cannot establish correctness.

Define each agent's responsibility, typed handoff, owned state, tools, and failure response. Narrow context and tools. Use explicit caller identity and authenticate across trust boundaries. Discovery grants no authority.

Make workers wait only for needed input, shared mutable state, contention, or an explicit gate. Independent work can proceed before a combined evaluation. Preserve worker accounting and limits without requiring synchronised finish.

Before resumed or scheduled work performs shared effects, establish which agent currently owns that operation. Reuse an active owner, handoff, and existing coordination records. If ownership is unknown, pause that effect and continue independent work. Avoid duplicates.

Logging and tracing do not enforce permissions, constrain behaviour, or control risk by themselves. Keep current state and an append-only event log for audit, replay, or recovery. Short in-process work may use memory and traces.

## Implementation and checks

1. Read `references/agent-boundaries.md` for runtime, A2A transport, or MCP design and review. Do not treat PydanticAI and A2A as competing alternatives. Where both protocols exist, keep separate A2A agent-and-skill and MCP capability allow-lists. Avoid unused policy surfaces.
2. Read `references/framework-selection.md` only for a concrete product decision. Verify version-sensitive details in current official documentation. Prefer typed in-process calls for owned agents. Add networking only for deployment, ownership, language, or interoperability needs. Add retrieval and provider routing only as required.
3. Handle schema rejection, conflicting evidence, unavailable tools, permission denial, cancellation, retries, and partial side effects where applicable. Limit maximum model calls, tool calls, retries, wall-clock time, spend, and external actions. Preserve explicit human checkpoints. Make fallbacks visible, bounded, and tested.
4. Use deterministic stubs and fake clocks for runner transitions, permissions, budgets, and retries. Test real transport and tool boundaries with integration or contract tests and semantic decisions with held-out agent evals. Software tests and model evals cannot substitute for each other.
5. For interrupted or delayed work, define checkpoints, idempotency keys, pending approvals, budget remaining, replay, and recovery tests that prove effects are not duplicated. Capture model and tool calls, handoffs, policy decisions, errors, latency, and cost. Follow data policy for retained prompts and retrieved material.
6. For GPT-6.2 or GPT-6.3 through the OpenAI Responses API, read [conversation history and role boundaries](references/openai-responses-continuity.md) for multi-turn workers, model changes, or independent reviewers.

## Completion material

Use applicable entries in `references/test-and-review-checklists.md` for formal review, test design, or implementation handoff. Check that each component and gate answers a requirement. Report boundaries, trade-offs, evidence, tests and evals needed or run, and unresolved risks. Distinguish proposal, implementation, and validation. Do not invent findings or components. Use `$rb-working-diary` only for authorised durable continuity, never for isolated review or diagnosis.
