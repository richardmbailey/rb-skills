---
name: "rb-simplify-language"
description: "Manual invocation only. Apply $rb-simplify-language or /rb-simplify-language on explicit request, including the rb-write-skill post-draft review. Never select by topic."
---

# RB Simplify Language

Use this method primarily to make agent-facing control text easier to interpret and audit. When the human explicitly invokes it for other text, reduce semantic ambiguity while preserving that text's purpose, genre, voice, rationale, examples, and useful redundancy.

This is an LLM-specific controlled-language method inspired by simplified technical writing. It does not claim ASD-STE100 compliance and does not apply that standard's vocabulary or sentence-length rules.

## Invocation

Apply this skill only through an explicit invocation. Valid invocations include:

- Codex: `$rb-simplify-language`;
- Claude Code: `/rb-simplify-language`;
- an explicit natural-language request to apply the `rb-simplify-language` skill.

The authorised `$rb-write-skill` post-draft procedure also explicitly invokes this method for its completed draft. That scoped call does not enable automatic selection for other control-text work.

Do not select or apply this skill automatically because a task concerns prompts, system instructions, tools, workflows, handoffs, or evaluation criteria. A mention that quotes, documents, reviews, or modifies the skill itself is not an invocation unless the human also asks to apply its method.

## Scope

The intended use is agent-facing control text such as tool boundaries, handoffs, workflows, permissions and evaluation criteria. On explicit request the human may also invoke it for any other supplied text. Preserve the text's natural form. Do not convert ordinary prose into a control protocol unless the human asks.

If the request is specifically to make supplied prose sound more natural or less AI-generated, use `$rb-revise-ai-draft` as the primary workflow. Use `$rb-write-skill` as the primary workflow when creating or restructuring a complete reusable skill. Use `$rb-multi-agent-systems` as the primary workflow when the unresolved work concerns orchestration architecture. If the human also invokes `$rb-simplify-language`, apply it only to the text within that broader workflow.

## Required inputs

Use the source text or sufficient drafting requirements. Recover the actor, intended behaviour, canonical names, precedence, acceptance conditions, format and compatibility requirements from the supplied context. If a missing criterion would materially change behaviour, do not invent it. Flag it and ask if it blocks a faithful revision.

## Method

1. Identify the supplied text's purpose, audience, and format. For agent-facing control text, separate operative rules from user-facing explanation. For other text, preserve its natural form unless the human requests a controlled format.
2. Build an intent ledger. For each required behaviour, identify the actor, condition, action, object, observable result, failure response, and precedence. Preserve negation, scope, quantities, exceptions, permissions, and side effects. Keep the ledger internal unless an audit artifact is requested; simple wording edits do not need a published protocol table.
3. Establish canonical terms. Use one name for each tool, state, role, object, and action. Do not collapse distinct concepts merely because their names are similar.
4. Classify each requirement:
   - deterministic structure or syntax belongs in a schema, parser, enum, table, or exact field definition where practical;
   - semantic judgement needs a bounded natural-language criterion, examples, and an explicit failure or escalation path;
   - explanatory material belongs in rationale or examples, separate from the operative rule.
5. Rewrite the operative rules:
   - give each independently testable instruction its own clause or list item;
   - put the condition before the action: `If <observable condition>, <actor> does <action>.`;
   - name the actor when more than one actor could act;
   - use direct imperatives when the current agent is the only possible actor;
   - use exact canonical names for tools, fields, states, and artifacts;
   - define temporal, quantitative, or qualitative thresholds when they affect a decision;
   - state required behaviour positively and add explicit prohibitions where they protect a real boundary;
   - state what happens when input is missing, validation fails, a tool is unavailable, or an action is denied;
   - express precedence when rules can conflict.
6. Use modal terms consistently. Treat `MUST` and `MUST NOT` as hard requirements, `SHOULD` as a default that needs a stated reason to override, and `MAY` as permission. If the artifact already defines different meanings, preserve its definitions.
7. Separate operative rules from supporting material with labels such as `Rule`, `Rationale`, and `Example` when a reader could otherwise confuse explanation with requirements.
8. Prefer a typed handoff or result schema when components exchange stable fields. Keep prose for meanings that cannot be represented faithfully as syntax alone.
9. Compare the revision against the intent ledger using the [final semantic checks](references/simplified-language-patterns.md#final-semantic-checks). Verify that rules remain distinct from rationale and examples. Check that a reader can identify the actor, condition, action, result, precedence and response to failure or denial.

## Ambiguity rules

Vague terms such as `appropriate` and `recent` are review signals, not banned words. Keep defined meanings. Substitute an observable criterion when the source provides one. Otherwise flag ambiguity that changes behaviour. A linter can suggest candidates, but keyword lists, regexes, fuzzy scores and invented thresholds cannot decide meaning.

Do not impose a fixed sentence-length limit. Keep useful examples, rationale and repetition. Preserve the difference between preferences, permissions and requirements. Do not force natural user dialogue or teaching prose into formal rules.

## Output

For a drafting or revision request, return the revised control text first. Then report only material unresolved ambiguities, assumptions, or compatibility effects.

For an audit-only request, report findings in priority order. For each finding, identify:

- the ambiguous or conflicting text;
- the competing interpretations;
- the behavioural consequence;
- a proposed replacement when the source contains enough information;
- the decision needed when it does not.

For a file-editing request, preserve the existing structure where practical and change only the authorised control surface. Do not silently rewrite surrounding explanatory or user-facing prose.

Direct invocation is `$rb-simplify-language` in Codex and `/rb-simplify-language` in Claude Code.
