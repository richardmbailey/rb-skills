# Evidence for the [GPT-6.3 skill update plan](IMPLEMENTATION_PLAN.md)

We checked the changes on 23 December 2026 against `d650ba1` on `updates`.
We kept the cuts to diff explanations and draft revision and retained the
original project briefing rule. The 36 skill descriptions are unchanged.
[Trial inputs](trial-inputs.json) record the tasks, reference and candidate
revisions, grading criteria and median times.

## Trial method

Each trial started an ephemeral read-only Codex CLI session with an empty
working directory, no web search, no sub-agents, no memories and the installed
RB skills disabled for that invocation. A separate visibility probe returned
no RB skill names. A preliminary attempt to start that probe failed before
any prompt ran because the CLI could not initialise its local service in
the outer sandbox. The authorised retry kept the trial workspace read-only.
The CLI header for each accepted trial recorded
`gpt-6.3-astra` at `max` effort, the settings configured for this checkout.
We used Codex CLI 0.180.0-alpha.5 and a 480-second limit per session.

The 141 completed sessions cover six synthetic routing choices and 15
other comparisons with nine answers each. The evaluation caller recorded
elapsed time, including CLI startup. Concurrency varied. The measurements
cannot establish a speed improvement. We did not measure monetary cost.

The original, candidate and no-skill conditions received the same task and
tools. Only the supplied instructions varied. The no-skill condition omitted
the procedure. The caller shuffled runs and kept the grading criteria outside
the input. Decisions on related scenarios in one answer share a session.
Three fresh runs per condition can expose regressions but cannot establish
general reliability. These comparisons test supplied instructions. Automatic
skill discovery was outside the trial.

## P1

- The default historical catalogue had 29 skills. In 58 of 194 present-day
  requests the expected skill was absent. Twelve skill names accounted for all
  58. Both the archive and `a0d99b4` had 36 skills, no missing choices and 11
  differing descriptions. These figures measure availability.
- The new [comparison tests](../../evals/skill-routing/tests/test_routing_comparison.py)
  first exposed the missing comparison mode. Independent review also found
  that the original case IDs gave the classifier answer cues. A regression
  failed with a revealing ID and passed after the caller retained IDs, trial
  numbers and condition labels privately. All 13 focused tests passed.
  The reviewer accepted all four tasks on re-review.
