---
name: "rb-setup-local-agent-skills"
description: "Use when an existing RB skill installation or project-resource setup is incomplete, stale, or undiscoverable and needs verification or repair, including AGENTS.md, CONTEXT.md, and skill discovery. Do not use for normal onboarding or repository synchronization alone."
---

# RB Setup Local Agent Skills

## Diagnose the reported gap

Identify the installed profile from the Codex link target or Claude marker. Keep `--profile guided` or `--profile lean` consistent. Verify actual contents when the edition is unclear. A repair does not authorise a profile switch.

1. Identify the host, project and actual skills directory. Codex defaults to `$HOME/.agents/skills`. Check the established destination, including `$HOME/.codex/skills` or a requested project-local `.agents/skills`. Claude Code defaults to `~/.claude/skills`. Use the same explicit `--dest` throughout.
2. Locate the current flat `rb-skills` source repo from `RB_AGENT_SKILLS_PACK`, ancestors, sibling clones, installed symlink targets or the Claude `.rb-claude-install.json` marker. If only a legacy pack exists, follow [legacy checks](references/legacy-pack.md).
3. From the source, preview the affected skills with `python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --dry-run`. Select the actual host and destination. Verify required Codex links and readable `SKILL.md` files, or use `python3 platforms/claude/install.py . --check` for Claude contents and permissions. Report unrelated personal skills only if they interfere with discovery.
4. Check project instructions, `CONTEXT.md`, entry points and relevant resources against the reported gap. Read existing instructions before repair. Legacy `.rb-agent/` holds resources, never project skills. For a full setup check use `$rb-install-skills` with `--check`. Consult `$rb-working-diary` only if prior setup decisions matter.

## Limit changes to the request

- For verification only, report the evidence and stop without writes.
- For an explicitly requested repair, restore only the authorised missing resource from its source template or documented minimal content. Preserve existing files and leave unknown scientific assumptions open. Do not run a full installer to repair one file. For a missing skill link, preview and sync only the named skill with `$rb-sync-skills-repo` when authorised. Stop on conflicts, uncertain ownership or destructive changes.
- Repeat the affected checks. Report the source, host, destination, discovery and resource state, exact check results, changes and remaining gaps. Do not write product code or start onboarding. Recommend `$rb-start-project` only when setup is healthy.
