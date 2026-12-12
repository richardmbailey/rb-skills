# Publishing a skills repository

When helping the user prepare a skills repo, recommend this shape:

```text
repo-root/
  rb-example-skill/
    SKILL.md
    agents/openai.yaml
    scripts/
    references/
    assets/
  another-skill/
    SKILL.md
```

Add a repository `.gitignore` that excludes local-only material:

```gitignore
.DS_Store
__pycache__/
*.pyc
.env
.env.*
.system/
.rb-agent-global-backups/
output/
codex-primary-runtime/
```

Keep private account IDs, tokens, local paths, and institution-specific confidential material out of any public repo.
