# Validate the skills repository

The [CI workflow](../.github/workflows/validate-skills.yml) checks the following areas.

- Python compilation and JSON syntax;
- Guided and Lean coverage, identical trigger metadata, shared resources,
  unchanged constrained workflow definitions and common instruction contracts;
- the complete behavioural-eval manifest structure, including cases, evaluator fields, and duplicate IDs;
- skill metadata, instruction contracts and cross-file consistency;
- skill/exporter/setup regressions, packaged test-suite reference schemas, and the local test coordinator and numerical audit example;
- publication hygiene;
- the full constrained-runtime test suite, including setup and tamper gates, without skipped tests;
- runtime schema drift and generated-schema mirrors; and
- constrained-runtime support under Python 3.10 and 3.12.

Manifest validation checks evaluation definitions. Live model trials run separately. The workflow uploads `validation-output/` even on failure,
including the numerical audit’s child receipts and parent JUnit report. Run the periodic heat example separately if it changes.

## Local commands

CI replays the saved Sol and Astra results offline. The trial report gives the prompts, scoring rules, token use and instructions for a fresh comparison. [Matched GPT-6.2 workflow trial](../evals/gpt-6.2-workflows/README.md)

Run these general local checks from the repository root with Python 3.10 or newer.
Use the additional checks below for test-suite and constrained-runtime changes.

```bash
python3 evals/skill-routing/validate_instruction_contracts.py \
  evals/skill-routing/instruction-contracts.json
python3 evals/skill-routing/validate_consistency_contracts.py \
  evals/skill-routing/consistency-contracts.json
python3 evals/skill-routing/validate_profiles.py
ruby evals/skill-routing/validate_skill_metadata.rb profiles/lean
python3 evals/skill-routing/validate_routing_eval.py \
  evals/skill-routing/eval-plan.json
python3 rb-build-test-suite/scripts/update_catalogue_index.py --check
python3 rb-create-skill-evals/scripts/validate_eval_manifest.py rb-create-skill-evals/scripts/example-eval-plan.json
for manifest in rb-*/evals/eval-plan.json platforms/claude/skills/*/evals/eval-plan.json; do
  python3 rb-create-skill-evals/scripts/validate_eval_manifest.py "$manifest" || exit 1
done
for suite in evals/skill-routing/tests rb-install-skills/tests rb-context-tokens/tests; do
  python3 -m unittest discover -s "$suite" -p 'test_*.py' || exit 1
done
ruby evals/skill-routing/validate_skill_metadata.rb
python3 evals/skill-routing/validate_publication_hygiene.py
git diff --check
```

The GPT-6.2 trial grader uses SQLite controls available in Python 3.11 and newer. To test the grader and replay the saved comparison offline, use that version or newer.

```bash
python3 -m unittest discover -s evals/gpt-6.2-workflows -p 'test_*.py'
python3 evals/gpt-6.2-workflows/check.py evals/gpt-6.2-workflows/trials.jsonl evals/gpt-6.2-workflows/readings.json
```

For changes to the test-suite skills, run the checks below in a project-local
virtual environment with the pinned dependencies installed. CI uses Python 3.12
for these checks. The temporary directory retains the audit evidence and keeps pytest output separate.

```bash
python3 -m pip install -r docs/rb-build-test-suite-specification/checks/requirements.txt \
  -r rb-audit-test-suite/examples/numerical/requirements.txt
python3 -m unittest discover -s docs/rb-build-test-suite-specification/checks -p 'test_*.py'
python3 -m unittest discover -s rb-audit-test-suite/tests -p 'test_*.py'
rb_validation_dir="$(mktemp -d "${TMPDIR:-/tmp}/rb-skills-validation.XXXXXX")"
python3 -m pytest -c rb-audit-test-suite/examples/numerical/pytest.ini \
  rb-audit-test-suite/examples/numerical/audit -q \
  --basetemp="$rb_validation_dir/pytest" --evidence="$rb_validation_dir/audit-evidence" \
  --junitxml="$rb_validation_dir/audit.xml"
```

Run the [periodic heat example's saved checks](../examples/periodic-heat/README.md)
when changing that example. Its final acceptance also requires independent review.

## Constrained execution checks

Runtime, schema, launcher, or cross-cutting constrained-workflow changes also require the full constrained-runtime suite and schema checks from `.github/workflows/validate-skills.yml`. Install its exact locked dependencies as the workflow does. The setup and tamper tests also require an approved wheelhouse through `RB_SAFE_OPERATION_TEST_WHEELHOUSE`. Repository CI prepares the reviewed Linux wheelhouse automatically.

Normal constrained operation must use the explicit manifest-pinned setup and launcher described in [`rb-safe-operation/references/runtime-contract.md`](../rb-safe-operation/references/runtime-contract.md). It must not use an ambient editable package.

Check the following boundaries when reviewing the constrained route.

- The runtime owns four separate typed semantic roles. They assess the plan, propose a patch, assess the exact patch and verify the resulting file state.
- The model returns exact diff text without a write interface. After the required assessment and approvals, the coordinator applies bytes and journals the change. A plan verdict covers only the unchanged plan. It cannot authorise an unseen patch.
- An incomplete or uncertain provider call is not replayed. Follow the [recovery procedure](../rb-safe-operation/references/runtime-contract.md#durable-coordinator-and-recovery) for interrupted work.
- Treat the fixed project policy and provider settings as part of the run identity. Any change needs fresh validation. Static verification provides no evidence that running code behaves correctly.

## Before publishing

Check the proposed files and commits for secrets, private identifiers, confidential context, machine-local paths, caches, generated temporary outputs and environment files. Keep local run state out of version control. See the [repository instructions](../AGENTS.md).
