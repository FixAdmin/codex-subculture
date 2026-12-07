# Implementation brief authoring

Read this reference before the first/new implementation contract. Reuse it while available in
context; reread when it changed or was lost, not mechanically before every dispatch.
The curator must first inspect the actual project and settle material architecture/product choices.
This reference does not expand authorization or replace the main skill's transport/ownership rules.

## Authoring rules

Preserve the user's outcome and distinguish verified facts, requirements, locked decisions,
preferences, assumptions and worker discretion. Include the causal context that helps implementation,
not a transcript of the curator's discovery. There is no length or file-count limit.
Do not shorten important invariants to satisfy a token budget.

A fresh worker needs enough context to act independently; this does not require copying every
repository instruction or source body. A continuing worker needs only changed goals, facts,
decisions, ownership and evidence requirements. New workers start with CONTEXT_MODE: FRESH; do not
assume they inherit curator history. Use CONTINUING for the same worker when its relevant context
is available. Supply missing facts and explicitly supersede outdated decisions.

Begin the first worker contract with this role instruction, filled with the actual destination:

You are the implementation worker, not the curator. Implement only the assignment below.
Main/curator thread: [actual curator thread identifier/link]. Subculture orchestration instructions
describe that curator's duties; they do not assign you the curator role. Do not create/fork tasks,
delegate work, issue worker contracts, accept phases or select the next mission phase.
Your terminal handoff is the implementation report delivered to that curator through
send_message_to_thread, not a new implementation contract or user-facing acceptance verdict.
Contact the curator earlier only for a concrete blocker or necessary decision.

Include this role boundary in recovery context if it is lost. If the worker detects role confusion,
stop orchestration actions and recover its issued assignment; ask the named curator if that assignment
cannot be established. Do not invent a new curator or worker destination.

After that role preamble, give each contract a heading with the readable mission name and worker
assignment: "# <mission name> — <worker assignment> — <phase/correction>". Keep the mission name
consistent across continuations; a project name or MISSION_ID alone is not that readable name.
In the first contract include "Chat title: <mission name> — <worker assignment>" and use that title
in create_thread.title. Do not add a separate renaming or naming-verification step.

MUST_INSPECT names entry symbols, current patterns or missing instructions needed to verify the
implementation approach. Explain why a document is needed and narrow a large document to the
relevant section. OPTIONAL_REFERENCES are consulted only when a dependency, contradiction or
missing fact requires them. Neither list is a completion checklist to read in full.

Obey applicable injected AGENTS.md instructions; do not copy them or ask for another read just
because the template has an instructions field. Check additional scoped instructions when entering
a new area. If the external environment has not supplied instructions, load the missing applicable
ones once. When indexed, use a targeted CodeGraph query before broad file searching.
Once the next correct implementation step is clear, implement and inspect further dependencies
as needed. Do not require understanding the entire subsystem before a local edit.

## Required contract

Use the following information groups, merging or expanding headings when that improves clarity.
Only identity fields below have fixed spelling for optional mechanical validation. No filler
"not applicable" paragraphs are required for absent dependencies or non-UI work.

CONTRACT_KIND: INITIAL or PHASE
PROTOCOL_VERSION: 2
MISSION_ID: a stable descriptive mission ID
PHASE_ID: a stable phase ID
CONTEXT_MODE: FRESH or CONTINUING

When a master plan is used, also include MASTER_PLAN: its accessible path and current version/phase,
or the inline current mission state when the worker cannot access that file.

### Mission and scope

State the concrete user/system outcome, preserve relevant user intent, and identify the phase's
contribution to the master outcome. Include explicit non-goals where likely scope confusion exists.
Define deliverables and completion, not only a list of files or activities.

### Baseline and ownership

Give the actual workspace, baseline/dirty-state facts, primary responsibility and known competing
owners. Reference the master plan and version/current phase when present. Shared interfaces,
schemas/migrations, generated artifacts, manifests and integration require one owner or sequencing.
Authorize necessary adjacent changes within the outcome, with reporting and no active-owner conflict.
Identify already authorized shared changes explicitly so the worker does not ask permission again.
Escalate unexpected crossings or unresolved consequential choices, not every manifest edit already
included in the plan. No opportunistic cleanup, broad formatting or user-change reversal.

