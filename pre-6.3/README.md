# RB skills before GPT-6.3

This archive preserves the 36 active skill directories and the Claude Code
profile, installer and skill override from commit
`00b0c0c35612e62aabdf0e5fdec5851aaa6874d1` on 12 December 2026.
It includes all Git-tracked files in those directories.

Keep these copies unchanged for comparison and recovery. Make future edits
in the top-level `rb-*` directories and the live `platforms/claude/` directory.
Run normal skill sync from the repository root so it uses the live versions.

To compare a skill with its archived version, run this from the repository root.

```sh
git diff --no-index -- pre-6.3/rb-sprint/SKILL.md rb-sprint/SKILL.md
```

Use the source commit above for matching repository-wide instructions,
evaluation cases and CI configuration. The four wiki skills live in the
separate `rb-wiki` repository.
