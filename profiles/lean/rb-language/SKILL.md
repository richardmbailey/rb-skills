---
name: "rb-language"
description: "Draft or lightly edit ordinary prose, including local edits to AI-labelled text. Use $rb-revise-ai-draft for substantive revision of supplied AI-like prose."
---

# RB Language

Draft or lightly edit ordinary prose. This is a task skill, not a global formatting layer.

## Selection boundary

Light editing changes local wording, tone, clarity, or length without requiring a claim-by-claim audit. A request to edit one sentence stays local even if it is labelled AI-generated.

Choose the primary workflow by revision depth and the need to verify claims.

- Change workflows when the human supplies AI-generated, formulaic, or generic prose for substantive revision. Use `$rb-revise-ai-draft`.
- If the human explicitly invokes `$rb-simplify-language` for any supplied text, apply it. If both skills are requested, apply it within the primary workflow.
- Change workflows when the task creates or updates project vocabulary or `CONTEXT.md`. Use `$rb-project-language`.
- If another skill's description matches the requested artifact, analysis, or workflow more specifically, use it.

Exclude proofreading alone, literal translation, fact-checking, citation verification, and code-only work. Honour explicit invocation unless a higher-priority instruction or required specialist workflow takes precedence. Explain the conflict.

## Method

1. Separate background notes from what the reader needs. Include private deliberations, identities, or links only when relevant and authorised. Match the purpose, medium, and voice. Ask only if a missing fact would change the result materially. Keep local edits local.
2. Lead with concrete substance. Cut filler and unsupported claims. Keep useful formatting and repetition.
3. Preserve meaning, attribution, claim strength, uncertainty, quotations, citations, and personal statements. Never invent facts, opinions, experiences, or mannerisms. Keep code, commands, schemas, identifiers, and defined terms exact unless asked to change them.
4. Return the requested prose and format. Add notes only on request or to explain a conflict, missing fact, or placeholder. Style cannot prove authorship. Never guarantee detector evasion.

Invoke with `$rb-language` in Codex or `/rb-language` in Claude Code.
