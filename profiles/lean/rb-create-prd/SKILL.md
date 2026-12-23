---
name: "rb-create-prd"
description: "Use when creating, revising, or reviewing a product requirements document before implementation planning; covers requirements, success measures, risks, and decisions."
---

# RB Create PRD

Create from evidence and stakeholder decisions. For revision, change only affected requirements and dependencies, preserving decisions and traceability. For review, assess readiness, conflicts, gaps and unsupported claims. Edit only if asked.

Use briefs, research, current requirements, constraints and repository context. Separate evidence, decisions, assumptions, proposals and questions. Cite sources or IDs for material claims and requirements. Record newer instructions from authorised decision-makers and address their consequences without seeking approval again.

A decision is material when its alternatives change behaviour, users, scope, permissions, data handling, acceptance, measures, rollout, ownership or risk. Do not invent missing product decisions, findings, metrics, obligations, dates, priorities or constraints. Ask when a faithful requirement depends on the answer. In a requested provisional draft, flag assumptions, questions or `TBD` with known owners.

Read `references/prd-structure.md` for creation, readiness review or revisions to the problem, users, outcomes, scope, requirements, measures, constraints, rollout or approval. Apply it locally for a narrow revision. Establish problem, users and outcomes before features. Give each material requirement a stable ID, priority, rationale, source, and observable acceptance evidence. Include technical choices only as approved product or compliance constraints. Record unresolved decisions both in context and in the open-decisions list.

Apply the reference’s readiness gate. Set status to `decision-ready` only when planning requires no material product guesses. Set status to `approved` only when an authorised human or recorded governance process approves.

## Boundaries with other skills

For an interview without a durable PRD use `$rb-discuss`. Resolve questions for a requested PRD here. Use `$rb-research-question-gate` first if requirements rely on an untested scientific, algorithmic or novelty claim. Use `$rb-create-implementation-plan` when decision-ready and planning is requested, or `$rb-project-language` for wider shared terminology. Do not create backlog tickets, detailed architecture, task estimates, or code unless requested. Honour existing authority to continue into planning or implementation.

## Output

Use the requested path or return Markdown. Follow the project template or the reference, adding only sections material to a decision or acceptance. For reviews, order findings by priority and give section, consequence and needed evidence or decision. Identify blockers separately from later improvements.

Report status (`discovery`, `draft`, `decision-ready`, `approved`), material assumptions, open decisions, sources, readiness for planning and next workflow.
