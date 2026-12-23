# Locating a pack and choosing host options

The script checks `--pack-root`, `RB_AGENT_SKILLS_PACK`, source ancestors, linked global skills, working and target directories and nearby `rb-skills` or legacy `_rb-agent-skills` clones. If discovery fails, ask for the source or set the variable to a known clone. For generated Claude editions, recover the source from `.rb-claude-install.json` and execute the source script with the original target.

```bash
python3 rb-install-skills/scripts/install_skills.py --target /path/to/project --agent claude --pack-root /path/to/rb-skills --dest "$HOME/.claude/skills" --check
```

Supply the clone root for either profile. Use `--profile guided` for detailed instructions or `--profile lean` for shorter instructions, including during verification. Legacy packs do not accept this option.

For flat packs, Codex prefers a directory already linked to the source. If only one location contains stale copies or broken links, the checker reports them there. If both have matching links or both contain only conflicts, select the intended location with `--dest`.

A flat Claude setup adds a missing `CLAUDE.md` bridge automatically. Add `--claude` on other targets or `--cursor` only on request. The latter requires `.cursor/rules/rb-workflow.mdc`. Codex uses `AGENTS.md` unless configured to recognise another fallback such as `CODEX.md`.

The legacy pack has `skills/` and root `scripts/` helpers for project resources. Use its installer only for authorised legacy setup. Report that read-only verification is unsupported there. Do not substitute an installation for a check.