Use one baseline revision and the actual starting dirty-state facts. Add another revision only
when it has a distinct role; do not repeat one hash under several base/head labels. State how
the curator will access the implementation for review/integration. A shared local checkout needs
no export; a separate inaccessible environment needs an agreed code/artifact transfer.

### Decisions and implementation context

Give the verified relevant behavior, entry points/patterns, MUST_INSPECT, optional references, locked
decisions, permitted discretion and real dependencies. A proposed interface must be identified as
proposed, not an existing API. Do not invent commands, revisions, numeric targets or repo behavior.
Include relevant lifecycle, ordering, failure, persistence and compatibility invariants explicitly
when they matter. Do not enumerate hypothetical edge cases unrelated to the change.

When a phase changes how previously saved work is recognized or resumed, name the accepted
version that must still open or continue. Use a saved artifact from that version where available.
A change to its promised compatibility belongs in the curator's decision before implementation.

For changes spanning responsibilities, settle module placement and consequential ownership choices
before handoff. Where correctness depends on resource/data lifetime, use the current implementation
to identify the operation, its owner, the event that transfers responsibility, and who completes
or releases it on the relevant success, failure and cancellation paths. Distinguish obtaining a
handle, scheduling work, accepting it and publishing a result when those are separate events.
State the chosen boundaries in the existing design section; leave routine details to the worker.
"Find the right owner" is not a settled decision when that choice determines correctness.

When adding supporting work to an existing operation, decide its failure policy explicitly where
it can affect the primary outcome. State whether failure must fail the operation or preserve the
primary result, how partial supporting effects are handled, and how any loss becomes observable.
Sharing a transaction or error channel does not by itself settle that policy. Preserve intentional
atomicity and failure semantics; do not silently swallow failures or couple unrelated outcomes.

For broad cross-layer work, establish the design against a representative path through its actual
terminal consumer before propagating it across adapters. Instruct the worker to stabilize that
path and the needed shared/public contract first, then extend the implementation to the remaining
paths. This is internal sequencing within the same assignment, without an extra approval or relay.
If that path reports success for an effect performed by another component, connect the success
claim to the effect of the same request. For example, "queued" needs evidence that the queue
accepted that job. Separate passing checks on either side leave that handoff unverified.

When reuse matters, name the existing responsibility owner and the guarantees to preserve, such as
transaction scope, lifetime or canonical state projection. Specify whether to extend that owner,
extract a coherent shared responsibility or add an adapter at its boundary. Naming a helper is not
enough if calling it outside its owning mechanism loses those guarantees. Keep verified paths and
interfaces distinct from proposed ones.

Require coherent modules and functions: avoid accumulating unrelated transport, domain, persistence
and coordination logic in one handler or component. Do not introduce a competing state owner or
duplicate path that bypasses the agreed mechanism; avoid speculative frameworks.

For UI, include UI_DESIGN describing intent, existing patterns, hierarchy/layout, relevant states,
restraint and rationale. Follow the UI design reference as curator before writing this part.
Require the worker to follow applicable repo design instructions and the specified pattern.
No manual UI testing, image review or visual approval requirement.

### Optional method hints

If a named skill adds a useful method, include one short stage-specific hint using its exact name,
not a path/link. For example: "For focused review, use code-reviewer if available."
Include mandatory behavior in the contract itself. Do not require a routing schema, catalog search
or a report of skills used. Reuse loaded guidance; resolve any conflict as curator. Suggested skills
cannot expand scope, authority, delegation, checks or UI acceptance gates. Completion verification
uses the built-in protocol below rather than an additional generic verification skill.

### Acceptance and checks

Use stable AC IDs with observable expected behavior and evidence. Include scenario/trigger and
important prohibited side effects when needed. Mark Required versus advisory work accurately.
Avoid duplicating every requirement across multiple sections.

For a concrete scale/resource requirement, identify the property and the boundary that evidence
must establish. A per-step limit does not establish a bound over the whole operation: intermediate
collections, buffering and retained state may dominate. Distinguish compact metadata from full
payloads when that affects the bound. Use sufficient existing inspection or focused evidence for
the promised property; do not impose a benchmark, process measurement or numeric target by default.

