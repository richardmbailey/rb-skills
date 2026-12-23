# Skill routing evaluation

To test a description change, compare what the model selects from the same set
of skills before and after the edit. These packets expose descriptions only.
Test completed work separately when changing a skill body.

## Prepare a matched comparison

From the repository root, record the pre-edit commit before editing. Use the
model and effective reasoning effort from the target deployment. The settings
below are an example.

```bash
reference=$(git rev-parse HEAD)
# Edit one description in an isolated copy or worktree.
dir=evals/skill-routing
run="$dir/packets/wording-01"
python3 "$dir/build_trial_packets.py" "$dir/eval-plan.json" \
  --reference "$reference" --model gpt-6.3-astra --effort max --output "$run"
```

Use a new output directory for each comparison. For a separate candidate copy
pass `--repo PATH` and `--baseline-repo GIT_CHECKOUT`. Both sides use active
top-level `rb-*/SKILL.md` files. Matched comparisons require Ruby and use the
[metadata validator's YAML reader](skill_frontmatter.rb). Only parsed names
and descriptions enter the catalogue. One expanded manifest supplies all
prompts and trial numbers to both conditions. The command lists
duplicate IDs or skill names, added or removed skills and unavailable expected
choices before writing any packets. A successful run records the resolved
commit, changed descriptions, settings and input digests in `comparison.json`.
Inspect the changes before running the classifier. When several descriptions
change together, the comparison can only measure their joint effect.

## Run each request independently

Keep the manifest, receipt, grading rules, other answers and earlier runs away
from the classifier. Give each fresh session just one line from a packet file
and the same instruction below. Use the same host, tools, limits and scorer.

```text
Choose the single skill that best matches the request using only the supplied names and descriptions. Choose clarify if essential information is missing or no_skill if none applies. Return one JSON object following response_schema. Do not invoke a skill or solve the task.
```

Some case IDs reveal the expected answer. The caller keeps the filenames,
paths and receipt private. For line number `i` (starting at zero), the caller
attaches `case_id` from `comparison.json` at `case_ids[i]` and `condition` and
integer `trial` from `<condition>-trial-<trial>.jsonl`. It adds the actual `model`, `reasoning_effort` and `packet_sha256` to each
result, then stores it as one JSON line. For the digest use the exact input
line in bytes without its line ending, for example
`hashlib.sha256(line.rstrip(b"\r\n")).hexdigest()`. Keep settings the host
cannot confirm marked unknown. Never substitute the requested settings for
unobserved ones. Keep raw failures, even when a later trial succeeds.

## Score both conditions

```bash
python3 "$dir/score_results.py" "$dir/eval-plan.json" "$run"/answers-*.jsonl \
  --comparison "$run" --output "$run/summary.json"
```

Use the separate counts under `comparison.by_condition`. The scorer checks
the resolved reference format, original manifest and packet files, every
required result, effective settings and each result's packet digest. It also
checks that each condition uses one consistent catalogue and recomputes the
list of changed descriptions. Missing, changed, duplicate or unmatched
evidence prevents a matched report. These checks depend on accurate caller
records. They cannot prove what a remote model actually received.
Inspect each failure against the original request. A valid report with failed
cases returns exit code 1. Do not discard a case to improve the score.

## Reproduce historical results

Historical packets expose trial and case labels. The single-run interface reads `baseline_commit` from the input manifest
or the working tree for `revised`. Keep these raw scores separate from matched
wording comparisons. The original `9875708` catalogue predates several skills.

```bash
python3 "$dir/build_trial_packets.py" "$dir/eval-plan.json" \
  --condition baseline --trial 1 --output "$dir/packets/baseline-trial-1.jsonl"
```

For the [July 2026 report](results/2026-07-15-routing-evaluation.md), use the
manifest and family files from `91c1cd3`. The full suite has 96 requests. The
earlier 21-request suite used the inline cases alone. To replay the final
full-suite results in a checkout with that history, run from the root.

```bash
dir=evals/skill-routing
history=$(mktemp -d)
git archive 91c1cd3 "$dir/eval-plan.json" "$dir/cases" | tar -x -C "$history"
python3 "$dir/score_results.py" "$history/$dir/eval-plan.json" \
  "$dir"/results/raw/revised-final-trial-*.jsonl
```
