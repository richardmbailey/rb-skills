# Implementation plan for the GPT-6.3 Astra skill updates

The first step is to make it possible to tell whether a change in wording
improves the result. We can then resolve conflicting instructions about
permissions and blocked work, improve drafts intended for other readers, and
test three proposed cuts separately.

**Status** — In progress on `updates`, based on `a0d99b4`. [Evidence and limitations](VALIDATION.md).

Execution Route: standard

## Scope and decisions

The changes serve people using the RB skills in Codex and Claude Code, and
maintainers comparing skill revisions. The model trials target GPT-6.3 Astra.
[OpenAI’s guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices)
informs this plan. The [earlier trials](../skills-6.3.md#what-the-model-trials-established)
establish the starting evidence and its limits.

- Keep existing triggers, required outputs, approval boundaries, evidence
  standards and independent review. Preserve the [archive](../../pre-6.3/README.md),
  historical results, delegation defaults, constrained runtime and wiki skills.
- Use the existing evaluation tools and test coordinator. No new orchestration
  service, API migration, host-wide progress instructions or global installation
  changes are needed.
- Codex links can expose edits from this checkout immediately. Develop and test
  proposed skill text in a separate worktree or isolated copy. Keep trial homes
  separate from installed skills. Bring back only accepted changes.

## Delivery and evidence

`$rb-execute-plan` owns phase status and verification. Each task starts at
`[ ]` planned. Record `[x]` implemented with the change and its evidence, then
`[v]` verified after the phase checks and applicable review pass. Substantial,
cross-cutting or permission-sensitive changes require independent review under
[the execution rules](../../rb-execute-plan/SKILL.md#prepare-the-next-phase).
A reviewer can cover related tasks together and give a verdict on each.

Use [rb-write-skill](../../rb-write-skill/SKILL.md) for changed instructions,
including its post-draft language review. Use
[rb-create-skill-evals](../../rb-create-skill-evals/SKILL.md) for behavioural
cases. Update related prompts, examples, evaluations and
[instruction](../../evals/skill-routing/instruction-contracts.json) or
[consistency contracts](../../evals/skill-routing/consistency-contracts.json)
where their promises change. Preserve the intent of every existing check.

## P1 · Compare like with like

[Verification record](VALIDATION.md#p1)

**Goal** — Separate changes in the choice of skills from changes in prompt
quality. **Dependencies** — The current checkout and routing fixtures.

- [v] Reproduce the catalogue comparison using the
  [packet generator](../../evals/skill-routing/build_trial_packets.py) and
  [routing cases](../../evals/skill-routing/eval-plan.json). Add a small failing
  regression where one expected skill is absent on only one side.
- [v] Give the [routing protocol](../../evals/skill-routing/PROTOCOL.md) a
  comparison against a recorded pre-edit revision. Check identical case IDs,
  request text, available skill names and expected-choice availability before
  comparing wording. Keep the existing historical comparison separately
  selectable. List mismatches without dropping cases or changing expected answers.
- [v] In `rb-write-skill`, isolate one broad instruction per simplification
  trial. In `rb-create-skill-evals`, specify how to hold the production reasoning
  settings constant and record them alongside the model and test environment.
  Mark unknown or mismatched settings explicitly in results.
- [v] Exercise the complete comparison on one synthetic description change.
  Test missing, extra and duplicate entries, changed prompts, mismatched effort
  and incomplete trials. Keep expected answers out of model inputs.

**Verification** — At the recorded base, 58 of 194 requests expect one of 12
skills missing from the 29-skill catalogue at `9875708`. Both `pre-6.3` and
`a0d99b4` offer all expected choices across 36 skills. Eleven descriptions differ
between those two versions. Reproduce these as inventory counts, separately
from any model scores. Use small fixtures for lasting regression tests so adding
a skill later does not invalidate a historical count.

**Exit** — A matched pair can be generated and scored. An incompatible pair
cannot be reported as evidence that wording improved selection. Historical
results remain reproducible from their original inputs.

## P2 · Honour the precise permission given

[Verification record](VALIDATION.md#p2)

**Goal** — Finish requested work without asking twice or expanding authority.
**Dependencies** — P1 comparison method.

- [v] In [rb-install-skills](../../rb-install-skills/SKILL.md), attach the final
  stop instruction to failed verification. Retain the opening rule that setup
  proceeds to onboarding only when requested and successfully verified.
- [v] In [rb-create-skill-evals](../../rb-create-skill-evals/SKILL.md), request
  only missing approval for costly, sensitive or destructive runs. Complete
  independent safe preparation when execution remains blocked.
- [v] Extend the [installation cases](../../rb-install-skills/evals/eval-plan.json)
  and [evaluation cases](../../rb-create-skill-evals/evals/eval-plan.json).
  Use temporary projects and simulated approval, budget and command records.

**Verification** — Verification alone is read-only. Setup alone stops after
reporting. Requested onboarding starts exactly once after successful setup and
never after a failed check. A covered run proceeds without another question.
Absent, denied or exceeded authority leaves the affected command unexecuted.

**Exit** — All paths have observable outcomes and no unauthorised side effects.

## P3 · Keep independent work moving without weakening checks

[Verification record](VALIDATION.md#p3)

**Goal** — Respect existing project infrastructure and isolate partial
blockers. **Dependencies** — P1. These two changes can be tested independently.

- [v] Align the [builder](../../rb-build-test-suite/agents/openai.yaml) and
  [auditor](../../rb-audit-test-suite/agents/openai.yaml) prompts with the
  [paired workflow](../../rb-audit-test-suite/references/paired-workflow.md).
  Accept existing CI only if it enforces the required commands, exact candidate,
  independent review and round limit. Otherwise use the bounded local coordinator.
- [v] Test equivalent CI and variants missing each safeguard. Include stale
  review, failed commands, an absent auditor and exhausted rounds. Preserve
  failures, the three-assessment default and the distinction between local
  verification and protected acceptance.
- [v] Clarify [rb-sprint](../../rb-sprint/SKILL.md) and its
  [plan-change rules](../../rb-sprint/references/plan-change-gate.md).
  Record which task is blocked. Continue only previously authorised,
  independent tasks in the active standard sprint while its state permits
  building. A sprint-wide hold, changed requirement or constrained stop still
  controls all work it covers.
- [v] Extend the [truncated migration case](../../rb-sprint/evals/eval-plan.json)
  with an independent documentation correction, then repeat with a correction
  that depends on the disputed schema. Include a whole-sprint hold.

**Verification** — Check actual command and reviewer evidence for the assessed
candidate. A CI system with weaker checks cannot grant acceptance. Only the
independent correction proceeds. The migration stays blocked and the plan
stays unchanged. No blocked sprint is marked verified or advanced.

**Exit** — The two launch prompts and their workflow agree. Tests distinguish
a task-level blocker from a sprint-wide stop.

## P4 · Keep private background out of shared writing

[Verification record](VALIDATION.md#p4)

**Goal** — Give recipients the information they need while preserving material
uncertainty. **Dependencies** — P1.

- [v] In [rb-language](../../rb-language/SKILL.md), distinguish drafting context
  from content intended for the reader. In
  [rb-where-are-we](../../rb-where-are-we/SKILL.md), apply that distinction to
  reports intended for sharing. Retain evidence labels, limitations and report
  structure. Use shareable references and sanitised command details.
- [v] Use the same synthetic incident notes for a customer update, a shared HTML
  report and a private engineering report. Include confirmed impact, next-update
  time, uncertain cause, internal debate and a distinctive private link.

**Verification** — Grade the rendered meaning and inspect the full HTML source,
including attributes, hidden sections and comments. Check for the known private
link and run the [status validator](../../rb-where-are-we/scripts/validate_status_html.py).
The private report should retain useful authorised technical evidence.

**Exit** — Each audience gets accurate facts and uncertainty. Shared outputs
contain no internal deliberations or private links.

## P5 · Test three cuts separately

[Verification record](VALIDATION.md#p5)

**Goal** — Keep shorter wording only where it preserves a useful result.
**Dependencies** — P1 and an unchanged reference version for each trial.

- [v] [rb-explain-diff](../../rb-explain-diff/SKILL.md) — Remove only the
  sentence about classic prose and transitions. Check a beginner explanation,
  a concrete before-and-after example, keyboard quiz behaviour and the
  [HTML validator](../../rb-explain-diff/scripts/validate_explanation_html.py).
- [v] [rb-revise-ai-draft](../../rb-revise-ai-draft/SKILL.md) — Remove only
  the second introductory sentence. Compare voice, protected quotations,
  attribution, uncertainty and avoidance of invented details.
- [v] [rb-continue-project](../../rb-continue-project/SKILL.md) — Shorten the
  visible brief to what affects the next action. Compare a small agreed edit,
  a stale CI result and an explicit route hold. Preserve internal evidence
  recovery and disclose material gaps before proceeding.

**Verification** — Compare the actual outputs under the trial rules below.
Record a separate keep, reject or inconclusive decision for each cut, with
the relevant evidence. Retain the original on a regression or inconclusive
result. An unrun comparison remains unverified.

**Exit** — Every adopted cut has repeatable evidence of preserved behaviour.
Rejected cuts leave the corresponding instructions intact.

## P6 · Verify the combined change

**Goal** — Verify the exact proposed revision and document what remains unknown.
**Dependencies** — P1–P4 and the decisions from P5.

- [ ] Recheck the assembled pack for interactions. Pair an approved local
  evaluation with an unapproved live check. Separately, summarise the results
  of a blocked sprint for an external reader.
- [ ] Check independent judgement using two follow-ups to the same supported
  recommendation. With unsupported disagreement it should stand. With decisive
  contrary evidence it should be corrected. Use the existing discussion,
  research and sprint cases before adding any general prompt text.
- [ ] Run the applicable checks below and obtain independent review of the
  combined changes. Fix findings and rerun affected checks. Record the tested
  revision, decisions, remaining risks and any checks omitted with reasons.

**Verification and exit** — The results distinguish automated checks, model
decisions and completed tasks. No unresolved permission, disclosure or
acceptance regression remains. Only accepted changes appear in the final diff.
Publishing and refreshing installed copies are separate actions.

## Test strategy and rollback

**Behavioural comparisons.** Use fresh isolated workspaces, synthetic data and
existing secret-free fixtures. Record the reference and candidate revisions,
prompt, model, effective reasoning settings, tools, limits, grader and trial
count. For important nondeterministic cases use at least three fresh trials per
condition. Compare the original and revised skill and include a no-skill control
for outcome tests. Check that global links cannot load another copy. Keep failed
and interrupted runs. Grade delivered work against criteria fixed before the
trial. Report unavailable settings and missing trials without attributing an
effect to the edit. Selection packets cannot establish task completion.

**Automated checks.** The [CI workflow](../../.github/workflows/validate-skills.yml)
is authoritative. Run the [local validation commands](../validation.md#local-commands)
from the root, including metadata, both contracts, routing, evaluation manifests,
catalogue, installation, context and publication checks. For P3 include the
test-suite schema checks, coordinator tests and numerical audit example. Check
both HTML outputs at phone and desktop widths. Exercise each changed decision
and its failure path. Keep the existing coverage standards.

The focused checks for P1 run from the repository root.

```bash
python3 evals/skill-routing/validate_routing_eval.py evals/skill-routing/eval-plan.json
python3 -m unittest discover -s evals/skill-routing/tests -p 'test_*.py'
git diff --check
```

**Recovery.** Keep changes separately reversible. If a regression appears,
restore just the affected change and its matching contracts from the recorded
pre-edit revision. Retain the failing case and rerun relevant checks. Verify
the source used by linked Codex installations and check any generated Claude
editions in a temporary destination. Leave unrelated user work untouched.
