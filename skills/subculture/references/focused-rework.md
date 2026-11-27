# Focused rework and correction ownership

Read when reviewing a return or preparing a correction. Reuse the loaded reference during the
same cycle. Rework is a change request against an existing contract, not a fresh implementation brief.

## Classify every material finding

- IMPLEMENTATION_DEFECT: the code violates an existing AC, invariant or requested behavior.
- ORIGINAL_CONTRACT_GAP: the issued contract omitted, underspecified or contradicted a requirement
  needed for the requested outcome. The curator owns the correction and reconciles the plan/contract.
- SCOPE_EXPANSION: genuinely new behavior or a changed product/architecture choice. Do not call it
  failed implementation. Use an authorized amendment or next phase; request the user's decision
  if authority is missing. An already authorized addition may share a correction handoff when
  clearly separated from defects; do not require a second relay solely for classification.
- BASELINE_BLOCKER: pre-existing behavior prevents required implementation or verification.
  Explain the causal dependency; do not automatically assign all baseline cleanup to the worker.

A newly discovered implementation mechanism does not itself imply scope expansion. For example,
a restart-safe Resume requirement covers a persisted generation bug even if "generation" was never
named in the brief. Cite the invariant and the reproduction. Conversely, a desired extra feature
is not an invariant simply because the curator wants it.

Before assigning the cause, compare the finding with the contract actually issued and its approved
amendments. If the worker followed an explicit curator decision that conflicts with the governing
specification or now needs revision, identify the contract gap and correct that decision. Reconcile
the current plan/specification before sending the correction. Separate any independent implementation
defect; a needed product fix does not retroactively make the issued instruction different.
LINKED_AC identifies the source contract/decision and AC, or quotes the original invariant when IDs
are absent. A newly named code path is not by itself a missing requirement.

## Feedback from serious rework

The curator records REWORK_FEEDBACK when review or correction reveals a serious error or protocol
violation: a failed core outcome, compatibility/data/ownership risk, substantial design replacement,
invalid acceptance evidence, or a recurring failure mechanism. Include cases the curator corrects
directly. Routine localized defects do not need an incident narrative.

Create the case when established, alongside the correction decision; update it with the actual
remedy and result when resolved. Give it a stable ID or heading reference, reused by later updates
and closure. Keep one case per failure mechanism in the existing master plan's phase evidence.
If no plan exists, record it in the curator's review/verdict in this task. Do not create a parallel
feedback file or send a worker message solely to collect a retrospective.

Keep the case's authoritative current status with its record; link any closure recorded elsewhere
back to it. Closure identifies the actual remedy, accepted evidence and remaining limitations.
Mark resolved only when the previously failed criteria have adequate acceptance evidence, not merely
because the worker reported READY or a phase was accepted. Earlier pending entries may remain as history,
with a reference to the current disposition.

Use these content groups, combining headings when useful:

- CASE: stable case reference, mission/phase, affected operation, relevant contract/decision and
  report or rework identity.
- FAILURE AND IMPACT: expected versus observed behavior, supporting code/report evidence, and the
  user consequence or protocol breach.
- CAUSE: the supported causal sequence and how the error passed preparation, implementation or
  review. Distinguish established facts from hypotheses; leave unresolved causes explicit.
- CURATOR CONTRIBUTION: an omitted/contradictory requirement, wrong locked decision, unsuitable
  decomposition, missed review evidence or other demonstrated curator mistake and its effect.
- WORKER CONTRIBUTION: a violated issued instruction, implementation defect, missed verification
  or inaccurate report and its effect. For either role, state when no error is established; do not
  manufacture shared blame or attribute motives.
- REWORK COST AND RESULT: what had to be replaced or redone, invalidated evidence and affected
  dependent work; distinguish planned correction from completed work. Use observed costs only.
- NEXT ACTION: the specific contract, design, review or communication change that addresses this
  cause, who owns it and where it applies. Update the relevant plan/contract before dependent work.

For worker rework, request any missing causal facts and actual redo scope in the normal terminal
report only when needed to complete the case. The curator reconciles that account with the issued
contract and implementation. Pass the applicable prevention action into later contracts; retain
the full case in phase evidence. Do not automatically turn each case into a global skill rule.

## Choose the correction owner

