---
name: "rb-create-skill-evals"
description: "Use when creating behavioural evaluations for an agent skill: trigger boundaries, outcome quality, regression coverage, repeated trials, or with-skill versus without-skill comparisons. Do not use for ordinary product-code tests; use the appropriate implementation skill."
---

# RB Create Skill Evals

## Establish the target and purpose

Read repository instructions and the target’s `SKILL.md`, `agents/openai.yaml`, resources and existing tests. Resolve whether the target is one skill, a related group or routing. Ask for a missing location or a choice that materially changes the suite. Preserve user work and change only evaluation resources unless the user authorises skill changes.

Identify the question. Test routing, output quality, regression, improvement over the unassisted model or evidence for retirement. Treat the description as the trigger contract and the body as the execution contract. Flag ambiguous, conflicting or untestable requirements without rewriting them.

## Design discriminating cases

Specify requests, assumptions, inputs, required decisions, side effects, prohibited actions, objective invariants, judgement criteria and relevant cost or latency. Use 10–20 cases when practical. Include at least three direct triggers, two paraphrases, three adjacent negatives and two ambiguous or difficult requests. Add safe production examples when available. Include harmful over-triggering and a plausible wrong output.

Measure selection separately. Grade finished work before investigating traces. Require a procedure only where safety or compliance depends on it. For coding tasks supply realistic fixtures with executable checks. Stating a test plan probes a decision only. Include small jobs exposing needless questions, artifacts or reviews. Define authority explicitly. Respect permission already granted.

## Choose evaluators

Prefer existing tests, compilers and structured validators. Add deterministic checks for observable properties. Judge meaning with a bounded rubric, minimum evidence, typed pass/fail result and reasons. Use human review for consequential or irreducibly subjective questions. Specify reviewer and evidence. Combine checks when structurally valid work can be wrong. Challenge evaluators with good and deliberately bad artifacts. Report ungradable gaps and propose a bounded rubric.

## Build the suite

Keep working conventions unless migration materially improves reliability. Place `eval-plan.json`, fixtures, validators and any supported `run_evals.py` in the target’s `evals/`. Use repository-level `evals/<skill-name>/` for shared suites or existing conventions.

Follow the [standalone example](scripts/example-eval-plan.json). Use `trigger`, `outcome`, `regression` or `retirement` cases. Set `should_trigger` to true or false for triggers. Elsewhere omit it or use null only when invocation is irrelevant. Supply `command` for deterministic checks, `rubric` for semantic checks and `instructions` for manual checks.

Run the [bundled validator](scripts/validate_eval_manifest.py) before claiming readiness.

```bash
python3 <this-skill-directory>/scripts/validate_eval_manifest.py <target-skill-directory>/evals/eval-plan.json
```

## Make execution honest

- Use fresh isolated workspaces with only declared fixtures and dependencies. Exclude earlier sessions, outputs, expected answers and hidden judgements.
- Run at least three independent trials for important nondeterministic cases and five or six for reliability. Unless testing triggers alone, compare `with_skill` and `without_skill`. Include original and revised versions for edits.
- Match requests, fixtures, project instructions, model, production reasoning settings, tools, harness, limits and validators. Disable every alternative skill copy for the baseline. Disclose unavoidable contamination. Cover deployment-relevant models and harnesses without unused combinations.
- Record the model and effective reasoning settings for each run. Preserve all outcomes, errors, repeats, checks, harness, elapsed time, observed activation and usage. Leave unavailable fields unknown. Keep raw evidence separate from conclusions.
- For costly trials, credentials, production systems or destructive tests complete safe independent work and obtain only missing approval. Respect explicit denials and limits. Without documented noninteractive support, validate the suite and report the execution gap. A failed validator blocks readiness.

## Improve only with permission

For tests alone report failures without editing the target. When authorised, make the smallest supported change, add regressions and compare the same suite before and after. Change an obsolete rubric only for changed authorised requirements. Preserve and explain the previous expectation. Never tune it to a result.

## Analyse and report

Link target, purpose, plan, fixtures, validators, runner and results. Give commands, conditions, settings and actual counts. Separate structural checks, routing, decision probes and completed outcomes. A valid manifest establishes structure alone. Report omissions, pass rates and variability by case and condition, false and missed triggers, induced failures, uncertain judgements, measured costs, latency, human effort and unnecessary scope. For differing or unknown settings report separately and leave the effect of the prompt change unresolved.

Base recommendations on matched improvements to outcomes, reliability or constraints. A single unassisted success cannot justify retirement.

Invoke `$rb-create-skill-evals` in Codex or `/rb-create-skill-evals` in Claude Code.
