---
name: rb-sync-skills-repo
description: Use when copying, symlinking, cloning, updating, publishing, or otherwise synchronizing skill folders between a Git repository and Codex or Claude Code skill directories. For project-resource setup or discovery repair, use a setup or installation skill.
---

# RB Sync Skills Repo

Use a stable clone. Clone or update a URL or `owner/repo` with the required permissions. Before publication follow [publishing guidance](references/publishing.md) and check for secrets, personal identifiers and private files.

## Preview and apply

Select the repository root, direct skill collection or one skill. Exclude system, backup, Git, cache, runtime and output directories. Use `--skills` for a supported subset.

```bash
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --mode symlink --dry-run
```

Match the requested host. Auto prefers Codex, then Claude, with Codex fallback. Keep `--dest` and the selected `--profile guided` (default) or `--profile lean` throughout. Preserve the existing profile on refresh. For a requested switch, resolve competing discovery locations and switch all installed RB skills together. Use project-local skills only on explicit request.

Inspect actions, conflicts and paths. For verification only, report and stop. For authorised installation remove `--dry-run`. Use `--replace` only with permission to back up and replace conflicts. Verify with `--check` without replacement flags.

## Verify the selected target

Codex defaults to `$HOME/.agents/skills`. Verify links to matching sources and readable `SKILL.md` files. Linked edits apply directly. Use `--mode copy` only for standalone copies. Backups go under `DEST/.skill-backups/`. Restart only when changes are missing.

For Claude use `--agent claude` from the repository root. Updated unmodified copies go to `~/.claude/skills` by default. Protect local edits, links and foreign copies. Excluded skills require separate authorised resolution. Backups go under `DEST/.rb-claude-backups/`. Verify content and permissions. Restart Claude when its skills directory is new.
