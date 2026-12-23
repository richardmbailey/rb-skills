# Maintaining Guided and Lean

The [installer](../docs/installation.md#choose-an-instruction-profile) selects one instruction profile for a host. **Guided** uses the top-level skill directories. **Lean** uses [lean/](lean/) and gives the model more discretion over the steps it takes. The choice is independent of the model name and the Codex or Claude Code host.

## Edit a skill

1. Start with the top-level skill. Keep its name, selection boundary, authority, safety obligations, acceptance criteria and failure behaviour in both editions. Keep the YAML frontmatter byte-identical. In Lean, remove routine explanation and repeated guidance. Preserve examples that prevent concrete mistakes.
2. In `profiles/lean/rb-name/`, keep only `SKILL.md` as a regular file. Each other resource is a relative link to the same entry in the top-level skill. For example, `profiles/lean/rb-diagnose/agents` points to `../../../rb-diagnose/agents`. Edit the canonical resource once. Add or remove its corresponding link when the skill layout changes.
3. The policy, low-level planning, safety assessment and constrained execution skills share their complete directories. Their links point to `../../rb-name`. Change these controls only at their canonical source.
4. When adding a skill, classify it in the [Claude compatibility list](../platforms/claude/profile.json). The Claude generator combines the selected instructions with shared resources and its host rules. The Claude delegation override applies in either profile.
5. Run the [repository checks](../docs/validation.md). The following checks cover both instruction sets and the public installation paths.

```bash
python3 evals/skill-routing/validate_instruction_contracts.py evals/skill-routing/instruction-contracts.json
python3 evals/skill-routing/validate_consistency_contracts.py evals/skill-routing/consistency-contracts.json
python3 evals/skill-routing/validate_profiles.py
ruby evals/skill-routing/validate_skill_metadata.rb
ruby evals/skill-routing/validate_skill_metadata.rb profiles/lean
python3 -m unittest discover -s evals/skill-routing/tests -p 'test_instruction_profiles.py'
```

The checks compare catalogue coverage, frontmatter, links, shared requirements and installed files. They cannot establish model performance or semantic equivalence. The [pre-6.3 archive](../pre-6.3/) remains unchanged for recovery. Maintain both active profiles here.
