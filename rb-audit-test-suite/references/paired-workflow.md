# Builder and auditor workflow

Two reasoning roles suffice for this workflow. The host can act as the builder
and invoke the auditor as a separate agent, or dispatch both roles when it already
owns a broader task. The host relays evidence and authority; it need not create a
third reasoning agent to judge agreement. Keep the native test commands and
choose one way to enforce the assessment rules below.

## Start and preserve authority

Every invocation of `rb-build-test-suite` to create or extend a suite owns this
whole workflow, including for non-scientific projects. The host invokes the
independent auditor and manages repair rounds without asking the user to call
another skill or approve each already-authorized test repair. This applies to
explicit skill calls and automatic selection for matching construction requests.
A direct audit alone does not authorize repairs. Routine execution of an adopted
suite uses its saved commands rather than rebuilding the suite.

An explicit user limit, such as planning-only or no audit, takes precedence;
report that deliverable as partial, not completed paired verification. Missing
delegation, unresolved requirements, insufficient authority or exhausted rounds
leave acceptance incomplete. Ask only for the missing decision or authority;
continue independent work that does not depend on it. Building tests alone does
not authorize changes to application behaviour, scientific criteria or deployments.

Record requirements, numerical bounds, known historical failures, permitted edits
and required checks. Protect the requirements and known-regression criteria from
changes during a run. The host reviews policy changes under existing user authority;
never relax a criterion merely because a round failed. A legitimate criteria
change starts a new run with the prior evidence retained and the reason recorded.

Assign distinct builder and auditor identities and write scopes. Use the host's
documented delegation tools and policy. Give the auditor a fresh packet with
requirements and historical cases. Keep the builder's conversation out of the
packet. Record the initial challenge plan before sharing the builder's explanations
or tests, then allow implementation inspection.
Record actual invocations and shared context or tool limitations. Enforce isolation
when project policy requires it. One auditor may also provide independent scientific
verification if its scope, oracle design and expertise satisfy both obligations.
Record each claim with its evidence.

## Deterministic work and judgement

Agents choose meaningful assertions, oracles and fault classes. Tests execute those
assertions as ordinary code. Audit tests execute the project tests on healthy and
faulty copies and check the resulting observations. No LLM should judge each
numerical value during a deterministic test run. Fix random-generation seeds or
settings, record tool versions and isolate clocks/services when repeatability is
required. Stochastic validity needs its own predetermined statistical criteria.

The coordinator runs only declared commands. A command for an audit is a test of
the suite, so zero means its healthy and faulty expectations were satisfied. The
coordinator does not reinterpret an arbitrary nonzero exit as a detected defect.
It also cannot decide whether an oracle is scientifically justified or whether a
challenge covers a requirement; those are attributed reviewer judgements.

Use existing CI when its configuration and evidence show that it enforces
all required commands, exact candidate identity, independent review and the
round limit. Otherwise use the [local coordinator](../scripts/test_loop.py)
for local checks. If protected acceptance is required, leave it pending until
the protected checks pass. Carry forward every failure and the rounds already used if tools change.
See [the coordinator contract](coordinator.md) for its
plan, review format and CLI. The coordinator covers those local checks without
implementing the builder's full assurance contracts. Include every assessed
source, test, configuration, environment lock and scientific input in the
candidate scope. Include both project and audit commands. Keep generated logs
and coordinator state outside that scope. Check that omitted inputs cannot change
the claimed outcome. The coordinator is a cooperative local tool, not an agent
sandbox or authenticated evidence service.

## Bounded sequence

1. The builder writes tests and runs the project's normal checks. The auditor may
   derive its initial challenge plan concurrently from the requirements.
2. The auditor writes executable challenges and validates their healthy controls.
   Each inherited numerical failure becomes an exact executable regression or a
   justified, reviewed non-applicability decision. A semantic reminder is not a
   substitute for the historical test case.
3. Freeze the local policy after both roles have defined their required commands.
   The default limit is three total assessments: the initial assessment and at
   most two repair assessments. Set finite command timeouts. The host also sets
   agent time/turn/spend limits supported by its platform before dispatch and
   discloses limits it cannot enforce. The coordinator does not meter LLM calls.
4. Run the selected coordinator or equivalent CI. Preserve all outcomes. An application bug is reported to
   the owner; fix it only within the user's authorized scope. A test flaw returns
   to the builder. An invalid challenge returns to the auditor. Neither role may
   silently remove a requirement or suppress an observed failure.
5. After a repair, rerun affected local checks before the next assessment.
   Each acceptance attempt requires all declared commands. The
   auditor reviews the current candidate and receipts, including prior findings.
   The host initiates this cycle; do not wait for another user invocation. Reuse
   the same distinct auditor for follow-up reviews when available.
6. Submit the auditor's candidate-bound review. The host must have actually
   invoked that reviewer. A review claiming approval with unresolved blocking
   findings cannot pass. Declared identity fields alone are only host attestations.
   Preserve raw logs in retained CI artifacts when using an ephemeral runner.
7. Let the coordinator or equivalent CI determine the terminal result. For the
   local coordinator, only `verified_local` supports the declared acceptance claim.
   That result means the required commands and host-attested independent review met
   the frozen local policy. Report its limits, including where protected CI approval
   has not been established. Budget exhaustion, cancellation, unavailable expertise,
   stale evidence or unresolved findings preclude verified acceptance. Do not reset
   the round counter to hide failure or continue without a recorded new decision.

The state machine has no automated agent-dispatch integration: the host invokes
the two roles and submits their artifacts to the chosen coordinator or CI.
For the user, the builder skill is the single entry point; dispatch is the host's
responsibility within that invocation, not a manual task handed back to the user.
The executable coordinator enforces command and state decisions; skill instructions
own the host's dispatch and scientific-review obligations.

## Reuse and stopping conditions

Reuse valid evidence bound to unchanged inputs; do not require a fresh agent merely
because a repair round begins. New findings get stable IDs and executable evidence.
Recheck repaired findings and controls that the changes could affect. Before final
acceptance, run all declared required commands against the same frozen candidate.
Reject missing or altered command logs. A later command or review cannot override a
required failure. Preserve every failure across rounds and do not rerun an unchanged failing candidate merely to get a passing result.

Stop earlier when the remaining issue needs a scientific decision, unavailable
service or missing authorization. Report it directly and continue only independent
work. No number of agreeing agents resolves an undefined requirement. Reports
must separate passed checks, remaining gaps and tested fault classes; do not claim
that passing chosen mutations estimates the probability of all possible defects.
