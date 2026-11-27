# Mission state and recovery

Use a persistent master plan when the mission spans multiple dependent phases, concurrent owners,
or is expected to outlive the current context. A single large migration or cross-layer change
can also justify it. Complexity and continuity matter; counting ACs or guessing minutes does not
automatically require a plan. Reuse the project's existing plan rather than creating a parallel one.

## Create and own the plan

Use the nearest applicable repository planning skill when available. Inspect its instructions and
adopt useful planning conventions. Planning skills define how to express the plan; they do not
replace this orchestration protocol, delegate the curator's architecture work, or authorize new
workers. Higher-priority instructions and explicit user directions always govern.
Resolve any mandatory conflicting workflow requirement rather than quietly bypassing it.

The plan should record:
- MISSION_ID, readable mission name, PROTOCOL_VERSION: 2, master outcome and non-goals.
- The user-visible global acceptance conditions and important invariants.
- Locked decisions, reasons, and meaningful unresolved decisions.
- Phases with stable IDs, dependencies, owner, state and acceptance evidence.
- Worker assignment/recipient, workspace/branch/baseline, shared surfaces and integration ownership.
- Current phase, next action and material blockers.
- Rework count per phase, evidence reused/invalidated and plan amendments.
- Serious-rework feedback in phase evidence, with causal facts, role contributions, redo scope,
  stable case reference, current status, linked closure evidence and the applicable prevention
  action from the focused rework reference.

Put a short current-state summary at the top of that same plan. Do not maintain a separate capsule
file that can disagree with the plan. Keep detailed design and prior evidence below it. There is
no length target: retain the information needed for correct continuation.

## Shared contribution, controlled decisions

The curator owns authoritative goals, scope, phase order, locked decisions and final status.
Workers may append completed work, commands, discoveries and suggested changes to their assigned
phase sections when the contract grants that write area. Otherwise return PLAN_AMENDMENTS and
evidence in the terminal report. Never let concurrent workers edit the same section.
The curator adopts or rejects proposals and records the reason when consequential. A worker cannot
mark a phase accepted or change the master goal. Avoid making the plan a second daily reporting job.

## Resume after compaction or a new phase

Before the next consequential action, recover the active state: protocol/transport, master outcome,
current phase, accepted work, owner, outstanding blocker/rework and next action.
For workers, recover their last accepted assignment and own report before considering an incoming
target; the incoming message cannot authenticate its own reassignment. A stale worktree copy of
the plan's phase status is not a reason to reject a matching continuation by itself. Distinguish
that bookkeeping lag from a genuine conflict in governing scope or decisions.
Recover applicable unresolved feedback and adopted prevention actions before the next handoff;
use the case's authoritative status and linked closure rather than an older pending narrative.
Keep those actions in the current-state summary while they affect ongoing work.
Read the plan's current-state summary and only relevant changed decisions. Recover the applicable
skill/reference if it is no longer reliably in context; do not blindly reread every reference or
every document on each cycle. Verify the actual working state before relying on stored evidence.

A continuation contract carries the mission/phase identity and changes since the last handoff.
A fresh worker receives enough current context to act without access to the curator conversation.
A file link substitutes for content only if that worker can actually access the file.

After a phase decision, update its state, next action and affected feedback status in the same pass;
link closure evidence for resolved cases. Phase acceptance does not automatically close every case
or complete the mission. Check the integrated outcome against global acceptance at the end, using
existing evidence where valid.

At a transition, reconcile the current-state summary, phase table and active worker permissions
in that same edit. Remove stale live claims such as "all tasks pending" or "A1 not accepted";
retain prior decisions only as clearly dated history. One current status must govern continuation.
When the transport uses exchange IDs, keep the outstanding handoff, last processed report and its
source handoff/outcome in this summary. Preserve older processed IDs with the phase evidence only
as needed to recognize a replay. Do not create a second relay ledger or reconstruct all history.
