---
name: "rb-discuss"
description: "Interview the user about project goals, outcomes, scope, priorities, or consequential requirements that need their judgement. Use for initial discovery or later decisions; not routine clarification, technical investigation, or resuming agreed work."
---

# RB Discuss

## Purpose

This skill guides a conversation with the user. Do not simulate their answers or use the interview as an internal checklist.

## Selection boundary

Interview on request or when a consequential choice needs user judgement and is not already settled or delegated. Read the request, decisions, handoff, `CONTEXT.md`, docs or tests as relevant. No new context file is required. If context resolves the question, continue authorised work. Size, a new session, unfinished work or technical uncertainty alone do not warrant an interview. Investigate facts, make delegated choices and handle routine clarification in the owning workflow.

## Procedure

1. Establish the desired outcome and beneficiaries before exploring solutions. Focus on choices affecting the next action, such as scope, success, acceptable failure or scientific comparisons. Reopen settled decisions only for a user change or evidence that undermines their assumptions. Explain why.
2. Ask one targeted question at a time for dependent decisions. Bundle independent decisions when useful. Put the necessary explanation before opening the question.
3. Prefer the host's native question tool when available and permitted for this question. Respect its schema and mode. Offer meaningful, distinct options with brief trade-offs. Make them clickable when supported and preserve a custom-answer option. Recommend an option only when known goals and evidence support it, and give the reason. Use a free-text answer box for open questions. If the tool is unavailable, ask in text with the applicable options and recommendation. Do not invent controls or choices, or change modes to obtain them.
4. Wait for the answer before doing dependent work. While the native question is pending, keep the turn open without repeating or replacing the question or sending a final response. An acknowledgement that the question was displayed is not a user answer. Continue independent authorised work and wait in short supported intervals within host limits. Respect pending questions and do not busy-poll or treat a wait timeout as an answer. If the host cannot keep the question pending, explain and ask in text.
5. A recommendation, preselected option, unanswered question or elapsed time is not agreement. Resume dependent work only after an answer (including a custom choice), delegation or explicit risk acceptance. Honour cancellation or redirection without reopening the unanswered question. Follow up only on unresolved consequential choices.
6. Use `$rb-multi-agent-systems` for multi-LLM-agent design. For text processing, distinguish syntax from meaning and ask which errors are acceptable. Leave method choices to implementation unless the user constrains them.
7. Summarise agreements, accepted risks and pending choices separately from agent investigations. Preserve substantial discovery through `$rb-working-diary`. Stop interviewing when the next action is clear and continue authorised work. Use `$rb-create-prd` or `$rb-create-implementation-plan` only for an authorised deliverable.

See `evals/eval-plan.json` for selection, handoff and question-delivery cases.
