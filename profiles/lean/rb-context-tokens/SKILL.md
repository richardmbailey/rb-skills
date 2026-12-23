---
name: "rb-context-tokens"
description: "Use only when the user asks for /tokens, current Codex context-window usage, latest-call input tokens, or active-session token counts. Read session token-count events and report measured values."
---

# /tokens — current Codex context usage

Alias `/rb:tokens`. Run `python3 "$reporter"`. Use the first available reporter.

1. [Bundled reporter](scripts/report_context_tokens.py) relative to this skill.
2. `rb-context-tokens/scripts/report_context_tokens.py` under the configured Codex skills directory.
3. `$HOME/.agents/skills/rb-context-tokens/scripts/report_context_tokens.py`.

Pass `--session /path/to/session.jsonl` for a host- or user-identified session. Otherwise the reporter selects the newest modified `~/.codex/sessions/**/*.jsonl` with user session metadata, falling back to the newest JSONL. Both outputs expose the selection method.

Name the file and method. Automatic selection leaves its association with the current chat unverified. State that uncertainty unless the user or host confirmed the match.

Report missing files and read errors specifically. For a readable log without `token_count` events, report that no event was found. Otherwise give the latest event’s timestamp when available.

- Lead with measured input tokens, window size and percentage used. Include cached input and last-call output, reasoning output and total tokens. Mark missing fields unknown. Never estimate from transcript text or substitute totals that include the reply.
- Without usable latest input, say current context usage is unavailable. Give requested fields still present. Report the last recorded measurement separately with its input and other requested fields. Include its own timestamp when available. If none exists, say so.
