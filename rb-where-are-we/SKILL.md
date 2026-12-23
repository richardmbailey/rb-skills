---
name: "rb-where-are-we"
description: "Use when the user wants a deep, evidence-backed HTML state-of-play report covering project goals, current phase, progress, code health, risks, recent changes, and next steps. Do not use merely to resume work or create a handoff."
---

# RB Where Are We

Create a professional state-of-play report that starts with the one-minute answer and becomes progressively more detailed. Explain the practical meaning first, then provide precise technical evidence.

Use this workflow for the requested deep HTML report. A brief progress question does not require this artifact. Preserve the report structure below, but keep sections short when evidence is sparse; an explicit unknown is better than generic analysis added to fill space.

## Scope and boundaries

- Default to the repository in the current working directory. Confirm the path only when the target is genuinely ambiguous.
- Treat the project as read-only. Create only the HTML report under `reports/status/`; do not edit product code, plans, diaries, issue state, or other status sources.
- Report the whole project unless the user names a particular implementation plan, phase, workstream, or release.
- This is deeper than `$rb-continue-project`: it assesses goals, progress, health, readiness, risks, and recent changes rather than only preparing to resume work.
- Summarize recent changes here. Recommend `$rb-explain-diff` when a particular change needs a full teaching-oriented walkthrough.
- Identify architecture only as far as needed to understand status. Recommend `$rb-explain-codebase` or `$rb-architecture-review` for a dedicated deep analysis.

## Gather evidence

Use each source for the kind of truth it can support:

1. Read repository instructions first: `AGENTS.md`, `CONTEXT.md`, tool-specific instructions, and relevant README files.
2. Establish intended direction from PRDs, roadmaps, architecture decisions, implementation plans, phase files, issue descriptions, and release criteria.
3. Establish continuity from existing working-diary entries, handoffs, decisions, investigations, and open questions. Read these when discoverable, but do not create or update them during this reporting workflow unless the user separately asks.
4. Establish current repository state from the active branch, `git status --short`, recent commits, relevant diffs, file structure, and active plan/checklist files.
5. Establish code health from current tests, builds, linters, type checks, benchmark or evaluation artifacts, coverage reports, CI results, runtime logs, and deployment evidence when available.
6. Consult external issue trackers, pull requests, dashboards, or project systems only when the user names them, repository instructions identify them as authoritative, or they are already in scope.

Do not read the entire repository indiscriminately. Follow project indexes, plans, entry points, test configuration, and recent changes to select relevant evidence.

## Keep claims honest

Label important claims with one of four evidence states:

- `verified`: observed or checked in this run;
- `documented`: stated by a project source, with its date or revision when available;
- `inferred`: a reasoned conclusion from evidence, clearly separated from fact;
- `unknown`: evidence is absent, stale, contradictory, or inaccessible.

Use live repository state for current truth, but use goal and plan documents for intended direction. When sources conflict, show the disagreement and explain which source is more current or authoritative.

Never invent completion percentages, performance numbers, deadlines, or confidence. Use numeric progress only when a real denominator exists, such as a phase checklist or explicit acceptance-criteria set, and show how the number was calculated.

Do not present old test or benchmark results as current. Give the result, source, and date, or label it unknown. Distinguish "not run", "not found", and "failed".

## Run proportionate checks

1. Discover the repository's documented test and validation commands before running anything.
2. Run safe, already-configured, reasonably quick checks when they materially improve the report's freshness. Reuse current results for the same code and environment; do not repeat checks merely to populate every health category.
3. Do not install dependencies, start services, alter data, run migrations, access production, or launch expensive or long-running suites and benchmarks without approval.
4. If a useful check is unavailable or disproportionate, report the limitation rather than substituting an improvised result.
5. Record every command run in the evidence appendix. Keep each check’s purpose, time, outcome and limitations. Give exact commands when authorised for the audience. Otherwise describe the check without private arguments or paths.

## Build the report

Cite only sources the audience may see. Where a source is private, use a shareable reference or state the limitation. Omit internal debate and unauthorised names and links. Preserve material risks and uncertainty.

