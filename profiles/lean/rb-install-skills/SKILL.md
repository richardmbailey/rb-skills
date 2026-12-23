---
name: "rb-install-skills"
description: "Install or verify the full RB setup, including project resources. Onboard only on request. For skills alone use $rb-sync-skills-repo. For targeted repair use $rb-setup-local-agent-skills."
---

# RB Install Skills

Use the existing target repository, defaulting to the original working directory. Ask for a missing or ambiguous target. Never create it or install skills inside it. For global skills alone use `$rb-sync-skills-repo`.

From the stable source run

```bash
python3 rb-install-skills/scripts/install_skills.py --target /path/to/project --agent codex --check
```

Keep the same `--target`, `--agent`, `--pack-root`, `--profile` and explicit or established `--dest`. Use the requested host. Auto prefers Codex. Resolve competing locations first. Use `--profile guided` by default for new installations. Preserve an existing Lean selection with `--profile lean`. Legacy packs have no profiles. See [pack discovery and host options](references/pack-discovery.md).

A verification request does not authorise installation, repair, or onboarding. Report and stop.

For authorised setup omit `--check`, then check again. Require permission for `--force` on project resources or `--replace-skills` to back up and replace conflicts. Otherwise preserve copies, conflicting links and foreign or modified Claude editions.

Flat setup requires readable `AGENTS.md` and `CONTEXT.md`, required host files and no project-local `.rb-agent/skills`. Check every Codex link against the selected profile and readable `SKILL.md`. Verify Claude contents and modes beyond the marker.

Report global skills, project resources and visibility separately. If verification fails, report the command and remaining gap, then stop. Continue to `$rb-start-project` only if requested and verification succeeded.
