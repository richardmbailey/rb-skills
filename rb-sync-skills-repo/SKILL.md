---
name: rb-sync-skills-repo
description: Use when copying, symlinking, cloning, updating, publishing, or otherwise synchronizing skill folders between a Git repository and Codex or Claude Code skill directories. For project-resource setup or discovery repair, use a setup or installation skill.
---

# RB Sync Skills Repo

Use a stable local clone as the source. For a URL or `owner/repo`, clone or update it with the required permissions. For publication, follow [publishing guidance](references/publishing.md) and check for secrets, personal identifiers and private files before committing or publishing.

## Preview and apply

For this pack, run from the clone root. Use `--profile guided` by default for a new installation or `--profile lean` for shorter instructions. Preserve existing profile choices. To switch, include every installed RB skill and resolve any competing discovery roots first. Keep the same profile, agent, mode, destination and selection through verification.

1. Select the directory whose direct children contain `SKILL.md`, or a single skill directory. Exclude `.system`, `.git`, `.rb-agent-global-backups`, `output`, `codex-primary-runtime`, caches and generated files. Use `--skills name-a name-b` for a supported subset.
2. Match the requested host and destination. Auto-detection prefers Codex, then Claude Code, and defaults to Codex if neither is detected. Codex defaults to `$HOME/.agents/skills` and Claude Code to `~/.claude/skills`. Pass an established or explicit destination with `--dest`. Use repository-local `.agents/skills` only on explicit request.
3. From the source repository, adapt this preview to the selected source, host and destination.

```bash
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --mode symlink --dry-run
```

4. Inspect the exact actions and paths. For verification only, report and stop. For authorised installation, repeat the preview command without `--dry-run`. Use `--replace` only with permission to back up and replace the conflicting destinations.

## Verify the selected target

Use the sync command with `--check` instead of `--dry-run`, omitting `--replace`. For this pack a conflict stops the installation before any skill is replaced.

- **Codex and generic repositories.** Prefer symlinks to the stable clone. Use `--mode copy` for an explicitly standalone installation. Existing destinations are preserved by default. Verify each link resolves to the matching source with a readable `SKILL.md`. A correct existing link already exposes source edits. Replacement moves the old entry to `DEST/.skill-backups/<skill-name>-<timestamp>-<uuid>`. Codex detects skill changes automatically. Ask the user to restart only when a new or changed skill does not appear.
- **RB pack for Claude Code.** Run from the source repository with `--agent claude`. Regardless of mode the installer generates supported editions and refreshes unmodified copies. Modified or foreign copies and links require authorised replacement. Backups go to `DEST/.rb-claude-backups/<skill-name>-<uuid>`. Excluded legacy skills block even replacement. Inspect them and obtain authority before moving them. Check actual content and permissions with `python3 platforms/claude/install.py . --check` and the same `--dest`. Restart Claude Code if its top-level skills directory was newly created.
