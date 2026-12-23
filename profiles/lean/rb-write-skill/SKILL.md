---
name: "rb-write-skill"
description: "Create or update a reusable RB skill for Codex or Claude Code. For evaluation alone use $rb-create-skill-evals."
---

# RB Write Skill

Save user-owned global skills in the versioned `rb-skills` repository first. Treat the repository copy as the source of truth. Do not author the source skill directly in an installed agent directory. Use project-local source only on explicit request with confirmed discovery.

## Procedure

1. Resolve task, hosts, whether invocation is automatic or manual-only, neighbours, inputs, outcomes, authority and failures. Ask only about consequential gaps.
2. Use the `rb-` prefix for a user-owned workflow or support skill unless general skills are requested. Keep the same frontmatter, permissions and required outcomes in top-level Guided instructions and `profiles/lean/`. Link shared resources and keep the four constrained workflow definitions identical. Leave `pre-6.3/` untouched.
3. Match folder and `name`. In `SKILL.md` frontmatter use only `name` and `description` and treat `description` as the selection contract. Descriptions for automatic invocation must distinguish the request from neighbouring tasks. For skills intended for manual-only invocation, begin the description with `Manual invocation only`, identify invocation forms and make clear that task content alone must not select the skill. Ask what decision each instruction changes. Preserve sequence, permissions, useful examples, outputs, limitations and failure handling. Link resources at use. Prefer deterministic checks for stable structure.
4. After the first complete draft, apply `$rb-simplify-language` to `SKILL.md` and any agent-facing reference text. This user-owned procedure is an explicit instruction to invoke the manual-only language-review skill for the completed draft; the skill must not be selected during initial routing merely because the task is skill authoring. Preserve the intended trigger boundary, requirements, permissions, outputs, rationale, examples, and useful redundancy. If the review exposes a missing decision that would change behaviour, ask the human instead of inventing the answer.
5. Quote `display_name`, `short_description` (25–64 characters) and `default_prompt` in `agents/openai.yaml`. Mention `$<skill_name>`. Manual skills require nested `policy.allow_implicit_invocation: false`.
6. Align routing, metadata, docs, contracts and behavioural cases with changes. Explain any altered checks and preserve protections. Use `$rb-create-skill-evals` for the evaluation workflow. When simplifying, test one broad instruction at a time. Compare routing for descriptions and completed work for bodies.

## Completion check

Validate each requirement separately before syncing. Run `python3 evals/skill-routing/validate_profiles.py` in this pack. Check names, metadata, activation, post-draft review, links, placeholders, manifests and ownership of actions and failures. Distinguish validated structure from behavioural trials.

Preview only when installation or refresh is needed. Keep the same `--dest`, `--profile` and selection.

```bash
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --mode symlink --skills rb-example --dry-run
```

Substitute the actual host and name. If both agents are targets, run the command once per agent. Inspect conflicts before authorised installation without `--dry-run`. Use `--replace` only after confirming backup and replacement authority. Verify each Codex link or use the Claude installer’s `--check`. Linked edits apply directly.

Report changes, evidence, gaps, failed stages and invocation. Use `$<skill_name>` in Codex and `/<skill_name>` in Claude Code. Explain triggers for automatic invocation. In instructions for manual-only invocation, state that the skill remains inactive until explicitly invoked. Verify the handoff does not claim automatic selection for a manual-only skill. Use `$rb-working-diary` for continuity.