For user-facing histories or generated reports, separate completeness of recorded facts from what
the reader needs repeated. Specify meaningful changes, necessary initial state and routine unchanged
observations that should stay quiet or remain diagnostic. A short representative progression can
settle this in the existing output example; "complete but compact" alone leaves the policy ambiguous.

Name focused verification commands and already accepted evidence in the contract. Include a broad
or expensive gate only for an explicit user/repository requirement or a concrete risk that a smaller
supported check cannot establish. State that reason and when the gate is needed; a final integration
gate is not an instruction to run it after every local edit. Do not copy the repository's command
inventory into the mandatory checks.

Prefer a supported runner's existing namespace/isolation options. If they are insufficient, choose
a bounded reusable harness change or sequence execution before ordering a separate harness copy
for each worker. Choose checks by their actual setup and build cost as well as the number of
selected cases. If a focused filter still builds the same large test target, batch affected cases
that can share that build. Use project-supported reuse and isolation options where applicable.

### Stop and report

Stop dependent work for missing necessary authority/input, contradictory locked decisions,
unresolved material design or ownership conflicts, or an environment/capability blocker.
State evidence checked, impact, options and the actual decision needed. Continue unaffected safe
work when it cannot invalidate the pending decision. Resolve routine implementation choices locally.
No further delegation without explicit user authorization.

### Built-in worker completion verification

Include this protocol in each fresh worker contract; continuing workers retain it with their
current contract. It replaces generic completion-verification skill routing.

Before returning a terminal report:
1. Review your diff against the issued contract and locked decisions. Inspect affected callers,
   dependencies and failure paths where needed to establish the changed behavior or investigate a
   concrete defect. Resolve established material defects and disclose remaining concerns; do not
   turn self-review into a fresh subsystem audit or speculative hardening task.
   Inspect removed or weakened regression assertions in that same diff: preserve existing behavior
   coverage unless the agreed behavior changed. Adding one scenario does not justify replacing an
   unrelated suite. Inspect module boundaries and obsolete paths in the changed code.
2. Support readiness claims with code/artifact inspection or observed check results for the checked
   state. When citing a test as behavioral evidence, confirm it actually exercises that behavior;
   compilation, zero selected tests or an excluded harness do not establish a behavioral pass.
3. Reuse completed checks when their relevant source, config, dependencies and generated inputs
   still match. Use focused checks during implementation and run required broad/final gates on the
   settled implementation, unless an explicit instruction requires them earlier. Batch compatible
   focused cases through an existing supported runner when they share an expensive build. Execute
   only the smallest sufficient checks for missing, changed or contradictory evidence. Before
   repeating a check, explain the concrete reason once in ordinary prose beside the command.
   Finishing a phase, writing a report or resuming after compaction does not invalidate evidence.
   If a check cannot run, look for a supported narrower check or existing evidence for the same
   behavior. Continue feasible implementation and other relevant checks. Record what remains
   unverified for the curator, so only the acceptance that needs that evidence stays pending.
4. Report the actual checked state, commands/results, post-check changes and unresolved gaps using
   the terminal format below. Keep failed, skipped required and invalidated results explicit.
   The worker hands off for curator review; it does not declare phase or mission acceptance.

Complete a known, feasible Required item within the current contract instead of returning it as
a concern merely to receive a rework instruction. If authority, a material decision, capability or
environment prevents completion, return BLOCKED with the completed part and exact obstacle.
READY_WITH_CONCERNS is for residual concerns that do not negate Required completion or an explicitly
agreed partial handoff. An open case awaiting curator verification alone is not incomplete work.

Explain necessary adjacent changes. Include the complete terminal communication/report instructions
below in a fresh handoff. Continuations inherit them unless context has changed.

### Terminal report format

STATUS: READY_FOR_CURATOR_VERIFICATION | READY_WITH_CONCERNS | BLOCKED
MISSION_ID / PHASE_ID: identities from the contract
OUTCOME: implemented user/system behavior
CHANGED: files/artifacts and purpose; explain necessary adjacent changes
ACCEPTANCE EVIDENCE: Required AC to inspected code/test/artifact evidence
CHECKED_STATE: workspace, baseline and actual tested working-state identity
CHECKS RUN: exact commands, exit statuses and observed results; failures, omitted required checks and material gaps
POST_CHECK_CHANGES: none, or actual changed inputs and affected evidence

