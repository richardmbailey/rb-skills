# Install and verify RB skills

Follow the [installation commands](../README.md#install) from a stable local clone. To have Codex install the pack, open that clone and ask it to follow the installation and verification steps in `AGENTS.md` and this guide. Specify whether you want project setup as well.

## Choose the destination

- Codex defaults to `$HOME/.agents/skills`. For an established location such as `$HOME/.codex/skills`, use `--dest` consistently. Choose one destination per host. Use a project-local directory only when explicitly requested.
- Claude Code defaults to `$HOME/.claude/skills`. Follow the [Claude guide](claude-code-compatibility.md) for generated copies and exclusions.
- To install selected skills, add `--skills rb-start-project rb-diagnose rb-implement-with-tests` with your chosen names to the preview and installation commands. For Claude, also apply the same selection to its check command.
- Codex symlinks depend on the clone remaining in place. Use `--mode copy` for a standalone copy and repeat the sync when updating it.

## Resolve conflicts

A skipped path can be an old copy or a link to another clone. Inspect it before changing anything. With permission to replace the affected entries, limit the selection to them and repeat the preview and installation with `--replace`. The installer keeps Codex backups in `.skill-backups/` and Claude backups in `.rb-claude-backups/` under the destination. Inspect renamed or removed skills separately.

## Verify the Codex links

Run this read-only check from the clone root. If you installed a subset, restrict `skills` to that selection. For a custom destination, set `RB_SKILL_DEST` to the same directory used with `--dest`.

```bash
python3 - <<'PY'
import os
from pathlib import Path

root = Path.cwd().resolve()
destination = Path(os.environ.get("RB_SKILL_DEST", "~/.agents/skills")).expanduser()
skills = sorted(p for p in root.glob("rb-*") if p.is_dir() and (p / "SKILL.md").is_file())
if not skills:
    raise SystemExit("No active skills found; run from the rb-skills clone root.")
errors = []
for source in skills:
    link = destination / source.name
    if not link.is_symlink() or link.resolve() != source.resolve():
        errors.append(f"{source.name}: missing or incorrect repository symlink")
    elif not (link / "SKILL.md").is_file() or not os.access(link / "SKILL.md", os.R_OK):
        errors.append(f"{source.name}: SKILL.md is missing or unreadable")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Verified {len(skills)} repository symlinks in {destination}")
PY
```

Codex detects skill changes automatically. Restart only when a new or changed skill does not appear.

## Project resources

To verify a full project setup, check the global installation and the project's readable `AGENTS.md` and `CONTEXT.md` together. This command reports gaps and leaves the files in place. Pass `--dest` if you chose a custom skills directory. For Claude, use `--agent claude` to check its generated skills and the project's `CLAUDE.md`.

```bash
python3 rb-install-skills/scripts/install_skills.py --check --agent codex \
  --pack-root "$PWD" --target /path/to/project
```

Omit `--check` only when you want to install the pack and create missing resources. For an existing setup that needs one repair, use [rb-setup-local-agent-skills](../rb-setup-local-agent-skills/SKILL.md). Begin project onboarding separately when requested.
