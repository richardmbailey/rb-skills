---
name: "rb-where-are-we"
description: "Use when the user wants a deep, evidence-backed HTML state-of-play report covering project goals, current phase, progress, code health, risks, recent changes, and next steps. Do not use merely to resume work or create a handoff."
---

# RB Where Are We

## Scope and boundaries

For a requested deep HTML report, assess the whole repository in the current directory unless the user names another target or narrower scope. Ask only if ambiguous. Write only the report under `reports/status/`. Preserve all status sources and the worktree. A brief progress question needs no report. Use `$rb-continue-project` to resume work. Recommend `$rb-explain-diff` for a change walkthrough, or `$rb-explain-codebase` or `$rb-architecture-review` for deeper architecture work.

## Gather evidence

Read `AGENTS.md`, `CONTEXT.md`, tool-specific instructions and relevant READMEs first. Follow indexes, entry points, plans, test configuration and recent changes. Use requirements, roadmaps, architecture decisions, issues, plans and release criteria for intent. Read discoverable diaries, handoffs, decisions, investigations and open questions for continuity without updating them.

Check branch, `git status --short`, recent commits, diffs, structure and active checklists for current state. Use available tests, builds, lint, type checks, benchmarks, evaluations, coverage, CI, runtime and deployment records for health. Consult external systems only if named by the user, identified as authoritative by project instructions or already in scope.

## Keep claims honest

Label important claims `verified` for observations in this run, `documented` for source claims (date or revision when available), `inferred` for reasoned conclusions and `unknown` for absent, stale, contradictory or inaccessible evidence. Show conflicts and explain currency and authority. Cite source, date and result for prior tests and benchmarks. Distinguish not run, not found and failed. Never invent percentages, performance, deadlines or confidence. Show the denominator and calculation for numeric progress.

## Run proportionate checks

Discover documented commands first. Reuse current results covering the same code and environment. Run safe, configured, quick checks if they materially improve freshness. Obtain approval before installing dependencies, starting services, altering data, migrating, accessing production or running expensive or long suites and benchmarks. Explain unavailable or disproportionate checks.

Record every command run in the evidence appendix. Keep each check’s purpose, time, outcome and limitations. Give exact commands only where authorised for the audience. Otherwise describe the check without exposing private paths or arguments.

## Build the report

Cite only sources the audience may see. Use shareable references or state access limits. Omit internal debate and unauthorised names or links. Preserve risks and uncertainty. Start with practical meaning and add technical detail progressively. Keep sparse sections short. Follow the starter’s nine sections in order.

1. **Executive summary** (`executive-summary`). Give the one-minute answer on goal, phase, health, biggest risk and recommended action.
2. **Goals and roadmap** (`goals-roadmap`). Show destination, users, milestones, completed work and a visible “you are here” marker.
3. **Code health** (`health`). For each of the starter’s six dimensions, show `strong`, `mixed`, `at-risk` or `unknown`, plain-language rationale and evidence.
4. **Current phase** (`current-phase`). Give objective, verified completion, current and remaining work, dependencies and exit criteria.
5. **System view** (`system-view`). Map implemented architecture and data flow relevant to status.
6. **Risks and unknowns** (`risks`). Identify blockers, debt, pending decisions, conflicts and unknowns.
7. **Recent changes** (`recent-changes`). Group committed and uncommitted changes by behaviour over a stated window. Excerpt code only to clarify a change or risk.
8. **Next steps** (`next-steps`). Prioritise actions with reasons, dependencies and verification.
9. **Evidence** (`evidence`). Link sources with revisions, dates, command outcomes, scope, exclusions, confidence limits and unavailable, omitted, failed or stale checks.

## Construct the HTML

Create `<repository-root>/reports/status/YYYY-MM-DD-where-are-we-<project-or-scope-slug>.html` using the current local date. Create the directory if needed and add a distinguishing suffix to protect unrelated reports.

Use [the status HTML starter](assets/status.html). Replace all bracketed prompts. Give the generation date and time and matching ISO `datetime`. Preserve sections, navigation, evidence legend, six health cards, change window, at least one check result and one source. Explicitly record when no live check ran. Give at least five major claims matching visible labels and `data-evidence` values. Match health text and attributes.

Use one responsive, keyboard-accessible scrolling page with reduced-motion and print styling. Keep it self-contained without external resources or network requests. Use a list or flow diagram with class `diagram` where helpful, callouts for material risks and limitations, and native `<details>` for optional evidence. Escape code in `<pre>` or `<pre><code>` and preserve line breaks with `white-space: pre-wrap` or `white-space: pre`.

## Validate and inspect

```bash
python3 <skill-directory>/scripts/validate_status_html.py <repository-root>/reports/status/YYYY-MM-DD-where-are-we-<slug>.html
```

Fix every error. Reserve `--allow-historical-date` for rechecking older reports. With browser control, inspect desktop and phone widths, navigation, details, diagram legibility and, when practical, print preview. Report unavailable browser inspection.

Check the rendered report and full HTML source for private material, including attributes, comments and collapsed details. Recheck representative claims against sources. Keep failed, missing and stale evidence visible.

## Report the result

Link the file and give project, scope, live checks and outcomes, change window, evidence limits and results of validator and browser inspection. Implementation requires a separate request.

## Failure handling

Identify absent goals or plans and label inferred direction. Without Git, use files and timestamps and mark history unavailable. Explain how uncommitted changes affect status. State sampling and exclusions for large repositories. Mark conflicting or stale evidence unknown. A report that fails validation is incomplete.
