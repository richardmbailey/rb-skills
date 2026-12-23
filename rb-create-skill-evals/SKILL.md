---
name: "rb-create-skill-evals"
description: "Use when creating behavioural evaluations for an agent skill: trigger boundaries, outcome quality, regression coverage, repeated trials, or with-skill versus without-skill comparisons. Do not use for ordinary product-code tests; use the appropriate implementation skill."
---

# RB Create Skill Evals

Build tests that show whether an agent skill changes behaviour usefully and reliably. A valid `SKILL.md` is not enough: the suite must test selection, completed outcomes, regressions, and the skill's marginal value.

## Establish the target and purpose

1. Read repository instructions and locate the target skill, including its `SKILL.md`, `agents/openai.yaml`, scripts, references, assets, and any existing evals.
2. Resolve whether the user wants to test one skill, several related skills, or the skill-routing system. Ask only when plausible targets would produce materially different suites.
3. Determine the main purpose:
   - **trigger quality**: the skill loads for appropriate requests and stays out of unrelated requests;
   - **outcome quality**: using the skill produces work that satisfies its contract;
   - **regression protection**: future edits, model changes, or harness changes do not reduce performance;
   - **skill lift**: results are better with the skill than without it;
   - **retirement**: the current model performs equally well without the skill.
4. Preserve existing product code and user changes. Add or update only evaluation resources unless the user separately asks to improve the target skill.

## Derive the behavioural contract

Translate the skill into claims that can be tested. Record:

- requests that should invoke it, including natural paraphrases;
- neighbouring requests that should not invoke it;
- required inputs and environmental assumptions;
- observable outputs, side effects, and prohibited actions;
- important decisions the agent must make;
- deterministic invariants such as paths, schemas, commands, tests, or HTML structure;
- semantic qualities such as accuracy, usefulness, restraint, or quality of explanation;
- expected cost, latency, or token effects when these matter.

Treat the frontmatter description as the trigger contract and the body as the execution contract. Identify vague, overlapping, untestable, or contradictory requirements, but do not silently rewrite them.

## Design discriminating cases

Start with 10–20 cases when practical. A useful initial set contains:

- three straightforward requests that should trigger the skill;
- two realistic paraphrases or underspecified requests that should still trigger;
- three adjacent requests that should not trigger;
- two ambiguous, difficult, or failure-prone cases;
- real production prompts or traces when available and safe to use.

Each case must state what success means. Avoid cases that pass whether or not the skill is present. Include at least one case likely to expose harmful over-triggering and one likely to expose a plausible but incorrect output.

Measure selection and completed outcomes separately. Grade the delivered result
before examining tool traces to diagnose how the agent reached it. Require an exact
procedure only when safety or compliance depends on it.

For coding outcomes, supply a concrete repository fixture and executable acceptance checks where practical. A rubric that rewards saying which tests should run is a decision probe, not evidence of completed implementation. Include small tasks that can expose unnecessary questions, artifacts, or review loops, as well as difficult tasks where guidance should help.

Specify the decision-maker's authority in permission cases. Distinguish missing approval from approval already supplied by the current request. Do not reward asking again when the necessary decision has already been made.

## Choose evaluators

Use the least subjective evaluator that can measure the real requirement:

1. Prefer existing tests, compilers, schema parsers, linters, exact artifact checks, and execution-based assertions.
2. Write focused deterministic validators for stable structure or behaviour. Make them discriminating by checking meaningful values and failure cases, not only file existence or keywords.
3. Use a bounded semantic evaluator when correctness depends on meaning. Give it a short rubric, the minimum necessary evidence, typed pass/fail output, and visible reasons.
4. Use human review for high-consequence or irreducibly subjective judgments. State who reviews what and what evidence they need.
5. Combine evaluators when a valid artifact can still be substantively wrong. Structural validation and semantic quality are separate dimensions.

Test evaluators against at least one known-good and one deliberately bad artifact where practical. A validator that accepts both is not useful.

## Build the suite

