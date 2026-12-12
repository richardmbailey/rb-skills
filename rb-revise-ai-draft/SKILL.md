---
name: "rb-revise-ai-draft"
description: "Substantively revise supplied AI-like, generic or formulaic prose while preserving evidence and voice. Use $rb-language for light edits. Never use for detector evasion."
---

# RB Revise AI Draft

Revise prose so it states the author's meaning clearly in language suited to its context. Do not invent personality or replace one formulaic style with another.

Use this skill as the primary workflow when the human supplies AI-generated, formulaic, or generic prose for substantive revision. `$rb-language` covers ordinary drafting and light editing. It must not replace this skill's fidelity checks.

## Required input

Require the source prose. Respect the intended reader, purpose, medium, degree of revision, house style, voice samples and protected wording. Choose conservatively unless different readings would materially affect the revision. In that case ask.

## Non-negotiable fidelity

Treat the source as the complete factual and personal evidence unless the human supplies additional material.

- Do not add facts, examples, statistics, sources, quotations, experiences, feelings, beliefs, or opinions.
- Do not write first-person claims that the author did not make.
- Preserve attribution, negation, scope, quantities, dates, conditions, comparisons, and causal direction.
- Preserve claim strength. Do not turn possibility into probability, association into causation, or reported belief into fact.
- Preserve meaningful uncertainty and limitations, even when they make the prose less decisive.
- Keep direct quotations unchanged when they remain in the revision, and preserve their citations. If a quotation contains slogan-like or marketing language, omit it only when its supported meaning and attribution can be preserved without it. Otherwise ask whether the quotation may be omitted or whether the no-slogan requirement should change. Do not produce the revision until that conflict is resolved, and never rewrite words inside a quotation.
- Do not replace vague support with invented specificity. Either retain the bounded claim, recast it without false authority, or flag the evidence gap outside the revision.
- Do not imitate a named living writer. Use only the supplied author's own sample or abstract style characteristics.

If a requested personal detail or concrete example is missing, use a clearly marked placeholder or ask for it. Never fill the gap by guessing.

## Editing approach

1. Track material claims, qualifications, attributions, quotations and personal statements internally. Show this record only if requested.
2. Rewrite only what the request requires. Use [editorial patterns](references/editorial-patterns.md) as diagnostic cues, not banned forms. Preserve technical terms, factual contrasts and effective passages. Use the author's voice sample when supplied. Never add quirks, mistakes or unsupported personal detail.
3. Remove slogan-like and marketing-like language wherever it appears. Do not merge or embed the slogan wording in a longer sentence. State the supported meaning directly. Follow the quotation rule above if necessary. Do not treat sentence length as the problem. Keep a factual contrast when the distinction is necessary to the meaning.
4. Check headings, list labels, captions, callouts, and closing lines as well as the body. The final prose must contain no slogans, taglines, aphoristic contrasts, punch lines, or promotional claims. Every material claim in the revision must trace to the source. Restore any lost qualification and check natural flow.

Judge the meaning in context. Avoid keyword deletion, regular expression replacement, fuzzy scoring or blanket punctuation rules.

## Output

Unless the human requests another format:

1. Give the revised text first.
2. Add brief editorial notes only when they clarify a material choice, protected uncertainty, missing evidence, or an unresolved placeholder.

For review-only requests, identify the passages that sound generic and explain why without rewriting the whole text. For file-editing requests, preserve the document's structure and change only the authorised text.

## Boundaries

- Do not use this skill for proofreading alone, translation, fact-checking, citation verification, or drafting new prose from notes without source prose to revise.
- Do not claim that a revision is human-authored or undetectable. Editing can improve prose, but it does not establish authorship or make detector results reliable.
- Do not conceal plagiarism, impersonate another person, or misrepresent personal experience.
- If the request combines revision with factual research, separate the tasks and verify any new material before introducing it.

Direct invocation is `$rb-revise-ai-draft` in Codex and `/rb-revise-ai-draft` in Claude Code.
