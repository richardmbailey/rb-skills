---
name: "rb-context-tokens"
description: "Use only when the user asks for /tokens, current Codex context-window usage, latest-call input tokens, or active-session token counts. Read session token-count events and report measured values."
---

# /tokens - report current Codex context token usage

Alias: `/rb:tokens`

## Purpose

Use this skill when the human asks how many tokens the current Codex chat window is using, how much context is left, or what the last model call consumed.

## Procedure

Set `reporter` to the first available path in this order:

1. [The bundled reporter](scripts/report_context_tokens.py) relative to this skill directory.
2. `rb-context-tokens/scripts/report_context_tokens.py` in the configured Codex skills directory.
3. `$HOME/.agents/skills/rb-context-tokens/scripts/report_context_tokens.py`.

```bash
python3 "$reporter"
```

Append `--session /path/to/session.jsonl` if the user supplies a file or the host
identifies the current session file. Otherwise, the reporter selects the most
recently modified `~/.codex/sessions/**/*.jsonl` file with user session metadata.
If none has that metadata, it falls back to the most recently modified `.jsonl` file.
Both outputs expose the selection method. Automatic selection leaves the file's
association with the current chat unverified.

## Output

Report the session file and how it was selected. Unless the host or user
established that it belongs to this chat, describe the measurements as belonging
to the selected file and state that the chat association is unverified. If no
session file is available or a read error occurs, report that specific problem.
Do not treat it as a readable file with no events. If the
latest `token_count` event has a timestamp, report it.

- If the latest event has a usable input token count, report current input tokens, cached input tokens, the model context window, the percentage used, and last-call output, reasoning output, and total tokens. Mark missing fields as unknown.
- If the latest event lacks a usable input token count, say that current context usage is unavailable. Report any requested fields that the same event still provides, such as its output tokens.
- If the reporter shows a last recorded measurement, report its input token count and any other requested fields from that measurement. Include its own timestamp when available.
- If `token_count` events exist and the reporter found no usable measurement, say that no earlier measurement is available.
- If the file has no `token_count` event, report that no event was found.

## Required behaviour

Use measured input tokens for the headline context-window usage. Total tokens include the model's reply and can decrease after shorter replies. Do not estimate token counts from transcript text.
