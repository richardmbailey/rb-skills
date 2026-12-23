# Repository Guidance

This repository contains reusable agent skills for Codex and Claude Code. The
top-level `rb-*` directories containing a `SKILL.md` define the active catalogue
and Guided instructions. Lean uses the same names under `profiles/lean/`.
Keep `pre-6.3/` unchanged for comparison and recovery. Retired
skills are historical material under `retired-skills/` and are not installed by
the normal sync. Wiki-specific operational skills belong in the separate
`rb-wiki` repository.

When instructions name a skill as `$rb-name`, use that form in Codex and `/rb-name` in Claude Code.

The constrained execution skills `$rb-create-low-level-plan`,
`$rb-assess-plan-safety`, and `$rb-safe-operation` are Codex-only in the
current release.

## Installing This Pack For Codex

- When asked to install this pack for Codex, use the stable source clone and the
  bundled `rb-sync-skills-repo/scripts/sync_skills_repo.py` with
  `--agent codex --mode symlink`. Inspect a dry-run before installing.
- For a new installation use Guided unless Lean was requested. Preserve an
  existing selection. Keep the same `--profile guided` or `--profile lean`
  for preview, installation and `--check`. A model change does not switch profiles.
- The default global destination is `$HOME/.agents/skills`. Honour an explicitly
  selected or established Codex destination using `--dest` consistently; avoid
  creating a second installation of the same pack.
- Verify every selected skill is a symlink resolving to its matching directory
  in the selected profile, with a readable `SKILL.md`. A copied directory or
  a skipped existing destination is not proof of a correct link.
- Preserve existing copies and conflicting links. Use `--replace` only when
  backing them up and replacing them is authorised; report the backup location.
- Explain that pulling updates existing linked skills directly. New skills need
  another sync to add links; removed or renamed skills need separate inspection.
  Keep the source clone in place. Follow the README's installation and link check.
- An installation-only request stops after verification; it does not authorise
  onboarding or project-resource changes.

## Skill Authoring

- Keep skill instructions concise, procedural, and focused on decisions another
  agent must make.
- Preserve each skill's frontmatter, trigger boundary, required behaviour, and
  tool or platform limitations.
- Review both instruction profiles for each change. Match frontmatter exactly
  and link shared resources to the canonical skill. Keep the four constrained
  workflow definitions shared. Follow [profile maintenance](profiles/README.md).
- Update adjacent `agents/openai.yaml`, behavioural eval manifests, routing
  cases, instruction contracts, and consistency contracts when a change affects
  their promises or trigger surface.
- Prefer references or scripts for detailed reusable material rather than
  expanding every `SKILL.md`.
- Preserve existing repository conventions and user changes. Do not broaden a
  task silently.

## Testing And Validation

- Use automated behavioural tests by default for code changes. A successful
  lint, import, build, smoke check, source inspection, or generated plan does not
  replace a behavioural test when a plausible regression could escape.
- Bug fixes normally require a regression test that demonstrates the defective
  behaviour and passes after the fix. Changes to decisions, validation,
  external interactions, or side effects require relevant negative, boundary,
  timeout, permission-denial, partial-failure, duplicate, idempotency,
  rollback, or corrupted-response cases.
- Select the test level from the failure boundary: unit or property,
  component/integration, contract, migration, end-to-end, scientific,
  stochastic, performance, security, concurrency, recovery, or agent eval.
- Never delete, weaken, skip, quarantine, or repeatedly rerun a failing test
  merely to obtain a green result. Treat flakiness as a defect.
- Run the closest available CI-equivalent command before completion, or the
  largest relevant affordable subset. Name every omitted check, its reason, and
  the residual risk.

The authoritative workflow is `.github/workflows/validate-skills.yml`. Run the
relevant subset of these repository checks from the root:

```bash
python3 evals/skill-routing/validate_instruction_contracts.py \
  evals/skill-routing/instruction-contracts.json
python3 evals/skill-routing/validate_consistency_contracts.py \
  evals/skill-routing/consistency-contracts.json
python3 evals/skill-routing/validate_profiles.py
for manifest in rb-*/evals/eval-plan.json; do
  python3 rb-create-skill-evals/scripts/validate_eval_manifest.py "$manifest"
done
for suite in evals/skill-routing/tests rb-install-skills/tests rb-context-tokens/tests; do
  python3 -m unittest discover -s "$suite" -p 'test_*.py' || exit 1
done
python3 -m unittest discover -s rb-safe-operation/runtime/tests -p 'test_*.py'
git diff --check
```