After the terminal handoff, default to CURATOR for a localized, understood, low-risk correction
consistent with the agreed behavior and ownership. Around 100 changed lines in one or two files
is a useful cue, not a quota, acceptance condition or mandatory measurement before acting.
One focused verification pass should normally be enough.

Do not self-assign a risky change because it is short. Changes to security, persistence, migrations,
public contracts, product semantics or architecture require an explicit curator decision.
The curator may resolve an already authorized small correction; return substantial implementation
to its original owner. Large mechanical/generated diffs are not automatically substantial rework.
Never take over files still owned by an active worker or absorb a mostly unfinished assignment.

Having authored the code or its tests does not by itself leave the worker as active owner after
a terminal handoff. Worker familiarity alone does not justify another relay: consider the
specific unresolved risk, remaining breadth or actual concurrent ownership. Small persistence or
concurrency fixes can still merit worker rework when the risk is concrete.

Unrelated committed work in the checkout is not automatically an implementation defect or grounds
to reconstruct Git history. Establish scope, actual overlapping inputs, ownership and the user's
integration intent. Preserve user-owned changes. Accept phase-scoped evidence where it remains
valid, distinguish it from acceptance of the whole branch, and rerun only affected gates. A real
ownership conflict or unknown required integration decision can block the affected work; do not
prescribe reset/rebase/cherry-pick or branch splitting merely to obtain a cosmetically clean history.

Choose correction ownership during review; the worker contract needs no mandatory justification
or owner field. Explain the choice only when it resolves a real ambiguity. Do not add LOC counting
ceremonies. Batch all established material findings into one handoff, retaining valid implementation.

## Continuation contract

Use natural Markdown headings with these machine-readable fields. Group shared evidence/checks;
do not repeat labels in every paragraph.
Keep the readable mission name and worker assignment in the contract heading.

CONTRACT_KIND: REWORK
PROTOCOL_VERSION: 2
MISSION_ID: the existing mission
PHASE_ID: the existing phase
CONTEXT_MODE: CONTINUING or FRESH
REWORK_ROUND: the next worker correction round

For Bridge also include HANDOFF_ID and, when revising an earlier instruction,
SUPERSEDES_HANDOFF_ID with the bounded replacement scope. The report echoes SOURCE_HANDOFF_ID and
has its own REPORT_ID. Carry these into current mission state; the Bridge relay rules apply even
to a short correction. For Bridge, put its binding header first. Identify the actual worker report
being corrected so the recipient can compare it with its own last result.

For each finding:
FINDING_TYPE: one classification above
LINKED_AC: existing AC/invariant, or the explicit original-contract gap
EVIDENCE: location, observed failure/reproduction and user consequence
CORRECTION: what must change and what valid behavior must be preserved

Then add:
CHECKS: new/invalidated focused checks; explicitly reuse still-valid previous results
REPORT: changed behavior, AC evidence, checked state, command results, post-check changes, concerns
PLAN_AMENDMENTS: only if the authoritative plan changed

Use the active skill's transport. For CONTINUING, preserve original scope and protocol by reference.
For FRESH, include the current relevant invariant, locked decisions, baseline/ownership and terminal
transport; do not assume the recipient knows the previous conversation. Never copy the full brief
just to fill a template. Context mode follows known worker context; ask only if missing context
would materially change execution and cannot be supplied safely.

## Repeated rework

Track rounds in the plan or current mission state. After two worker correction rounds, reassess
why the process is failing before dispatching a third. Finish safe curator corrections directly.
Record the conclusion with the existing phase state; the round number alone does not require a
strategy-change field or a new document. Independent new findings may use the same sound approach.
For persistent material failures, revise the design/contract, reject the approach, or surface a real
blocker. Do not accept defects to meet an iteration cap, stop merely because a counter reached two,
or keep renaming the phase to reset the count.

When a mechanism survives a correction, the curator traces the actual operation across its entry,
owners, responsibility transfers and terminal paths before issuing another patch. Explain why the
previous mechanism could not provide the guarantee and choose a coherent remedy grounded in the
current code. Replacing a local container, flag or helper while leaving the same ambiguous lifetime
is not a resolved design. State the consequential ownership/failure decision in the correction,
preserving unrelated accepted work; do not hand that decision back as another instruction to
"find the right owner". User input is needed only for a user-owned decision or new authority.
