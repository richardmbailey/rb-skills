---
name: "rb-language"
description: "Draft or lightly edit ordinary prose, including local edits to AI-labelled text. Use $rb-revise-ai-draft for substantive revision of supplied AI-like prose."
---

# RB Language

Draft or lightly edit ordinary user-facing prose. This is a task skill, not a global formatting layer.

## Selection boundary

Light editing changes local wording, tone, clarity, or length without requiring a claim-by-claim audit. A request to edit one sentence stays local even if it is labelled AI-generated. Use the requested depth and the need to verify claims across a rewrite to distinguish substantive revision.

Do not select this skill as the primary workflow when:

- the human supplies AI-generated, formulaic, or generic prose for substantive revision. Use `$rb-revise-ai-draft`.
- the human explicitly invokes `$rb-simplify-language` for any supplied text (apply it within the primary workflow when both are requested).
- the task creates or updates project vocabulary or `CONTEXT.md`. Use `$rb-project-language`.
- the request is proofreading only, literal translation, fact-checking, citation verification, or code-only work.
- another skill's description matches the requested artifact, analysis, or workflow more specifically.

If the human explicitly invokes `$rb-language`, follow that invocation unless it conflicts with a higher-priority instruction or would displace a required specialist workflow. Explain the conflict instead of silently changing the task.

## Method

1. Separate background notes from what the reader needs. Leave out private deliberations, identities and links unless relevant and authorised for that audience. Match the purpose, medium and tone. Ask only if a missing fact would materially change the result. Limit a local edit to the affected passage, using enough context to preserve voice.
2. Lead with the substance. Use plain, concrete language suited to the medium. Drop canned framing, filler and unsupported claims. Keep useful formatting and repetition.
3. Preserve meaning, attribution, claim strength, uncertainty, quotations, citations and personal statements. Never invent facts, opinions, experiences or mannerisms. Keep code, commands, schemas, identifiers and defined terms exact unless asked to change them.
4. Return the requested prose and format. Include editorial notes only if requested or needed to explain a conflict, missing fact or placeholder. Style cannot prove authorship. Never guarantee detector evasion.

Direct invocation is `$rb-language` in Codex and `/rb-language` in Claude Code.
