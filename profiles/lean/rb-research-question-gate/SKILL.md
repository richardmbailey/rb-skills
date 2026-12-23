---
name: "rb-research-question-gate"
description: "Use to assess a research premise, hypothesis, algorithm, novelty claim or replication before planning or coding. Exclude implementing an agreed method."
---

# RB Research Question Gate

Assess whether a research question is measurable, testable, and worth a narrow design. Apply novelty criteria only to a claimed contribution. For replication, teaching, or established applications, assess fidelity and the stated objective.

1. Recover the idea, domain, contribution type, willingness to narrow or stop, supplied research, and constraints on sources, scale, compute, and claims. Ask only about gaps that block a first pass and mark unresolved inputs. Frame what changes and what is measured or compared. Limit this phase to literature mapping, source audit, hypotheses, falsifiers, and minimum non-code evidence. For substantial work, record the boundary in `CONTEXT.md`, a research README, or an existing durable note.
2. Start with supplied work. If the user wants Deep Research, prepare prompts for the state of the art, adversarial novelty search, comparison with closest priors, and citation audit. Link prompts, reports, follow-ups, tool, date, model, and source location before relying on results. Use external outputs to find primary sources. Prefer papers, proceedings, standards, and technical reports. Search current, niche, or fast-moving topics and match claims to evidence.
3. Use one matrix for source, area, signal and timing, intervention and granularity, regime and scale, target and baselines, coverage and gaps, overlap, novelty impact, and confidence where relevant. See [the sample matrix and machine-learning examples](references/comparison-matrix.md). Set criteria and make a provisional stop, revise, or continue decision. For a surviving question define terms, exact hypotheses and nulls, threats from nearest priors, falsifiers, and the minimum non-code evidence, then identify searches that could overturn the decision.
4. Search the exact combination and alternate terms. Classify priors as direct, high-overlap, adjacent, baseline, or irrelevant. Check near misses that differ in one dimension. Record queries, primary sources inspected, short quotes or linked paraphrases, mechanism differences, and evidence for stop criteria. If essential sources are unavailable, report the gap and recommend targeted research before deciding.

## Decide and report

Show which preset criteria pass, fail, or remain uncertain.

- **Stop** if a direct prior defeats novelty, a core term cannot be measured, comparisons are weak, or a credible first test is infeasible.
- **Revise** if a narrower claim, regime, signal, intervention, or contribution type survives. Distinguish it from the original.
- **Proceed to narrow PRD or research design** if the nearest priors are understood, the contribution is credible, falsifiers are clear, and viable controls and baselines can be named. For novelty, require surviving distinctions and no direct duplicate found. For replication, teaching, or application, verify fidelity and the learning or use objective. Name the contribution type.

A proceed decision recommends only the named phase. Begin it only with existing user authorisation. Otherwise stop and ask. A PRD or design needs operational measures, controls, baselines, falsifiers, minimum experiments, and stop criteria. Research design alone grants no authority for implementation planning, experiment scripts, training runs, or code.

If implementation is requested with an unresolved material premise, ask for direction when the user has not accepted the uncertainty. Agreed application of an established method needs no novelty gate. State any source gap, unmeasurable claim, duplicate, or weak comparison that blocks progress. Ask only when the user's decision on reframing or accepting uncertainty is needed.

Prefer one linked assessment for substantial work. Split out prompts, matrix, criteria, question, or source audit if size or reuse warrants it. Record durable decisions in `CONTEXT.md` and through `$rb-working-diary` when applicable, especially when the decision blocks or permits later work.