Add unresolved concerns/blockers and consequential plan proposals when present. Omit empty optional
sections. Do not repeat acceptance disclaimers or a generic instruction telling the curator to review.
End the report with a human-readable "Worker chat: <title>" line in the user's language so the
relayed result is easy to locate. Use the current title when known; otherwise use the contract's
suggested title explicitly marked as such, rather than claiming it is the actual title. No separate
title-discovery or verification call is needed. Keep any required relay instruction last.

For a committed clean state, commit identity may suffice. For uncommitted work, HEAD alone is not
the tested state: report a scoped diff/artifact identity when available, and explicitly describe
post-test changes. Do not demand a repo-wide hashing process or invent identity precision.
Existing valid evidence is reused; final acceptance still belongs to the curator.

Keep one authoritative report, in the assigned plan section or the terminal handoff, and refer to
existing command logs where needed. Do not automatically create a separate report file, runbook,
full-log copy and source manifest for each phase. Request an extra artifact only for a concrete
operational, transfer or reproducibility need. A clean tested commit needs no additional file-hashing
ceremony. Different phases need not inherit each other's documentation deliverables.

### Curator verification

The curator inspects code/diff and relevant dependencies, maps Required ACs to evidence and follows
the verification reference. It reuses valid worker tests and repeats only missing/invalidated
checks for an explicit reason. Small low-risk corrections may be made directly; material worker
corrections use the focused rework reference. Phase acceptance does not complete remaining phases.

### Communication protocol

A fresh contract must include the real Main/curator thread identifier/link, filled before creation.
Apply model/reasoning settings through create_thread, not inside the implementation prompt.

Include the following assignment rule in a fresh contract and recover it after compaction:
Before reading a new target or changing root/branch, compare each follow-up with your own last
accepted assignment and report. New IDs and CONTEXT_MODE: FRESH do not themselves reassign you.
Stop and tell the curator/user when the material belongs to another worker; do not switch to that
worker's checkout or repair its branch. Conditional "if this is yours, do it" is not reassignment.
An explicit reassignment may establish a new boundary. A next phase must be addressed to you and
identify the prior assignment/report it continues; changing PHASE_ID alone does not establish that.
Use your issued assignment and own report as anchors. A stale local plan status or missing new
handoff ID alone does not invalidate a matching continuation; resolve genuine scope/decision conflicts.
For the correct assignment in the assigned checkout, use the requested existing branch when safe:
no foreign dirty changes, active-owner conflict or incompatible baseline. Otherwise report the
specific blocker. Do not reset, force-switch or alter sibling checkouts to make the text match.

The worker stays silent to the curator while unblocked. No routine acknowledgements or progress.
Do not create/fork tasks or use internal subagents. For a blocker, send the exact question, evidence,
impact and needed decision to the supplied curator with send_message_to_thread.
For a blocker, state whether unaffected work continues or implementation is stopped for handoff.
For a terminal result, use that tool to deliver the complete report to the actual curator and
confirm success before ending. Printing it only in the worker task is not a valid handoff.
If delivery fails, clearly expose the transport blocker; do not claim successful delivery.
The worker never declares acceptance, integration, merge readiness or project-wide completion.
Ownership transfers only on the valid terminal handoff or an explicit coordinated transfer.

## Output discipline

Use CONTRACT_KIND: AMENDMENT for an authorized addition or clarification to the same active
assignment. Identify the prior contract/report it continues, state the delta and what it preserves,
and keep the mission/phase and rework count. It does not restart implementation or imply that
earlier work failed. An already authorized addition may share a correction message when clearly
separated from defects. Resolve genuinely new authority or consequential decisions before dispatch;
routine evolving requirements need no extra approval exchange or repeated initial brief.

The initial prompt is one self-contained contract with the relevant verified research, not the
curator's discovery transcript. Do not append a second planning essay.
A same-worker follow-up is a delta, not a repeated initial brief. The curator ends the turn after
dispatching the current frontier; the worker alerts it only for blockers or the terminal handoff.
