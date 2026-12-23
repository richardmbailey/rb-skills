---
name: "rb-write-skill"
description: "Create or update a reusable RB skill for Codex or Claude Code. For evaluation alone use $rb-create-skill-evals."
---

# RB Write Skill

Save user-owned global skills in the versioned `rb-skills` repository first. Treat the repository copy as the source of truth. Do not author the source skill directly in an installed agent directory. Use a project-local source only on explicit request and check that the host discovers that location.

## Procedure

In this pack, keep the top-level Guided skill and its shorter `profiles/lean/` counterpart aligned. Preserve identical frontmatter, required behaviour and resource links. Validate both with `python3 evals/skill-routing/validate_profiles.py`. Use the repository root and selected `--profile` for any authorised sync.

1. Locate the repository. Establish the repeated task, target agents, whether invocation is automatic or manual-only, likely neighbouring requests, inputs, outputs, authority and failure behaviour. Ask only about unresolved choices that affect the result.
2. Create or edit the top-level skill directory. Use the `rb-` prefix for a user-owned workflow or support skill unless the user requests a general skill.
3. Write `SKILL.md` with only `name` and `description` in YAML frontmatter. Match the directory name exactly and treat `description` as the selection contract.
   - In descriptions for automatic invocation, put the user's request first. Distinguish the nearest task that should go elsewhere.
   - In descriptions for manual-only invocation, begin the description with `Manual invocation only`, identify accepted forms and make clear that task content alone must not select the skill.
   - Specify the decisions, required order, outputs, failure responses and limits. Ask what decision each instruction changes. Remove repeated general advice. Preserve examples that prevent mistakes, established authority and project conventions. Link each optional reference or asset where it becomes useful. Use scripts or schemas for deterministic checks.
4. After the first complete draft, apply `$rb-simplify-language` to `SKILL.md` and any agent-facing reference text. This user-owned procedure is an explicit instruction to invoke the manual-only language-review skill for the completed draft; the skill must not be selected during initial routing merely because the task is skill authoring. Preserve the intended trigger boundary, requirements, permissions, outputs, rationale, examples, and useful redundancy. If the review exposes a missing decision that would change behaviour, ask the human instead of inventing the answer.
5. In `agents/openai.yaml`, quote the interface fields `display_name`, `short_description` (25–64 characters) and `default_prompt`. Mention `$<skill_name>` in the prompt. Manual-only skills also require `policy.allow_implicit_invocation: false` in the nested policy mapping.
6. When selection or behaviour changes, update routing cases, metadata, documentation, instruction and consistency contracts and behavioural evaluations. Use `$rb-create-skill-evals` for the evaluation workflow. Explain intentional changes to checks and retain protections. When simplifying a skill, test one broad instruction at a time. Compare selection for description edits and completed work for body edits.

## Completion check

Validate each requirement separately before syncing. Check the parsed metadata, folder name, invocation policy, post-draft review, resource links, absence of placeholders and TODOs, and evaluation manifests. Confirm the workflow assigns each decision, action, output and failure response. Distinguish completed behavioural trials from validated manifests.

Replace `rb-example` with the skill name and select `codex` or `claude`. Add `--dry-run` to preview the following command. Inspect conflicts and preserve the chosen `--dest`. If both agents are targets, run the command once per agent. A correct Codex link already exposes the edit. Run the actual sync only when an installation or refresh is needed.

```bash
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --mode symlink --skills rb-example
```

Use `--replace` only after confirming backup and replacement are authorised. Verify each Codex link resolves to its repository directory or check generated Claude copies through the installer. Report changed files, behaviour, observed checks, gaps and any failed stage. Use `$rb-working-diary` when continuity is needed.

For new or changed invocation, give `$<skill_name>` in Codex and `/<skill_name>` in Claude Code. Explain matching requests for automatic invocation. In the instructions for manual-only invocation, state that the skill remains inactive until explicitly invoked. Check that the handoff does not claim automatic selection for a manual-only skill.
