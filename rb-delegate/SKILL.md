---
name: rb-delegate
description: Use for substantial Codex tasks when bounded, independently verifiable subtasks can be delegated to cheaper sub-agents without transferring final integration or completion judgement. Do not use for simple tasks, tightly coupled work, or multi-agent system design.
---

# RB Delegate

This Codex-only skill supplements the skill that owns the task. Respect platform, safety and permission constraints, then the user's instructions, then the task workflow before applying these defaults.

## Selection boundary

Delegate only when the parent can define a narrow objective, give a small set of inputs and verify the result independently. Weigh the expected savings or useful parallel progress against briefing, waiting, review and rework. Do not claim a saving merely because a smaller model was used.

Keep simple, tightly coupled or context-heavy work with the parent. Respect requests to work alone. For design, review or debugging of a multi-agent product, use `$rb-multi-agent-systems`. An explicit `$rb-delegate` request calls for an assessment. If no work qualifies, explain why and proceed directly.

The parent owns scope, user decisions, cross-cutting trade-offs, external writes, destructive operations, approvals, final synthesis, integration and completion judgement.

## Choose the execution path

Before delegating, prefer deterministic code or a direct tool call when stable inputs and outputs make model judgement unnecessary.

Check the model, reasoning effort and history options exposed by the current host before dispatch. Honour the user's model choice. When the user leaves the choice to you, select a starting model for the work.

- Use `gpt-6.2-sol` with `reasoning_effort: medium` for a bounded task with clear acceptance checks, such as adding an isolated regression fixture or checking examples against a documented interface.
- Use `gpt-6.2-astra` with `reasoning_effort: medium` for a difficult independent proof, design judgement or cross-component diagnosis that the parent can verify.

For difficult work, evaluate `gpt-6.3-astra` at medium against the Astra default on matched independent tasks before changing the default. Keep the packet, tools and acceptance checks fixed. Compare Sol on routine tasks. Prefer a supported setting with better results in representative project trials.

If a default is unavailable, use an alternative only when it is permitted, its cost fits the task, and the work still benefits from delegation. Otherwise keep the work with the parent. If the user requires an unavailable model, keep that subtask pending and continue independent authorised work. Ask before substituting another model. Report any fallback that materially affects confidence, cost or completion.

## Dispatch

Give each worker a self-contained packet with its objective, allowed files or sources, essential context, constraints, deliverable, acceptance checks and what to report if blocked or uncertain. Tell workers not to create further sub-agents unless the parent explicitly authorises it.

Use `fork_turns: "none"` and send the task packet when selecting a model or reasoning effort. Codex also accepts `fork_turns: "all"`, which inherits the parent's model and effort. Omit both overrides on a full-history fork. Use it only when sharing the full history is appropriate and necessary. For a few relevant turns, include the needed facts in the packet.

Respect host limits. Assign non-overlapping write scopes. Continue independent work while waiting. Duplicate tasks only for a justified comparison or when the consequences of error warrant independent checks.

## Review and escalation

Inspect each result against the packet. Check the underlying files, diff, calculations or sources and any assumptions beyond the worker's view. Run or review relevant deterministic checks. Reject or correct unsupported, conflicting or out-of-scope results.

If a bounded fact was missing, correct the packet and retry once. For difficult independent reasoning beyond Sol, give Astra a fresh packet if permitted. Return unresolved evidence, authority or broad context decisions to the parent. Escalation never expands scope or permissions.

## Completion

The parent may mark the task complete only after it has integrated the accepted sub-agent work and verified the overall result against the user's request. The final response must remain self-contained. Mention delegation details only when the user asks, or when model fallback, omitted verification, cost, or uncertainty materially affects the result.

Record the model and effort actually used, whether the parent accepted the first result, and any corrections. Include available token use, elapsed time, parent review effort and billed cost. Leave unobserved quantities unknown. Use matched tasks when comparing routes.