Put `eval-plan.json`, any `fixtures/` and `validators/`, and `run_evals.py` when
an executable harness is available, in the target skill's `evals/` directory.
Use repository-level `evals/<skill-name>/` when tests span skills or the repository
already uses that convention.

Use the [standalone example](scripts/example-eval-plan.json) for the manifest shape.
Allowed case kinds are `trigger`, `outcome`, `regression` and `retirement`. Set
`should_trigger` to `true` or `false` for trigger cases. For other cases, use `null`
or omit the field only if invocation is intentionally irrelevant. Each deterministic
check needs a `command`, each semantic check a `rubric`, and each manual check
`instructions`.

Validate the plan with the [bundled validator](scripts/validate_eval_manifest.py):

```bash
python3 <this-skill-directory>/scripts/validate_eval_manifest.py <target-skill-directory>/evals/eval-plan.json
```

## Make execution honest

1. Use a fresh temporary workspace for every case and trial. Seed only the declared fixture and dependencies.
2. Prevent access to earlier outputs, conversations, expected answers, and hidden evaluator data.
3. Run at least three trials for important nondeterministic cases; use five or six when reliability is central.
4. Run both `with_skill` and `without_skill` conditions unless the user asks only for trigger diagnostics. Match requests, fixtures, model, production reasoning settings, harness, tools, limits and validators.
   When evaluating a revision, also compare the old and revised skill under the same conditions. Keep repository instructions constant and prevent the no-skill condition from loading copies of the skill through another path. Record unavoidable contamination and do not attribute its effects to the skill.
5. Test every deployment-relevant model and harness, but do not create a costly matrix with tools nobody uses.
6. Record the model and effective reasoning settings for each run. Mark unavailable settings as unknown. Capture outcome, checks, harness, duration, errors and, when observable, skill invocation and token use.
7. Keep raw results separate from interpretation. Never replace a failed run with a successful rerun without recording both.

If the environment has no documented non-interactive agent interface, create and validate the cases and evaluators, then report that automated execution is not yet wired. Do not invent a brittle command or claim that the suite has run.

## Improve only with permission

If the user asked only for tests, finish the suite and report failures without
editing the target skill. If the user also asked to improve it, use the failures
to make the smallest justified change. Add regression cases for new failures,
rerun the same suite and show the before-and-after result.

Update an obsolete rubric only when an authorised requirement changed. Preserve
the old expectation and explain the change. Never adjust an expected answer to
make a failed trial pass.

## Analyse and report

Name the target skill and purpose. Link the plan, fixtures, validators, runner
and raw results where available. Give the validation and execution commands and
the conditions, models, reasoning settings, harnesses, cases and trial counts
actually run. If settings differ or are unknown, report the results separately
and leave the effect of the prompt change unresolved.

Report structural checks, routing trials, decision probes and completed-task
evaluations separately. If trials ran, give pass rates by case and condition and
report how results varied across trials. Identify false triggers and missed triggers.
Report important failures,
including skill-induced failures, and evaluator limits or uncertain judgements.
Compare measured cost and latency where available, along with avoidable questions,
artifacts, scope expansion and human review effort. If execution was unavailable,
state what was validated and what remains untested. A valid manifest establishes
its structure only.

Base conclusions and the recommended next decision on matched results. A skill
adds value if it improves outcomes, consistency or adherence to constraints
relative to the baseline. One successful no-skill trial cannot justify retirement.

Direct invocation is `$rb-create-skill-evals` in Codex and `/rb-create-skill-evals` in Claude Code.

## Failure handling

- If the target skill cannot be found, ask for its directory or repository rather than testing a similarly named skill.
- If requirements cannot be observed or graded, expose that gap and propose a bounded human or semantic rubric.
- For tests involving credentials, production systems, destructive actions or expensive runs, complete independent safe work and obtain only missing approval before running the affected tests. Respect explicit denials and existing limits.
- If a previous suite conflicts with this format, preserve its working convention unless migration would materially improve reliability.
- If the manifest validator fails, do not present the suite as ready.
