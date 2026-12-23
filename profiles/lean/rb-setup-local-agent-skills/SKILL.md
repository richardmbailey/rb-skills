---
name: "rb-setup-local-agent-skills"
description: "Use when an existing RB skill installation or project-resource setup is incomplete, stale, or undiscoverable and needs verification or repair, including AGENTS.md, CONTEXT.md, and skill discovery. Do not use for normal onboarding or repository synchronization alone."
---

# RB Setup Local Agent Skills

Identify the host, project, profile and actual directory. Codex defaults to `$HOME/.agents/skills`. Check established `$HOME/.codex/skills` and requested project-local destinations. Claude defaults to `~/.claude/skills`. Identify the profile from the Codex link or Claude marker. Check actual contents if unclear. Keep `--dest` and `--profile guided` or `--profile lean` consistent. Repair does not authorise switching profiles.

Locate the current flat `rb-skills` source repo from `RB_AGENT_SKILLS_PACK`, ancestors, sibling clones, symlink targets or the Claude `.rb-claude-install.json` source. For legacy packs use [legacy checks](references/legacy-pack.md). Keep `.rb-agent/` for resources only.

Preview affected links with `python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --dry-run` using the chosen host and profile. Check Codex targets and readable `SKILL.md`, or use `python3 platforms/claude/install.py . --check` for generated contents and permissions. Mention unrelated skills only for discovery conflicts.

Check instructions, `CONTEXT.md`, entry points and resources against the gap. Use `$rb-install-skills` with `--check` for full verification and `$rb-working-diary` only for relevant prior decisions.

For verification only, report the evidence and stop without writes.

For requested repair, restore only the authorised missing resource from its template or documented minimum. Preserve files and unknown scientific assumptions. For one missing link preview and sync only that skill with `$rb-sync-skills-repo`. Avoid full installation. Stop on conflicts, unclear ownership or destructive changes.

Repeat the affected checks. Report source, host, profile, destination, discovery, resources, checks, changes and unresolved gaps. No product edits or onboarding. Recommend `$rb-start-project` only after successful verification.
