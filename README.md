# RB Agent Skills

Use RB Agent Skills to plan, implement, test and review software and scientific research projects. Choose one instruction profile for the **36 Codex skills** or **31 Claude Code skills**.

- **Guided** is the default. It gives step-by-step procedures and examples for models that benefit from more direction, including local models.
- **Lean** gives **GPT-6.3 Astra** (`gpt-6.3-astra`) and similarly capable models shorter instructions focused on decisions, deliverables and verification.

Both use the same names, triggers, tools and safety requirements. [Choose or switch profiles](docs/installation.md#choose-an-instruction-profile) at installation time. Changing the model alone leaves the installed profile in place.

## Example prompts

These examples use Codex syntax. In Claude Code, replace `$` with `/`, as in `/rb-start-project`.

### 1. Start a new project

> I want to build a tool that reads daily rainfall from CSV files and plots monthly totals for each weather station. Use `$rb-start-project` to help me decide what belongs in the first version. Then use `$rb-create-prd` to write up the requirements we agree on. Leave the coding for later.

### 2. Create and run an implementation plan

> Use `$rb-create-implementation-plan` to break the agreed requirements into phases. Show me how we'll check that each phase works, then wait for me to review the plan.

Once you're happy with the plan, choose how to run it.

- **Phase by phase** — “Use `$rb-execute-plan` to work through the approved plan in order. Run the tests and review each phase before moving on.”
- **In sprints** — “Use `$rb-sprint` to get the tool working for one station first. Check the results against the requirements and use what you learn to plan the next sprint.”

Both use the [standard route](#execution-and-verification) by default. In Codex, you can also choose constrained execution for a phase that can be verified from file contents alone.

> Use `$rb-execute-plan` in constrained mode for the documentation phase only. Add the agreed CSV column names and units to the README and verify the table against the specification.

### 3. Build a test suite and review the architecture

> Use `$rb-build-test-suite` to check monthly totals, including February in a leap year. Make sure the tests catch cases where the tool mistakes missing readings for zero rainfall. Then use `$rb-architecture-review` to see whether we could add a second input format without changing the calculations. Show me what you'd recommend and leave the application code unchanged.

## Install

Use Git and Python 3.10 or newer. Clone once into a stable location and run the commands for your host from the repository root. The examples install Guided. For Lean, append `--profile lean` to every preview, install and check command. Review the dry run before installing. To use a specific branch, add `--branch <name>` to the clone command.

```bash
git clone https://github.com/richardmbailey/rb-skills.git
cd rb-skills
```

### Codex

```bash
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --mode symlink --dry-run
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --mode symlink
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --mode symlink --check
```

Codex links the skills into `~/.agents/skills` by default. If you already use another directory, pass the same `--dest` to all three commands. [Verify the links](docs/installation.md#verify-the-codex-links) after installation. Inspect any skipped copies or conflicting links before replacing them.

Keep the clone in place. `git pull --ff-only` updates linked skills directly. Repeat the sync for new skills and inspect removed or renamed links separately. Codex detects skill changes automatically. Restart only if a skill does not appear.

### Claude Code compatibility

```bash
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent claude --dry-run
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent claude
python3 platforms/claude/install.py . --check
```

Claude Code uses generated copies in `~/.claude/skills`. Repeat these commands after pulling updates. The [Claude profile](docs/claude-code-compatibility.md) supplies its own delegation procedure and excludes the five Codex-only skills below.

## Choose a skill

| Task | Skills |
| --- | --- |
| Start or resume work | [rb-start-project] discovers the repository and its conventions. [rb-continue-project] restores the agreed plan and checks the handoff. |
| Track progress | [rb-where-are-we] builds an HTML status report. [rb-working-diary] records decisions. [rb-end-session] prepares a handoff. |
| Define the work | [rb-discuss] interviews you about goals and consequential choices. [rb-create-prd] writes or reviews product requirements. |
| Assess research | [rb-research-question-gate] checks feasibility, novelty or replication goals. [rb-project-language] records terms, units and assumptions in `CONTEXT.md`. |
| Plan and deliver | [rb-create-implementation-plan] defines phases and acceptance criteria. [rb-execute-plan] follows them in order. [rb-sprint] revisits the plan as evidence changes. |
| Implement a change | [rb-implement-with-tests] handles ordinary changes. [rb-tdd-scientific-code] checks numerical results, invariants and tolerances. |
| Test and diagnose | [rb-build-test-suite] builds tests and arranges independent audit and repairs. [rb-audit-test-suite] challenges existing tests. [rb-diagnose] investigates failures. |
| Understand code | [rb-explain-codebase] maps the repository. [rb-explain-diff] creates an interactive HTML walkthrough. |
| Review code | [rb-review-pr-or-diff] finds defects and test gaps. [rb-architecture-review] examines boundaries, coupling and refactoring risks. |
| Work with agents | [rb-delegate] assigns independent tasks. [rb-multi-agent-systems] designs, reviews or diagnoses orchestration in the product. |
| Write and edit | [rb-language] drafts or lightly edits prose. [rb-revise-ai-draft] revises a supplied draft in depth. [rb-simplify-language] applies a controlled language review only on explicit invocation. |
| Manage skills | [rb-sync-skills-repo] installs or updates skills. [rb-install-skills] also prepares project resources. [rb-setup-local-agent-skills] diagnoses or repairs a specific gap. |
| Author skills | [rb-write-skill] creates or revises skills. [rb-create-skill-evals] defines behavioural evaluations. |
| Inspect Codex usage | [rb-context-tokens] reports measured usage and identifies the selected session log. Codex only. |
| Constrain file edits | [rb-create-safe-operation-policy] sets path restrictions. [rb-create-low-level-plan] specifies exact operations. [rb-assess-plan-safety] assesses them independently. [rb-safe-operation] checks readiness and executes approved work. Codex only. |

## Execution and verification

The **standard route** is the default for authorised work. It uses automated behavioural tests, review and the closest available CI-equivalent checks. Handoffs distinguish completed work from verified results and record skipped checks, risks and next actions. See the [testing guide](docs/test-suite-system/README.md) and [worked examples](examples/README.md).

The **constrained route** requires explicit selection and [separate setup](rb-safe-operation/references/runtime-contract.md#installed-runtime). It supports exact reads and patches with static-only verification using `static_file_state`. A `safe: true` verdict permits an attempt at one unchanged plan. It provides no sandbox guarantee. Tests, builds, browser checks and other runtime-dependent phases must use the standard route. [How constrained execution works](rb-safe-operation/references/runtime-contract.md).

## Delegation

For delegated tasks, Codex defaults to `gpt-6.2-sol` with medium reasoning for routine work and `gpt-6.2-astra` with medium reasoning for difficult work. You can specify another model. The parent agent checks the evidence, integrates results and decides when the task is complete. Claude Code asks for a model choice unless you already supplied one.

## Resources

[Project setup](docs/installation.md#project-resources) · [Repository validation](docs/validation.md) · [Documentation](docs/README.md) · [Separate wiki skills](https://github.com/richardmbailey/rb-wiki)

## Licence

Unless a file states otherwise, the source code, skill instructions, documentation, schemas, and examples in this repository are made available under the [Mozilla Public License 2.0](LICENSE).

This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this repository, you can obtain one at <https://mozilla.org/MPL/2.0/>.

Copyright (c) 2026 Richard Bailey.

[rb-architecture-review]: rb-architecture-review/SKILL.md
[rb-assess-plan-safety]: rb-assess-plan-safety/SKILL.md
[rb-audit-test-suite]: rb-audit-test-suite/SKILL.md
[rb-build-test-suite]: rb-build-test-suite/SKILL.md
[rb-context-tokens]: rb-context-tokens/SKILL.md
[rb-continue-project]: rb-continue-project/SKILL.md
[rb-create-implementation-plan]: rb-create-implementation-plan/SKILL.md
[rb-create-low-level-plan]: rb-create-low-level-plan/SKILL.md
[rb-create-prd]: rb-create-prd/SKILL.md
[rb-create-safe-operation-policy]: rb-create-safe-operation-policy/SKILL.md
[rb-create-skill-evals]: rb-create-skill-evals/SKILL.md
[rb-delegate]: rb-delegate/SKILL.md
[rb-diagnose]: rb-diagnose/SKILL.md
[rb-discuss]: rb-discuss/SKILL.md
[rb-end-session]: rb-end-session/SKILL.md
[rb-execute-plan]: rb-execute-plan/SKILL.md
[rb-explain-codebase]: rb-explain-codebase/SKILL.md
[rb-explain-diff]: rb-explain-diff/SKILL.md
[rb-implement-with-tests]: rb-implement-with-tests/SKILL.md
[rb-install-skills]: rb-install-skills/SKILL.md
[rb-language]: rb-language/SKILL.md
[rb-multi-agent-systems]: rb-multi-agent-systems/SKILL.md
[rb-project-language]: rb-project-language/SKILL.md
[rb-research-question-gate]: rb-research-question-gate/SKILL.md
[rb-review-pr-or-diff]: rb-review-pr-or-diff/SKILL.md
[rb-revise-ai-draft]: rb-revise-ai-draft/SKILL.md
[rb-safe-operation]: rb-safe-operation/SKILL.md
[rb-setup-local-agent-skills]: rb-setup-local-agent-skills/SKILL.md
[rb-simplify-language]: rb-simplify-language/SKILL.md
[rb-sprint]: rb-sprint/SKILL.md
[rb-start-project]: rb-start-project/SKILL.md
[rb-sync-skills-repo]: rb-sync-skills-repo/SKILL.md
[rb-tdd-scientific-code]: rb-tdd-scientific-code/SKILL.md
[rb-where-are-we]: rb-where-are-we/SKILL.md
[rb-working-diary]: rb-working-diary/SKILL.md
[rb-write-skill]: rb-write-skill/SKILL.md
