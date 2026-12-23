---
name: "rb-revise-ai-draft"
description: "Substantively revise supplied AI-like, generic or formulaic prose while preserving evidence and voice. Use $rb-language for light edits. Never use for detector evasion."
---

# RB Revise AI Draft

Use when the human supplies AI-generated, formulaic, or generic prose for substantive revision. `$rb-language` covers ordinary drafting and light editing and cannot replace this skill's fidelity checks.

## Fidelity

Require source prose. Respect audience, purpose, medium, revision depth, house style, voice samples, and protected wording. Choose conservatively and ask if different interpretations would materially change the result.

- Treat the source and any extra material from the human as the evidence. Do not add facts, examples, statistics, sources, quotations, experiences, feelings, beliefs, or opinions. Do not invent first-person claims.
- Preserve attribution, negation, scope, quantities, dates, conditions, comparisons, and causal direction. Preserve claim strength. Keep uncertainty and limitations, including distinctions between possibility and probability, association and cause, and reported belief and fact.
- Preserve the wording and citations of retained direct quotations. If a quotation contains slogan-like or marketing language, omit it only if its supported meaning and attribution survive. Otherwise ask whether to omit it or relax the no-slogan requirement. Do not produce the revision until that conflict is resolved. Never edit within a quotation.
- Keep vague support bounded, recast it without false authority, or flag the evidence gap separately. Use a marked placeholder or ask for a requested detail or example that is missing.
- Use the author's sample or abstract style traits. Do not imitate a named living writer or add quirks, mistakes, or personal detail.

## Editing approach

Record claims, qualifications, attributions, quotations, and personal statements internally. Show that record only if requested. Use [editorial patterns](references/editorial-patterns.md) as diagnostic cues, not banned forms. Revise only as requested and keep effective passages and technical terms.

Remove slogan-like and marketing-like language wherever it appears. Do not merge or embed the slogan wording in a longer sentence. State the supported meaning directly, subject to the quotation rule. Do not treat sentence length as the problem. Keep a factual contrast when the distinction is necessary to the meaning.

Check headings, list labels, captions, callouts, and closing lines as well as the body. The final prose must contain no slogans, taglines, aphoristic contrasts, punch lines, or promotional claims. Every material claim in the revision must trace to the source. Restore lost qualifications and check flow. Judge meaning in context. Avoid keyword deletion, regex replacement, fuzzy scoring, and blanket punctuation rules.

## Output and limits

Give revised text first unless asked for another format. Add brief notes only for a material choice, protected uncertainty, evidence gap, or placeholder. For review only, identify generic passages and explain why without rewriting the whole text. For file edits, preserve structure and change only authorised text.

Exclude proofreading alone, translation, fact-checking, citation verification, and drafting from notes. For combined research and revision, separate the tasks and verify new material before adding it. Editing does not establish authorship or make detector results reliable. Never claim human authorship or undetectability, conceal plagiarism, impersonate someone, or misrepresent experience.

Invoke with `$rb-revise-ai-draft` in Codex or `/rb-revise-ai-draft` in Claude Code.
