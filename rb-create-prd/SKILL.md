---
name: "rb-create-prd"
description: "Use when creating, revising, or reviewing a product requirements document before implementation planning; covers requirements, success measures, risks, and decisions."
---

# RB Create PRD

1. Choose the requested operation. **Create** a PRD from supplied evidence and decisions. **Revise** only the affected requirements and dependencies, preserving valid decisions and traceability. **Review** for gaps, conflicts, unsupported claims and readiness without editing unless asked.
2. Use the product brief, research, existing PRD, repository context, constraints and stakeholder decisions. Separate evidence, decisions, assumptions, proposals and open questions. Preserve source links or identifiers for material claims and requirements. A current instruction from an authorised decision-maker can supersede an older requirement. Record it and address material consequences without repeating the approval request.
3. A decision is material when different reasonable answers change behaviour, users, scope, permissions, data handling, acceptance evidence, success measures, rollout, ownership or risk. Do not invent missing product decisions, research findings, metrics, legal obligations, dates, priorities or technical constraints. Ask when the decision is needed to write a faithful requirement. If the user wants a provisional draft, mark gaps as assumptions, open questions or `TBD`, with owners when known.
4. Read `references/prd-structure.md` before creation, readiness review, or revisions that change the problem, users, outcomes, scope, requirements, success measures, constraints, rollout or approval status. Apply it to the affected sections for a local revision. Establish the problem, users and desired outcome before features. Give each material requirement a stable ID, priority, rationale, source, and observable acceptance evidence. Keep implementation choices in technical planning unless they are approved product or compliance constraints. Record unresolved decisions in both the affected section and the open-decisions list.
5. Use the reference's decision-readiness gate. Set status to `decision-ready` only when implementers can plan without guessing a material product decision. Set status to `approved` only when an authorised human or recorded governance process has approved it.

## Boundaries with other skills

- Use `$rb-discuss` for an interview about goals or consequential requirements without a durable PRD. Resolve missing decisions within this workflow when the user requests a PRD.
- Use `$rb-research-question-gate` first when credible requirements depend on an untested scientific, algorithmic or novelty claim.
- Use `$rb-create-implementation-plan` after the PRD is decision-ready and planning is requested. Use `$rb-project-language` when the project needs shared vocabulary beyond the PRD.
- Do not create backlog tickets, detailed architecture, task estimates, or code unless requested. Existing authority to continue into planning or implementation counts.

## Output

For creation or revision, use the requested destination or return Markdown when no file was requested. Use the project's existing template and add only material sections it lacks. If none exists, follow the reference. Include sections that affect a product decision or acceptance.

For review, give priority-ordered findings with the affected section, consequence for the product decision and evidence or decision needed. Distinguish blocking gaps from improvements that can wait.

Report the PRD status (`discovery`, `draft`, `decision-ready` or `approved`), material assumptions and open decisions, sources used, whether planning can begin without guessing, and the recommended next workflow.
