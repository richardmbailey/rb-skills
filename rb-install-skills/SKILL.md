---
name: "rb-install-skills"
description: "Install or verify the full RB setup, including project resources. Onboard only on request. For skills alone use $rb-sync-skills-repo. For targeted repair use $rb-setup-local-agent-skills."
---

# RB Install Skills

## Choose the requested action

- **Verify only.** Run the command below with `--check`, report gaps or failure and stop. A verification request does not authorise installation, repair, or onboarding.
- **Set up.** Install global skills and missing project resources. If the user wants global skills alone, use `$rb-sync-skills-repo`.
- **Onboard after setup.** Continue to `$rb-start-project` only if requested and verification succeeded.

## Run from the source pack

Confirm the existing target repository before changing directories. Default to the original working directory. Ask if missing or ambiguous. Do not create the project or install skills inside it.

```bash
python3 rb-install-skills/scripts/install_skills.py --target /path/to/project --agent codex --check
```

Use the requested host. Auto-detection prefers Codex to Claude Code. Keep the same `--target`, `--agent`, `--pack-root` and established or explicit `--dest` throughout. Resolve ambiguous Codex destinations before continuing. For missing sources, legacy packs, Claude or optional host files, consult [pack discovery and host options](references/pack-discovery.md).

Use the same `--profile guided` (default) or `--profile lean` for installation and verification. Preserve an existing profile unless a switch is requested. Legacy packs do not accept this flag.

For authorised setup, omit `--check`. Use `--force` only for authorised replacement of managed project resources. Use `--replace-skills` only with permission to back up and replace global conflicts. Preserve copied directories, conflicting links and modified or foreign Claude editions otherwise.

## Verify and report

Run the check after installation. The flat setup requires readable `AGENTS.md` and `CONTEXT.md`, any required host files and no new `.rb-agent/skills`. Verify every Codex symlink resolves to the matching profile source with a readable `SKILL.md`. For Claude, verify generated contents and permissions with the installer’s `--check`. A marker alone is insufficient.

Report global skills, project resources and visibility separately. If verification fails, report the command and remaining gap, then stop.