Follow the starter's nine top-level sections in order. Choose evidence that explains the current position. Keep sections short when evidence is sparse.

1. **Executive summary** (`executive-summary`). Give the one-minute answer covering the goal, phase, overall health, biggest risk and recommended next move.
2. **Goals and roadmap** (`goals-roadmap`). Explain the destination, intended users, milestones and completed work. Show a visible "you are here" marker.
3. **Code health** (`health`). Assess all six dimensions named in the starter. Give each a visible `strong`, `mixed`, `at-risk`, or `unknown` judgment, a plain-language rationale and evidence.
4. **Current phase** (`current-phase`). State the phase objective, verified completion, current work, remaining tasks, dependencies and exit criteria.
5. **System view** (`system-view`). Map only the architecture and data flow needed to explain the status of implemented pieces.
6. **Risks and unknowns** (`risks`). Surface blockers, technical debt, unresolved decisions, contradictory evidence and material unknowns.
7. **Recent changes** (`recent-changes`). Cover committed and uncommitted work in a stated window. Group changes by behaviour. Use short excerpts only when they clarify a change or risk.
8. **Next steps** (`next-steps`). Order the few highest-value actions and include rationale, dependencies and verification.
9. **Evidence** (`evidence`). Link sources and give revisions, dates, command outcomes, scope, exclusions and confidence limits. Distinguish unavailable, omitted, failed and stale checks.

## Construct the HTML

Save one self-contained file at:

```text
<repository-root>/reports/status/YYYY-MM-DD-where-are-we-<project-or-scope-slug>.html
```

Use the current local date. Create `reports/status/` if needed. Do not overwrite an unrelated report; add a short distinguishing suffix when necessary.

Start with [the status HTML starter](assets/status.html). Replace all bracketed prompts and set the generation date and time, including a matching ISO date-time in the `datetime` attribute. Preserve the section and navigation structure, evidence legend, six health cards, recent-change window, at least one check result and at least one source. Apply the appropriate visible label and matching `data-evidence` value to at least five major claims. Keep the text and attributes for health judgments in agreement. If no live checks ran, record that explicitly.

Use one scrolling, self-contained page with responsive, keyboard-accessible, reduced-motion and print styling. An HTML/CSS list or flow diagram with class `diagram` can show relationships when it improves understanding. Use callouts for important risks or limitations and native `<details>` for optional low-level evidence. Put escaped code in `<pre>` or `<pre><code>` and preserve line breaks through `white-space: pre-wrap` or `white-space: pre`. Do not add external resources or run network requests from the report.

## Validate and inspect

Run the bundled validator:

```bash
python3 <skill-directory>/scripts/validate_status_html.py <repository-root>/reports/status/YYYY-MM-DD-where-are-we-<slug>.html
```

Fix every validation error. Use `--allow-historical-date` only when rechecking an older report, never to excuse a newly created file with the wrong date.

When browser control is available, inspect desktop and phone widths, follow the table-of-contents links, open details elements, confirm diagrams remain legible, and check print preview when practical. If browser inspection is unavailable, report that limitation.

Check the rendered report and full HTML source, including attributes, comments and collapsed details, for private material. Recheck representative claims against their sources and keep failed, missing and stale evidence visible.

## Report the result

Return a link to the HTML file and briefly state:

- the project and scope assessed;
- live checks run and their outcomes;
- the recent-change window;
- major evidence limitations;
- whether deterministic and browser validation passed.

Do not begin the recommended implementation work unless the user separately asks.

## Failure handling

- If there is no formal goal or plan, say so and separate inferred direction from documented intent.
- If the repository is not under Git, use available files and timestamps and mark Git history unavailable.
- If the worktree is dirty, preserve it and explain how those changes affect the current state.
- If the repository is too large for full inspection, state the sampled scope and what was excluded.
- If evidence conflicts or is stale, show the conflict and use `unknown` rather than forcing a confident conclusion.
- If validation fails, do not present the report as complete.
