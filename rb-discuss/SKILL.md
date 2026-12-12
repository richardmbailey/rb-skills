---
name: "rb-discuss"
description: "Interview the user about project goals, outcomes, scope, priorities, or consequential requirements that need their judgement. Use for initial discovery or later decisions; not routine clarification, technical investigation, or resuming agreed work."
---

# RB Discuss

## Purpose

Help the user decide what a project or change should achieve. Use a focused interview to clarify intended outcomes, explore trade-offs, and agree the decisions needed for the next action.

## Selection boundary

Use this when the user requests an interview or exploratory discussion, or when a consequential choice needs their judgement and is not already settled or delegated. Examples include intended users, success criteria, scope, acceptable failure behaviour, and scientific comparisons.

Do not use it merely because a change is substantial. A new session, unfinished task, unfamiliar code, or technical uncertainty is not an interview trigger. Investigate recoverable facts and make ordinary implementation choices within existing authority. Handle a routine clarification in the current workflow.

This skill guides a conversation with the user. Do not simulate their answers or use it as an internal reasoning checklist. If reading the context resolves the apparent question, continue the authorised work without an interview.

## Procedure

1. Read the request and relevant existing decisions, handoff, `CONTEXT.md`, docs, or tests. Missing context files do not require creating them. Preserve settled decisions unless the user changes them or new evidence undermines their assumptions; explain the reason before reopening one.
2. Identify the next decision that needs the user's judgement. For initial discovery, establish the intended outcome and who benefits before exploring solutions. Separate user decisions from investigations the agent can perform and risks that do not block the next action.
3. Ask one targeted question at a time when answers depend on each other. Bundle independent missing decisions when that reduces delay. Explain why the answer matters. Explore only what is needed for the next action; do not work through an exhaustive questionnaire.
4. Prefer the host's native question tool when available and permitted for this question. Follow its schema and mode restrictions. If meaningful alternatives exist, offer a small set of distinct options with brief trade-offs. Make them clickable when supported and preserve a custom-answer option. Recommend an option only when known goals and evidence support it, and explain why. Use a free-text answer box for an open question when you cannot yet frame meaningful alternatives. If the tool cannot be used, ask in text with the applicable options and recommendation. Do not invent choices or buttons, or change modes to obtain them.
5. Put the necessary explanation before opening the question. Wait for the answer before doing dependent work. If the native tool returns while the question is pending, keep the turn open without repeating or replacing the question or sending a final response. An acknowledgement that the question was displayed is not a user answer. Continue independent authorised work, then use the host's supported wait mechanism in short intervals. Follow host limits and do not busy-poll or treat a wait timeout as an answer. If the host cannot keep the question pending, explain the limit and ask in text.
6. A recommendation, preselected option, unanswered question, or elapsed time is not agreement. Resume dependent work only when the user answers (including a custom choice), delegates the decision, or explicitly accepts the risk. Honour cancellation or redirection without reopening the unanswered question. Ask a follow-up only when a consequential decision remains unresolved.
7. Use specialist guidance only for the decision at hand. For multi-LLM-agent design, use `$rb-multi-agent-systems`. For text processing, clarify whether success depends on syntax or meaning and what errors are acceptable; leave technical method choices to implementation unless they are user constraints.
8. Summarise the agreed decisions, accepted risks, and any remaining user choices separately from agent investigations. For substantial discovery, preserve these through `$rb-working-diary`. Stop the interview once the next action is clear. Continue work already authorised; a skill change alone does not require confirmation. Use `$rb-create-prd` or `$rb-create-implementation-plan` only when that deliverable is part of the authorised task.

Behavioural cases for selection, handoffs, and question delivery are in `evals/eval-plan.json`.