When skill descriptions or frontmatter change, also run:

```bash
ruby evals/skill-routing/validate_skill_metadata.rb
ruby evals/skill-routing/validate_skill_metadata.rb profiles/lean
```

Run the full constrained-runtime suite for runtime, schema, launcher, or
cross-cutting constrained-workflow changes. It requires the supported
dependencies described in the README and runtime contract; a missing local
environment is an unrun check, not a pass.

## Generated Schemas And The Constrained Runtime

- The Python package under `rb-safe-operation/runtime/` is the source of truth
  for constrained-runtime models and schemas.
- Never hand-edit files under a `references/generated/` directory.
- After a runtime or schema change, use the manifest-pinned launcher described
  in `rb-safe-operation/references/runtime-contract.md` to regenerate all
  four mirrors:
  `rb-create-low-level-plan/references/generated/`,
  `rb-assess-plan-safety/references/generated/`,
  `rb-safe-operation/references/generated/`, and
  `rb-create-safe-operation-policy/references/generated/`.
- Confirm schema drift is absent and the four mirrors are byte-identical before
  completion.
- The first-release constrained route supports exact read/patch work and
  `static_file_state` verification only. It cannot run tests, builds, linting,
  type checking, application commands, browser automation, or runtime/external
  observations.
- Never select `constrained` implicitly. `safe: true` authorises an attempt
  of one unchanged typed plan; it is not a general safety claim, sandbox
  guarantee, or proof of runtime correctness.

## Agentic Architecture

- For systems involving multiple LLM agents, agentic workflows, or orchestration
  layers, use `$rb-multi-agent-systems`.
- Use the simplest architecture that expresses the required behaviour. Prefer
  a pipeline or dependency graph where sufficient, otherwise default
  non-trivial orchestration to a deterministic state-machine runner. Escalate to
  dynamic planning only when the simpler models cannot express the requirement.
- Keep control-flow complexity separate from durability requirements. A simple
  state machine may still need persistence, retries, scheduling, or crash
  recovery.
- Treat agent actions and transitions as proposals validated by runner-owned
  policy, permissions, schemas, budgets, quality gates, and human checkpoints.
  Logging and tracing provide visibility and evidence; they do not enforce
  safety.

## Cost-Aware Sub-Agent Delegation

- For a substantial Codex task with bounded, independently verifiable subtasks,
  use `$rb-delegate` alongside the skill that owns the task.
- Follow the [Codex model selection rules](rb-delegate/SKILL.md#choose-the-execution-path)
  and check the current host's model, reasoning effort and history options before
  dispatch. Honour the user's model choice.
- Keep simple work, tightly coupled work, final synthesis, cross-cutting
  decisions, integration, and completion judgement with the parent agent.
- Give each sub-agent the minimum self-contained context. The parent must inspect
  the returned artifact and evidence, run or review the relevant checks, and
  decide whether the user's task is complete.
- Do not use `$rb-delegate` to design or review a multi-agent product. Use
  `$rb-multi-agent-systems` for that architecture work.

## Local State And Publishing

- Preserve unrelated working-tree changes and stage only the intended scope.
- Treat `.rb-safe-operation/` as local control-plane state. Do not stage or
  publish its plans, assessment bundles, audit runs, coordinator records,
  approvals, or leases unless the human explicitly requests those exact files.
- Before publishing, check for secrets, private identifiers, confidential
  context, machine-local paths, caches, temporary outputs, and environment
  files.

## Deterministic vs Semantic Text Handling

When implementing or reviewing code that handles text:

- Use deterministic parsing for stable structure and syntax: JSON, YAML, XML, CSV, frontmatter, exact delimiters, known IDs, URLs, file paths, logs, protocol fields, and other formats with explicit grammar.
- Prefer structured parsers and existing libraries for structured formats before regex.
- When correctness depends on meaning, use an LLM or an existing semantic method validated against representative acceptance cases. Preserve explicit project technology requirements; do not add an LLM when a proven semantic library or classifier already meets the requirement.
- Do not build elaborate regexes, keyword lists, fuzzy string scoring, or brittle heuristics as substitutes for semantic understanding.
- When using an LLM, wrap it with deterministic boundaries: bounded inputs, typed outputs, validation, retries or visible failure, and focused fixtures/evals where practical.
