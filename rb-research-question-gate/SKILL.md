---
name: "rb-research-question-gate"
description: "Use to assess a research premise, hypothesis, algorithm, novelty claim or replication before planning or coding. Exclude implementing an agreed method."
---

# RB Research Question Gate

Decide whether a research idea is already done, too vague, untestable, or worth developing into a narrow research design. Stopping is a valid outcome. Apply the novelty test only to a claimed contribution. For replication, teaching, or application of an established method, assess fidelity and the stated objective.

## Establish the premise

1. Recover the seed idea, domain, contribution type, willingness to stop or narrow, supplied research, and limits on sources, scale, compute, and claims. Ask only for gaps that prevent a first pass. Mark unresolved inputs explicitly.
2. Frame the question in measurable terms. Identify what changes, the comparison dimensions below, and the claim's limits. Keep this phase to literature mapping, source audit, hypotheses, falsifiers, and minimum non-code evidence. In substantial work, record the phase boundary in `CONTEXT.md`, a research README, or an existing durable project note.

## Compare with prior work

1. Start with supplied research. If the user wants a Deep Research service, prepare prompts for a state-of-the-art survey, adversarial novelty search, comparison with nearest priors, and citation audit. Link prompts, reports, follow-ups, and provenance such as tool, date, model, and source location before relying on them. Use external research outputs to locate primary sources.
2. Use one comparison matrix. Record the source and area, signal and timing, actuator or intervention and granularity, regime and scale, evaluation target and baselines, coverage and gaps, overlap, novelty impact, and confidence as relevant. Use [the sample matrix and machine-learning examples](references/comparison-matrix.md) when helpful. Prefer primary sources such as papers, proceedings, standards, and technical reports. Search current, niche, or fast-moving topics. Qualify claims about novelty or other properties to match the evidence.
3. Make a provisional stop, revise, or continue decision. For a surviving question, define terms, exact hypotheses and nulls, threats from the closest priors, falsifiers, minimum non-code evidence before planning, and targeted searches that could overturn the provisional decision. A direct prior should be able to falsify a novelty claim.
4. Search the exact combination of dimensions and plausible alternate vocabulary. Record queries, primary sources inspected, short quotations or linked paraphrases, mechanism differences, and evidence for any stop condition in the same matrix or accompanying notes. Classify priors as direct, high-overlap, adjacent, baseline, or irrelevant. Check near misses that differ in only one dimension. If essential sources are unavailable, make the gap visible and recommend targeted research before deciding.

## Decide and report

Set criteria before judging the outcome. Explain which criteria pass, fail, or remain uncertain.

- **Stop** when a direct prior defeats the claimed novelty, a core term cannot be made measurable, only weak comparisons would support the claim, or the first credible test is infeasible.
- **Revise** when a narrower claim, regime, signal, intervention, or contribution type survives. Preserve the difference between the original and revised claims.
- **Proceed to narrow PRD/research design** when the nearest priors are understood, the contribution is credible, falsifiers are clear, and viable controls and baselines can be named. For a novelty claim, the distinctions must survive the search with no direct duplicate found. For replication, teaching, or application, verify fidelity and the stated learning or use objective. Name the actual contribution type.

A proceed decision recommends only the named next phase. Begin that phase only if the user already authorised it. Otherwise stop after reporting the outcome and ask whether to continue. A PRD or research design needs operational measures, controls, baselines, falsifiers, minimum experiments, and stop criteria. Approval for research design alone grants no authority for implementation planning, experiment scripts, training runs, or code.

When the user requests implementation and a material premise is still unresolved, ask for direction if the user has not accepted that uncertainty. An already agreed application of an established method does not need a novelty gate. If source gaps, unmeasurable claims, a direct duplicate, or weak comparisons prevent progress, state the blocker. Ask for direction only when the user's decision on reframing or accepting uncertainty is needed.

Prefer one linked assessment for substantial work. Split out prompts, the comparison matrix, decision criteria, question formulation, or source audit only when size or reuse warrants it. Record durable gate decisions in `CONTEXT.md` and through `$rb-working-diary` when applicable, particularly when they block or permit later work.
