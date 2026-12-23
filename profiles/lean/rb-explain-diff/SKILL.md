---
name: "rb-explain-diff"
description: "Use for an interactive HTML lesson on a diff, commit, branch comparison or pull request. For defects, use $rb-review-pr-or-diff."
---

# RB Explain Diff

Use this workflow when the user asks for a standalone interactive lesson. Answer quick questions about a changed line without requiring HTML or a quiz.

## Inspect the change

1. Read `AGENTS.md`, `CONTEXT.md`, and relevant README files. Resolve the attached diff, pull request, commit, range, branch comparison, staged changes, or working-tree changes. If the target is unspecified, use unambiguous conversation context or inspect staged and unstaged changes. Ask only if plausible scopes materially differ.
2. Inspect the whole change, including renames, deletions, generated files, tests, configuration, and migrations. Find user-facing or public entry points and follow control, data, callers, callees, state, schemas, interfaces, and tests. Read relevant documentation and history. Trace a real before-and-after example when possible.
3. Record repository, baseline, head, commit or pull request identifier, inspection date, and scope assumptions in the page. Distinguish verified behaviour from inferred intent, including when history conflicts with the diff. Disclose irrelevant generated or vendored churn omitted from the account. Redact credentials, tokens, personal data, and other secrets.
4. Ask for a local branch, commit range, or diff if the remote change is inaccessible. For a large change, use a few themes and say what was summarised. Keep the change read-only. Write only the explainer under `explanations/`.

## Teach the change

Assume a reader new to the code. Make beginner material easy to skip. Explain each practical idea in plain language before giving the exact implementation, paths, and symbols. Use these sections in order.

- **Background.** Start with a labelled beginner subsection with `id="background-beginner"` for the larger system, user problem, and key terms. Follow with `id="background-change"` for the relevant components and existing flow. Use example data in the diagram that locates the change.
- **Intuition.** Give the smallest useful model. Use toy data to show before, transformation, and after. Call out important invariants, trade-offs, and edge cases. Reuse visual forms such as a system flow or simplified interface state.
- **Code.** Group by responsibility, behaviour, or data flow. Explain how the groups fit and why that order helps. Use short before-and-after excerpts. Tie tests and configuration to the behaviour they protect.
- **Quiz.** Use exactly five medium-difficulty multiple-choice questions about the substance. Give each at least two plausible options and exactly one correct answer. Hide the answer until selection. Show whether the selection is correct and explain why, including for incorrect choices. Support the keyboard.

## Save and verify

Create `<repository-root>/explanations/YYYY-MM-DD-explanation-<short-slug>.html` using the current local date and a stable slug from the target or behaviour. Add a short suffix rather than overwriting an unrelated explanation.

Use [the explanation HTML starter](assets/explanation.html). Replace all bracketed prompts with grounded content. Preserve the ordered sections, contents links, both background subsections, at least two labelled HTML diagrams, a callout, and escaped excerpts in whitespace-preserving code blocks. Keep the page responsive and self-contained. Escape text and attributes. Preserve native quiz buttons, per-option answer and feedback data, live feedback for each question, visible keyboard focus, and reduced-motion styling. Use no network resources or build steps.

```bash
python3 <skill-directory>/scripts/validate_explanation_html.py <repository-root>/explanations/YYYY-MM-DD-explanation-<short-slug>.html
```

Fix every validator error and rerun. Use `--allow-historical-date` only to recheck an older file. A failed validation blocks completion.

If browser control is available, check desktop and phone widths, all contents links, and all questions. Try an incorrect answer and a keyboard choice. Verify focus, state, feedback, unmarked initial answers, local offline operation, legible diagrams, wrapping with preserved code newlines, and absence of overflow. Recheck a representative claim and excerpt against the source. If browser inspection is unavailable, report the gap and complete deterministic validation.

Report the target, file link, validator result, browser checks, and material assumptions, omissions, or uncertainty.
