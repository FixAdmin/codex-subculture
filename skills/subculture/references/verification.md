# Curator review and reusable verification evidence

Independent acceptance means independently inspecting and reasoning about the actual implementation.
It does not mean independently executing every command the worker already ran.

## Built-in completion gate

Worker readiness follows the completion protocol embedded in its implementation contract. Curator
acceptance follows the review pass, evidence identity and reuse rules in this reference. Use these
protocols instead of routing or automatically loading verification-before-completion or another
generic completion gate.

Before claiming readiness or acceptance, establish that the required outcome has adequate evidence
for the current relevant working state. Existing observed results can establish that evidence;
a fresh command is needed when evidence is missing, invalidated or contradicted, or an applicable
higher-priority instruction explicitly requires it. Correct failures or disclose the unresolved
scope instead of converting an unsupported claim into a pass.

## Evidence identity

Worker terminal reports include:
- Workspace, baseline revision, and the actual checked working state.
- Exact commands, exit status and concise observed results; failures, omitted required checks and
  material verification gaps stay explicit. Do not inventory unrelated unrun tests.
- Files changed after those checks, or an explicit "none".
- AC-to-evidence mapping, deviations and unresolved issues.

HEAD alone does not identify uncommitted changes. Prefer existing commit/diff/artifact identity
when available. For dirty shared worktrees, use an existing scoped digest or saved diff identity
covering the checked source and relevant config, dependencies and untracked inputs when available.
Do not introduce a repo-wide hashing pipeline. State identity uncertainty instead of inventing a
hash. A report's confidence is not evidence.

## Review pass

1. Confirm the relevant implementation/diff is available and inspect it. A prose-only result
   cannot be accepted. Check ownership, adjacent changes, actual behavior and integration.
2. Map every Required AC and important invariant to code/artifacts and existing worker evidence.
3. Use the nearest applicable repository-local review skill when one exists. Prefer its established
   correctness/review criteria; do not search the whole skill catalog or chain overlapping reviews.
   If no local skill fits, use this bounded review directly. Any required skill procedure remains
   subject to user scope, authorization and this protocol's terminal communication.
4. Review changed behavior, direct dependencies and module responsibilities. Catch new concentration
   of unrelated logic and duplicated mechanisms at this handoff, before later phases build on them.
   Inspect deleted/weakened regression checks against intentional behavior changes; adding a new
   case must not silently discard unrelated coverage. Separate material defects from suggestions;
   attribute findings using the issued contract.
5. Select corrections and a verdict using the rework reference.

An error reported outside the edited files is not automatically a baseline issue. Check its causal
connection to changed shared contracts, configuration or generated consumers using available
evidence before treating it as independent. This does not require a separate full baseline run.

One consolidated review pass per handoff. Review code and tests together before returning a batch;
avoid sending the first finding immediately and discovering the next one during the next relay.

## Reuse first; rerun for a reason

Reuse successful checks when their inputs still match the current implementation, the result is
specific enough to assess, and the environment is appropriate. Review and acceptance remain the
curator's responsibility. Do not demand a rerun simply because another agent ran the command.

Individually passed cases in a command containing a failed case may remain valid evidence when
that failure did not compromise their setup/execution and their relevant inputs are unchanged.
A later focused pass can close the failed case without repeating the whole command.

"Independent acceptance", "final check", reading a verification skill, compaction, and writing
the final response are not evidence-invalidating events. A focused green suite is reusable too;
its low cost alone does not justify repetition. A report missing an important result still needs
the smallest relevant check. Use the built-in completion gate to assess current evidence before
the final claim; do not introduce a fresh-command requirement through generic skill routing.

For a changed integration boundary, inspect the affected production caller/consumer and available
evidence where needed to establish the contracted behavior. Trace later callbacks, publication or
reuse guarantees when the change affects them or a concrete finding points there, not as an audit
of every surrounding path. Check that cited tests actually exercise the claimed behavior. Do not
make checks green by silently excluding the changed harness or disabling checks; use a supported
focused gate or disclose the gap.

Before repeating a completed check, explain the actual gap once beside the command: missing result,
changed input, contradictory evidence, a relevant environment difference or a concrete uncovered
failure. Ordinary prose is enough; no fixed reason label or duplicate report section is needed.
A missing timestamp alone is not a reason if working-state identity is clear.
If identity cannot be established for an important criterion, run the smallest relevant check.
Choose the smallest sufficient check for the actual gap. Do not rerun unrelated tests
after a curator correction. Mandatory higher-priority repository checks still apply; record why.

When a higher-priority instruction explicitly requires a fresh check, identify that requirement.
Do not claim otherwise valid evidence became stale to justify the mandated repeat.

## Final integrated review

Before master acceptance, make one consolidated code review of the cumulative mission diff, not
just the final correction. Reuse accepted phase reviews and evidence; inspect surrounding code
only to understand changed behavior and responsibilities. This is not a fresh audit of every module
the mission touched. Use the applicable local review skill within that boundary. Review:

- Changed behavior and cross-phase interactions along the main user operation, including affected
  entry points, state changes and completion.
- Public contracts, persistence compatibility and consequential decisions against the issued
  contracts and current specification; resolve contradictions before judging implementation.
- Whether new responsibilities have coherent owners and dependency direction. Look for handlers,
  components or services accumulating transport, domain rules, persistence and coordination in one
  place; repeated logic that can diverge; hidden shared state; and unnecessary indirection.
- Whether fixes left obsolete paths, temporary scaffolding or duplicate sources of truth. Include
  verification code where its shared state or substitutes can invalidate the claimed evidence.

For a structural finding, name the affected responsibilities, concrete maintenance or regression
cost, and a bounded remedy. Move a coherent responsibility behind an appropriate interface when
that reduces coupling; moving arbitrary chunks into helper files does not establish a boundary.
File length alone is not a defect, and a new abstraction is not automatically an improvement.
Block on structural findings when they identify a concrete regression or maintenance cost introduced
by the change, with a bounded correction. Do not make general refactoring or an ideal module layout
a new acceptance requirement. Keep unrelated legacy cleanup and taste-only changes advisory.

Reuse phase reviews where they establish these properties, then inspect the remaining combined
interactions and structure. Record the reviewed scope, material findings and their disposition,
and any residual limitations in the existing plan/final report.

## Blocking findings and closure

A finding must name the violated AC/invariant, concrete user-visible regression or material
structural defect introduced by the change, with location, evidence, consequence and bounded
correction. Severity labels alone are insufficient.
Speculative hardening, style preferences and unrelated baseline issues are advisory unless they
actually prevent required acceptance. A genuine newly discovered regression can block acceptance
even when no AC predicted its exact mechanism.

Investigate concrete evidence gaps, contradictions or established material findings with a focused
check when needed. The review has no probe quota and does not require new tests or a repeated
broad suite by default. Do not keep expanding the review to seek additional findings.

After corrections, review the changed surface and failed criteria. Reopen accepted behavior only
when new evidence or integration changes invalidate it. Do not restart full review to find something
else to improve. A reproducible new material defect still needs resolution.

Verdicts:
- ACCEPTED: Required scope and evidence established; identify phase versus master mission.
- FOCUSED_REWORK: bounded worker action still needed.
- BLOCKED: a specific dependency, capability, authority or decision prevents completion.
- REJECTED: this implementation approach needs replacement or material replanning.

Never convert unverified work into a pass. Advisory findings may remain with a clear explanation.
