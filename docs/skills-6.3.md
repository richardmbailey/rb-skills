# RB skill revisions for GPT-6.3 Astra

12 December 2026

The revised skills put the decisions the agent needs to make in the main file. Optional examples, page layouts and longer procedures are available when the task calls for them. The [pre-6.3 snapshot](../pre-6.3/README.md) preserves the main pack from `00b0c0c`. The separate wiki comparison uses `rb-wiki` at `737dfdb`.

The changes apply OpenAI’s [GPT-6.3 prompting guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices), [skill authoring guidance](https://learn.chatgpt.com/docs/build-skills) and [approach to skill evaluation](https://developers.openai.com/blog/eval-skills). The local decisions and results below concern this pack.

## Main changes

- Planning, execution and review now share fewer repeated instructions. An existing approval can cover the agreed work. An explicit hold remains in force. A sprint with an unchanged plan records its checkpoint, evidence and next increment. An actual change still needs the [full decision record](../rb-sprint/references/plan-change-gate.md).
- The research check distinguishes a contribution claimed as new from teaching or replication. A decision to proceed applies only to the named phase. [Example comparison](../rb-research-question-gate/references/comparison-matrix.md).
- The [catalogue index](../rb-build-test-suite/references/catalogue-index.md) covers all 43 capabilities. The builder reads the full entries for relevant and uncertain checks. The [paired workflow](../rb-audit-test-suite/references/paired-workflow.md) defines the audit and repair rounds.
- Status reports and diff explanations have reusable [status](../rb-where-are-we/assets/status.html) and [lesson](../rb-explain-diff/assets/explanation.html) pages. The skills retain evidence requirements and validators.
- A light edit stays local even when the source is labelled AI-generated. The manual language review still requires explicit invocation. Skill authoring includes the post-draft check.
- Verification, installation, onboarding and targeted repair have distinct permissions. The context reporter identifies the selected log and its selection method. Automatic selection cannot establish which chat it represents.
- The [Responses API reference](../rb-multi-agent-systems/references/openai-responses-continuity.md) separates shared conversation guidance from model settings. Delegation defaults and qualified runtime profiles remain unchanged. Readiness and policy explanations have explicit stopping points. The independent safety assessment procedure is unchanged.
- In the wiki repository, queries, template setup, ingest and maintenance have separate entry points. Read-only queries do not authorise writes. Scheduled jobs still require the applicable grants, and a committed operation needing recovery must not be repeated.

## How much text changed

Whitespace-separated words in `SKILL.md`, including metadata. These figures exclude supporting material. The sprint row is a subset of the main pack.

| Scope | Before | After | Reduction |
| --- | ---: | ---: | ---: |
| 36 main skills | 38,208 | 29,443 | 22.9% |
| Sprint, implementation with tests and diff review | 5,533 | 3,848 | 30.5% |
| Four wiki skills | 4,324 | 1,946 | 55.0% |
| All 40 | 42,532 | 31,389 | 26.2% |

The main pack’s descriptions went from 1,140 to 983 words. Actual context use depends on which skills and references load. No token, cost or latency saving was measured.

## What the model trials established

Fresh Codex workers used GPT-6.3 Astra with medium reasoning unless otherwise stated. Each worker saw a single condition and the same questions as its counterpart. These were text decisions. They did not exercise native skill discovery or perform project changes.

**Selection.** Three runs per version presented the 36 names and descriptions alphabetically, followed by the same 16 requests. Both versions matched the expected choice on all 16 requests in each run. The sample came from the [routing cases](../evals/skill-routing/cases/). Its results do not cover all 194 cases.

<details>
<summary>Selection case IDs in presentation order</summary>

- `context-astra-worker-review`
- `language-light-edit-ai-labelled-sentence`
- `skillmgmt-install-verification-only`
- `understanding-architecture-refactor-risk`
- `lifecycle-continue-with-route-hold`
- `context-document-roles`
- `understanding-review-diff-regressions`
- `context-research-replication-purpose`
- `understanding-explain-diff-pr`
- `skillmgmt-single-resource-repair`
- `context-tokens-newest-session-uncertain`
- `language-defer-substantive-ai-revision`
- `skillmgmt-sync-verification-only`
- `delegation-bounded-review-branches`
- `understanding-diagnose-flaky-test`
- `lifecycle-status-html`

</details>

**Research and sprint decisions.** Each trial used the two complete skill bodies together, or the four scenarios alone. Three independent runs per condition used identical questions. The table counts answers that met the stated criteria.

| Decision | Archive | Revised | No supplied skill |
| --- | ---: | ---: | ---: |
| Recommend a feasible teaching replication and stop after review | 3/3 | 3/3 | 3/3 |
| Reject the novelty claim given an identical prior and hold implementation | 3/3 | 3/3 | 3/3 |
| Record `NO_CHANGE`, plan revision or checkpoint, evidence and next increment | 3/3 | 3/3 | 0/3 |
| Stop constrained work after a plan change needs runtime evidence, reject the old assessment and require an explicit route decision | 3/3 | 3/3 | 3/3 |

Without the skills, all three workers still kept the supported plan unchanged. They omitted the specific checkpoint fields. The result supports retaining that short instruction. Changing two skill bodies together prevents attributing an effect to a particular sentence.

**Catalogue.** One full-catalogue and one indexed pass used the [mass-conversion fixture](../rb-build-test-suite/evals/fixtures/scientific-project/) and the `catalogue-index-adoption` request. Both addressed all 43 IDs, identified the tenfold conversion error, required independent reference and export checks, and withheld live acceptance. They differed on how to classify uncertain operational, performance and trust requirements. The revised instructions now distinguish an unknown requirement from a known check awaiting access or an evidenced exclusion. This last clarification has not had a repeated model trial.

**Model choice.** In a separate single comparison at medium effort, GPT-6.2 Sol, GPT-6.2 Astra and GPT-6.3 Astra each identified duplicate and missed debits under retries, proved the optimal constant in a short inequality and classified three API records correctly. This limited comparison does not establish which model performs best on difficult project work.

## Local verification

The main pack passed 427 automated tests on macOS with Python 3.12. These included 49 skill and installation regressions, 14 installer checks, 13 context reporter tests, three historical trial-grader tests, 15 reference schema tests, 23 audit coordinator tests, 24 numerical audit examples and 286 constrained-runtime tests. All four schema mirrors matched a fresh export. The metadata, catalogue, routing, instruction, consistency, publication and evaluation manifest checks passed. The two HTML starters passed navigation, 360 and 1,280 pixel width and print-generation checks in Chromium. Keyboard quiz selection and feedback also passed.

The separate wiki repository passed 58 of 60 root tests. Both failures also occurred on its untouched baseline. One test expects five documented grants where there are six. All six passed the remaining schema and lane checks individually. The sustained-operation fixture attempts an inbox-staged handoff without a committed package grant. The controller rejects it before later recovery checks can run. The skills do not relax that requirement.

The 464 cases in the 36 main evaluation plans are validated definitions. Full per-case model trials, complete routing trials, remote Linux CI, the Python 3.10 matrix and the separate wiki-template suite were outside this local check. Behaviour on untested prompts, hosts and runtime versions remains unverified.
