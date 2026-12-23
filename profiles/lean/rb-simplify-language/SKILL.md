---
name: "rb-simplify-language"
description: "Manual invocation only. Apply $rb-simplify-language or /rb-simplify-language on explicit request, including the rb-write-skill post-draft review. Never select by topic."
---

# RB Simplify Language

The intended use is agent-facing control text such as tool boundaries, handoffs, permissions, workflows, and evaluation criteria. On explicit request the human may also invoke it for any other supplied text. Preserve the text's natural form. Do not convert ordinary prose into a control protocol unless the human asks. In either case, reduce semantic ambiguity while preserving that text's purpose, genre, voice, rationale, examples, and useful redundancy. This method does not claim ASD-STE100 compliance or use its vocabulary or sentence-length rules.

## Invocation and scope

Apply this skill only through an explicit invocation.

- Codex: `$rb-simplify-language`
- Claude Code: `/rb-simplify-language`
- An explicit request to apply the named skill.

The authorised `$rb-write-skill` post-draft procedure also explicitly invokes this method for its completed draft. Do not select or apply this skill automatically by topic. A mention in a quotation, review, description, or edit of the skill is not an invocation unless the human also asks to apply its method.

Use `$rb-revise-ai-draft` for naturalness in supplied prose, `$rb-write-skill` for writing or restructuring a skill, and `$rb-multi-agent-systems` for orchestration architecture. When also invoked, apply it only to the text within that broader workflow.

## Method

1. From the text or drafting requirements, establish purpose, audience, format, actors, canonical names, intended behaviour, precedence, acceptance, and compatibility. If a missing criterion would materially change behaviour, do not invent it. Flag it and ask if revision is blocked.
2. Track each rule's actor, condition, action, object, observable result, failure response, and precedence in an internal ledger. Preserve negation, scope, quantities, exceptions, permissions, and side effects. Share the ledger only for a requested audit artifact.
3. Use one name for each tool, state, role, object, and action. Keep distinct concepts distinct. Where practical, deterministic structure or syntax belongs in a schema, parser, enum, table, or exact field definition. A semantic judgement needs a bounded natural-language criterion, examples, and a failure or escalation path. Prefer typed handoffs and results for stable fields, with prose for meaning.
4. Give each testable rule its own clause and put the condition before the action. Name the actor when several could act. Use commands for the current agent. Use exact terms, define thresholds that affect decisions, and state positive duties and necessary prohibitions. Set precedence and responses to missing input, invalid results, unavailable tools, and denied actions.
5. Preserve existing modal definitions. By default, `MUST` sets a requirement, `MUST NOT` a prohibition, `SHOULD` a default needing a reason to override, and `MAY` permission. Label rules, rationale, and examples if confusion is possible. Compare against the ledger and [final semantic checks](references/simplified-language-patterns.md#final-semantic-checks). Confirm rules remain distinct from rationale and examples, including who acts, when, what follows, which rule wins, and how failure or denial is handled.

Vague terms are review signals, not banned words. Use observable criteria where the source provides them and flag consequential ambiguity elsewhere. Lint may suggest candidates. Keyword lists, regexes, fuzzy scores, and invented thresholds cannot establish meaning. Do not impose a fixed sentence-length limit. Do not force natural user dialogue or teaching prose into formal rules.

## Output

For revision, give the revised text first, then material ambiguities, assumptions, or compatibility effects. For audit only, prioritise findings and give the text, competing meanings, consequence, and replacement or decision needed. For file edits, preserve structure where practical and edit only the authorised text. Leave surrounding explanatory or user-facing prose intact.
