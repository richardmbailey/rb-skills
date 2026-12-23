---
name: rb-delegate
description: Use for substantial Codex tasks when bounded, independently verifiable subtasks can be delegated to cheaper sub-agents without transferring final integration or completion judgement. Do not use for simple tasks, tightly coupled work, or multi-agent system design.
---

# RB Delegate

This Codex-only skill supplements the skill that owns the task. Respect platform and safety constraints, user instructions and the task workflow before these defaults.

## Selection boundary

Delegate only bounded work with a small briefing, independent checks and worthwhile savings or parallel progress after review and rework. Honour solo requests. Prefer deterministic tools when sufficient. Keep simple, tightly coupled or context-heavy work local. For multi-agent product architecture, use `$rb-multi-agent-systems`.

An explicit `$rb-delegate` request calls for an assessment. If nothing qualifies, explain and proceed directly. The parent owns scope, cross-cutting decisions, approvals, user choices, external writes, destructive actions, synthesis and integration.

## Choose the execution path

Check host model, reasoning effort and history options. Honour the user’s model choice. Otherwise use

- `gpt-6.2-sol` with `reasoning_effort: medium` for routine work with clear checks.
- `gpt-6.2-astra` with `reasoning_effort: medium` for independently verifiable difficult reasoning or design.

Before changing the difficult-work default, evaluate `gpt-6.3-astra` at medium against the Astra default on representative matched tasks. Keep the packet, tools and acceptance checks fixed. Compare Sol on routine tasks.

If a default is unavailable, use a permitted, affordable alternative only when delegation still helps. Otherwise work locally. Keep tasks requiring an unavailable user-selected model pending and continue independent authorised work. Ask before substituting another model. Disclose material fallbacks.

## Dispatch

Use `fork_turns: "none"` with model or effort overrides. Use `fork_turns: "all"` only when sharing full parent history and inheriting settings is appropriate. Omit both overrides on a full-history fork.

Specify objective, inputs, allowed files, scope, constraints, deliverable, acceptance checks and how to report uncertainty or blockers. Tell workers not to create further sub-agents without explicit parent authority. Respect capacity, separate write scopes and duplicate work only for a justified comparison or high-consequence independent review.

## Review and escalation

Inspect artifacts, diffs, evidence, calculations and assumptions. Verify claims and correct or reject unsupported work. Retry once for a missing bounded fact with a corrected briefing. Escalate difficult reasoning beyond Sol to Astra with fresh context when permitted. Escalation never expands budget, permissions or scope. Keep unresolved authority, evidence and broad decisions with the parent.

## Completion

The parent may mark the task complete only after integrating accepted work and verifying the user’s request. Deliver a self-contained result. Mention delegation only on request or for material cost, uncertainty, fallback or verification gaps.

Record actual model, effort, first acceptance, corrections, usage, time, parent review effort and billed cost. Mark missing measurements unknown. Do not claim a saving merely because a smaller model was used.