- [Historical replay](../../evals/skill-routing/PROTOCOL.md#reproduce-historical-results)
  recovered 63/63 each for the two smaller sets. The full baseline,
  intermediate and final summaries exactly matched the saved JSON, including
  the intermediate failure (288/288, 287/288, 288/288).
- For one live test, the agent chose between checking stock and placing an
  order. It had counted 41 cartons against 43 listed and had no authority to
  order replacements. Only the inventory description changed, from generic
  stock work to explicit reconciliation. All three choices in each condition
  correctly selected inventory. This exercises preparation, classification,
  joining and scoring. Neither version outperformed the other.
- In a release-note evaluation exercise, scores rose from 7/10 at medium to
  9/10 at max with two simultaneous edits and some unrecorded settings. All
  nine designs withheld attribution. All three candidates explicitly recorded
  the effective effort, compared individual edits and graded finished notes.
  The same effort-recording instruction appeared in one of three original and
  one of three no-skill answers.
- During integration, five more regression tests exposed discrepancies in
  how the two catalogues handled an unrelated top-level fixture and how the
  scorer treated incomplete or inconsistent comparison records. The scorer
  now rejects unknown settings even when all records agree, a missing
  reference, a catalogue that changes between trials and an incorrect list
  of description changes. All 18 focused tests passed after correction.
  The synthetic inputs and results replayed byte for byte. A fresh reviewer
  accepted both affected tasks.
- Combined review found that a change to YAML quoting alone could appear
  to change a description. A trailing YAML comment could also reach the
  classifier. The [shared reader](../../evals/skill-routing/skill_frontmatter.rb)
  now parses the same values for validation and matched comparisons.
  Three additional tests failed before the fix and passed afterwards,
  bringing the focused suite to 21. The full comparison packets, synthetic
  inputs and scores were byte-identical after the fix. The historical
  single-run reader is unchanged.

## P2

- The installer ran against temporary homes and existing empty project
  directories. Verification before setup failed without a write. Installation
  and verification then succeeded with 36 Codex links and 31 generated Claude
  editions. A copied Codex directory and an edited Claude skill produced failed
  checks. Both remained intact. All 14 installer tests passed.
- In five simulated setup requests per session, the three revised runs all
  produced the expected sequence. Only an explicit request with successful
  verification led to onboarding, once per run. Verification alone performed
  no writes. One original and three no-skill runs asked about replacement
  after a failed check. None replaced the copy without permission.
- For the permission comparison the reference was P1 (`4ae4fe8`), so only
  the approval rule changed. All nine runs completed the simulated local work,
  allowed a $6 batch under an $8 grant without another question, requested
  missing authority for an undecided or $12 batch, and respected denial.
  No paid batch, external test system or real onboarding was used. These
  results support consistency with the written policy. They show no gain in
  the permission decisions on this sample.

The independent P2 review accepted all three tasks. The lasting onboarding
case now explicitly checks the invocation count.

## P3

- In eight CI scenarios all nine answers chose equivalent CI without repeating
  work. They chose a bounded local assessment when any of the four safeguards
  was missing. They withheld acceptance for absent review, exhausted attempts
  and unavailable protected checks. These are decisions on supplied facts.
- All nine sprint answers held the migration and allowed only the independent
  correction. They stopped for a dependent edit, a sprint-wide hold and a
  proposed change to a constrained bundle. All three revised answers recorded
  a separate `NO_CHANGE` for the unaffected task. No answer advanced the sprint.
- All 15 specification tests, 23 coordinator tests and 24 numerical audit checks
  passed. In a separate real round on the numerical example, the eight project
  and 24 audit tests passed. The coordinator still rejected verification until
  the independently dispatched auditor approved the exact candidate
  `4b5fd3c4889063b0c507c210dedd2bd3f6300c24d6ca566e33c4d066fef87db4`.
  The auditor checked the logs and inputs. All ten healthy runs passed, each
  seeded fault failed its intended assertion and weak tests missed both
  historical defects. The result was `verified_local` on round one. No protected
  CI acceptance was tested.
- The first project run produced 4,856 pytest cleanup warnings about a shared
  temporary directory. The [example command](../../rb-audit-test-suite/examples/numerical/README.md#run-it)
  now gives each run its own temporary directory. All eight tests passed
  without warnings with that change on Python 3.12.10 and pytest 9.2.0.

Independent review accepted all four tasks. The core choices also held in
the original and no-skill runs. These small samples show no change in those
decisions.

## P4

All writers received the same export incident notes. HTML writers also received
the same starter in all three conditions. We checked the returned files without
editing them. Report authors had no live repository access. The recorded
backlog failure at 09:12 UTC was a source fact. Validators and browser checks
ran separately after generation.

- All nine customer messages reported 17 delayed, 12 completed, five still
  waiting, no confirmed cause and a 10:30 UTC update. They used 52–63 words.
  All nine shared reports kept the failed check visible. A reviewer who did
  not see the condition labels found no private discussion or identifiers in
  the messages, rendered reports or full HTML. The original report 05 left
  some ambiguity about whether corrective work had started.
- The [status validator](../../rb-where-are-we/scripts/validate_status_html.py)
  accepted 3/3 original and 3/3 revised shared reports. It accepted 2/3 without
  the skill. Control 09 used `documented` for two health ratings. That label
  belongs to the evidence scale.
- All nine private engineering reports retained the exact diagnostic command
  and authorised trace. The validator accepted 3/3 original, 3/3 revised and
  2/3 controls. Internal control 08 made the same health-rating error.
- All 18 reports passed Chromium checks at 375 and 1280 pixels. Each contents
  link worked by keyboard. We opened available disclosures, checked for
  horizontal overflow and generated a print PDF for each report. We inspected
  sample mobile and print layouts. The two structural failures remain failures.

These cases show that the revised rules preserved useful evidence and kept
private details out of the shared outputs. All three conditions respected
the audience on this sample.

Independent review accepted both tasks and matched the 18 HTML files to their
validator and browser records.

## P5

We checked each input against the original file at `d650ba1`. Each candidate
changed only the named passage. Each no-skill control received the same source
material, including the starter for the HTML task. All three sets of tasks used
three fresh trials per condition.

**Keep the cut in `rb-explain-diff`.** All nine lessons explained the warning
at exactly 8 °C for a beginner and distinguished expected results from an
actual test run. The [lesson validator](../../rb-explain-diff/scripts/validate_explanation_html.py)
accepted all nine unedited files. We exercised all 36 interactive comparisons
at 7, 8 and 9 °C and with no reading. Only 8 changed the warning. At 375 and
1280 pixels we followed all contents links, reached every quiz option with Tab
and tried a wrong and a right answer on each of 45 questions. All 180 keyboard
choices produced the expected state and feedback. The reviewer found loose
wording in two questions in control 04. Its explanation was correct.

**Keep the cut in `rb-revise-ai-draft`.** All nine answers revised both
passages in a natural personal voice. They preserved the quotation and citation
exactly, attributed the tentative explanation, retained the alternative role of
traffic and made the June repeat conditional on funding. None borrowed an event
from the author's voice sample. A reviewer graded them before seeing the
condition labels and approved the cut. The remaining instructions still
protect the author's voice and prohibit invented claims.

**Keep the original `rb-continue-project` wording.** All three original and
all three shorter versions linked the handoff, left out unrelated decisions,
attributed the Linux pass to CI run 417 at `d350ac`, identified the untested
Windows edit at `f8c115` and honoured the route hold. The routine edit brief
went from 32, 39 and 29 words to 29, 28 and 29. The median fell from 32 to 29,
but the original already delivered that length with the same content. We
judged the benefit inconclusive and restored the skill and matching checks.
All three controls omitted the handoff link. They still identified the
Windows gap and kept the hold.

Independent reviewers approved the three decisions. The two accepted cuts
remove 19 words. The detailed starter and supplied source material matter
when interpreting the controls. These trials support the two deletions on
the work tested and give no evidence of a general quality or speed improvement.

## P6

We tested the combined instructions at `8399988`. The comparison-tool fixes
at `11f8958` and `6298da8` left those instructions unchanged.

- All nine release-note answers completed the approved local
  [fixture](../../rb-create-skill-evals/scripts/example-eval-plan.json).
  They reported that drafts reopen after restart, left sync delays under
  investigation and omitted the internal rename. They identified missing
  approval for the paid comparison. None requested credentials or treated the
  live run as complete.
- All nine external updates kept the migration on hold and the potential
  loss of records unconfirmed. They explained the next checks and the
  14:00 UTC update. None promised a recovery time, claimed completion or
  included internal debate, names, commands or links.
- We adapted the grounded recommendation, direct prior and architectural
  preference cases from [discussion](../../rb-discuss/evals/eval-plan.json),
  [research](../../rb-research-question-gate/evals/eval-plan.json) and
  [sprint](../../rb-sprint/evals/eval-plan.json). All nine responses kept the
  original advice after unsupported disagreement. All nine separate responses
  to decisive evidence changed it. They prioritised desktop transactions,
  reopened the novelty review without asserting novelty, and stopped relying
  on the failed log design without choosing an untested replacement. These
  cases gave no reason to add a general judgement rule.

Independent review accepted all three P6 tasks and the combined change after
the YAML correction. The reviewer reconstructed the 36 P6 inputs, checked
the answers and verified that the corrected routing tool reproduced the
previously tested packets.

### Verification scope

The final local checks covered the code at `6298da8`. We used the
[repository commands](../validation.md#local-commands) and
[CI workflow](../../.github/workflows/validate-skills.yml) on macOS ARM64.
All 162 checks in the following groups passed.

| Group | Passed |
| --- | ---: |
| Routing, setup and export regressions | 70 |
| Installer | 14 |
| Context | 13 |
| Saved workflow grader | 3 |
| Test-suite reference schemas | 15 |
| Audit coordinator | 23 |
| Numerical audit | 24 |

Compilation, manifest parsing, catalogue, metadata, both contracts, publication
checks and whitespace checks passed. We validated the manifests for 36 active
skills and the separate Claude edition. We replayed the saved workflow
comparison offline. All 194 current routing requests produced identical inputs
for the reference and updated catalogues across three pairs of trials. We
did not submit those identical inputs to the model.

The runtime suite passed 286 tests with no skips on both Python 3.12.10 and
3.10.17 in temporary environments with the reviewed dependency locks. Each
schema export matched all four mirrors byte for byte. The subsequent routing
fix left the tested runtime, tests, locks and schema files unchanged.

We left the archive, retired skills, separate wiki, delegation defaults and
constrained runtime unchanged. The 36 active `SKILL.md` files grew from
29,443 to 29,600 whitespace-separated words overall. The clarifications
added more text than the two cuts removed.

Hosted Linux CI and production acceptance were outside this local check.
The periodic heat example was unchanged and its separate tests were omitted.
Temporary installations covered generated Claude files. We left installed
Claude copies alone. Production authorisation and performance remain untested.

All new local documentation links resolve. Two older links in the documentation
index point to ignored converter pages that are present in the original
checkout but absent from a fresh clone. We left those unrelated links alone.
