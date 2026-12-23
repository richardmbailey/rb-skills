# Install and verify RB skills

Follow the [installation commands](../README.md#install) from a stable local clone. To have Codex install the pack, open that clone and ask it to follow the installation and verification steps in `AGENTS.md` and this guide. Specify whether you want project setup as well.

## Choose an instruction profile

Guided uses the detailed procedures in the top-level skills. Lean uses the shorter [instruction files](../profiles/lean) and the same resources through relative links. Use a Git checkout with symlink support for Lean. The four constrained execution skills share their complete definitions. The two profiles have identical selection metadata. Choose by how much guidance the model needs, independently of the host.

For a new Lean installation in Codex, run these from the clone root. Use `--profile guided` for the detailed edition. Keep the same agent, destination, mode and skill selection for all three commands.

```bash
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --profile lean --mode symlink --dry-run
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --profile lean --mode symlink
python3 rb-sync-skills-repo/scripts/sync_skills_repo.py . --agent codex --profile lean --mode symlink --check
```

For Claude Code, substitute `--agent claude` and omit `--mode symlink`. The adapter generates real files and retains Claude's own delegation procedure. For a local model, choose the installer for the host that runs it. If the host accepts standalone Codex-format skill directories, use `--mode copy --dest /path/to/skills` for a separate export. Host-specific tools and permissions still apply.

### Switch an existing installation

1. Check the current profile and locate any duplicate discovery roots. Choose one set of skills per session. For concurrent models use separate destinations and configure each host to see only its own directory. Never add both trees to the same search path.
2. Preview the new profile for **all installed pack skills together**. Include `--skills` with all installed names if you use a subset. For Codex, add `--replace` to the preview and install commands only when backup and replacement are authorised. For Claude, clean generated copies can switch directly. Review changed or unowned copies before authorising replacement.
3. Check the new profile without `--replace`. To switch back, repeat with the other profile. Specify the existing profile explicitly on refresh, especially after pulling changes to a standalone copy. If another directory, unrecognised copy or partial switch blocks installation, inspect the reported entry before resolving it. The installer leaves the other directory untouched. If another installation is in progress, wait for it to finish, then preview again.

Skills-only commands leave project resources alone. Use the same profile flag with the full project installer, including `--check`. Legacy packs do not support profiles.

## Choose the destination

- Codex defaults to `$HOME/.agents/skills`. For an established location such as `$HOME/.codex/skills`, use `--dest` consistently. Choose one destination per host. Use a project-local directory only when explicitly requested.
- Claude Code defaults to `$HOME/.claude/skills`. Follow the [Claude guide](claude-code-compatibility.md) for generated copies and exclusions.
- To install selected skills, add `--skills rb-start-project rb-diagnose rb-implement-with-tests` with your chosen names to the preview and installation commands. For Claude, also apply the same selection to its check command.
- Codex symlinks depend on the clone remaining in place. Use `--mode copy` for a standalone copy and repeat the sync when updating it.

## Resolve conflicts

A skipped path can be an old copy or a link to another clone. Inspect it before changing anything. With permission to replace the affected entries, limit the selection to them and repeat the preview and installation with `--replace`. The installer keeps Codex backups in `.skill-backups/` and Claude backups in `.rb-claude-backups/` under the destination. Inspect renamed or removed skills separately.

## Verify the Codex links

Run the sync command with `--check` instead of `--dry-run` to verify the selected links or standalone copies. For a separate read-only link check from the clone root, the script below defaults to Guided. Set `RB_SKILL_PROFILE=lean` for Lean. If you installed a subset, restrict `skills` to that selection. For a custom destination, set `RB_SKILL_DEST` to the same directory used with `--dest`.

```bash
python3 - <<'PY'
import os
from pathlib import Path

root = Path.cwd().resolve()
profile = os.environ.get("RB_SKILL_PROFILE", "guided")
if profile not in {"guided", "lean"}:
    raise SystemExit("Expected guided or lean.")
selected = root / "profiles/lean" if profile == "lean" else root
destination = Path(os.environ.get("RB_SKILL_DEST", "~/.agents/skills")).expanduser()
skills = sorted(selected / p.name for p in root.glob("rb-*") if p.is_dir() and (p / "SKILL.md").is_file())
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
