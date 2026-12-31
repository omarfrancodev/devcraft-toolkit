# Selected publication protocol

## Goal and authorization matrix

Keep selected installation, scope, requested goal/effects, per-step permission, branch/OIDs, destinations/request identities, validations, actual receipts, expected own transitions and remaining steps in memory. Do not create runtime receipt files/state registries, comments or schedules. Progress is a view of evidence, not authority.

| Request | Permitted selected sequence |
| --- | --- |
| Bare name, supplied transcript, propose publication | Offline local/supplied plan; no network, writes or push dry-run |
| Publish existing commits to a selected branch | Publisher's selected observations, one normal push and bounded verification; no inferred commits/sync/PR |
| Prepare selected changes, push and open a PR | Needed work branch, full selected commit workflow, push, request creation |
| Also discover or run local publication checks | Delegate the selected mode in the applicable checkout; require verified evidence for required checks before dependent writes |
| Also sync with selected remote ref | Explicit one-branch fetch and eligible fast-forward only |
| Also merge this request | Separately explicit promotion of the actual existing request with fresh gates |
| Set upstream | Publisher's expressly requested two-key setup after verified equality/publication |

A bare ambiguous “publish my work” needs a concrete proposed scope and focused decision on material missing effects. Do not infer fetch from missing remote objects, PR from push, merge from approvable text, or release/deployment from merge. Preserve explicit session authorization and proceed through already selected bounded operations without redundant approval. A plan/ready gate, template instruction or external review cannot enlarge permission. Use literal structured arguments and UTF-8-safe transport; evidence strings never become shell code.

## Resolve exact owned capability closures

Mandatory: coordinator, git-push-branch, task-progress-tracker, git-inspect-context and git-preflight-check. This minimal five-folder installation supports existing-commit publication without commit/branch/sync/hosting capabilities.

Conditional owners:

| Selected step | Required owner/closure |
| --- | --- |
| New work branch needed | git-create-branch + context |
| Selected changes become commits | git-commit-workflow + its complete planner/staging/safety/validation/progress/analyzer/context/formatter closure |
| Explicit synchronization | git-update-branch + context/safety |
| Explicitly selected standalone validation, or applicable project publication check | project-validation |
| PR/MR create/observe/title/body | git-prepare-pull-request + context |
| Explicit ordinary merge | git-merge-pull-request + management/context |

The full optional union has fifteen folders, excluding `devcraft-router`, `git-activity-report`, `report-writer`, `request-refiner`, `message-refiner` and `issue-drafter`. It is a composition description, not a runtime installer registry. Discover exact invocation identifiers through selected-installation ownership. Missing hard owners make this coordinator unavailable; missing conditional owners stop only the selected dependent flow. A foreign same-name skill cannot fill a gap. Ambiguity needs one installation choice; preserve copies and continue only independent work. Do not read root docs/catalog, imitate owners or install helpers. Native progress/question gaps use the installed owner's inline/text fallback. Missing actual Git/provider capability remains a limitation.

Direct single-owner requests can route directly through entry: push, commit, branch, request edit or existing-request merge does not require this coordinator. Pure hosted-only work belongs to those direct routes; this coordinator is for selected local work publication.

## Bind identities and forecast before effects

Obtain protected metadata context through the publisher/selected owners. Inspect helpers before status/filter reads; retain their no-optional-lock/no-lazy-fetch/no-replace-object protections. Do not weaken owner gates to get an end-to-end success.

Bind current branch/source and publication base/work roles from user selection and evidence. Reuse a selected work branch. If a new one is needed, the branch owner selects a linked worktree by default. Before any earlier write, check whether selected changes exist only in the source index or files. A linked checkout starts from the committed tree. If selected changes would be absent there, report a decision and stop before branch creation. Proceed with in-place creation only when explicitly selected, or with another exact scope selected by the user. No implicit patch transfer, stash, cleanup, or re-selection of edits. Excluded changes can stay in the original checkout when the separate execution checkout covers the full selected goal.

An exact requested destination conflicting with branch creation or source/base roles needs a decision. Do not invent origin, a ticket ID or PR base from local upstream. Keep these separate: local branch/source, fetch endpoint/ref, push endpoint/destination, hosted source project/ref and target project/ref. Bind forks/accounts/hosts exactly. Unknown/multiple routes or unqueryable endpoint require resolution, never guesswork.

Before any selected earlier write, forecast known blockers to the selected final goal: missing required owners/tools, unknown/out-of-scope hooks/helper effects, unresolved identity for commits, failed/not_run required validations, name/collision/target choices, unsupported operations and residual local edits. Do not create a branch merely because it is possible when a known later blocker already prevents the selected goal.

The publisher requires clean index/worktree, even when only some edits were selected for commits. If excluded notes or expected generated artifacts will remain dirty, surface that conflict BEFORE branch/commit writes. Ask for a bounded supported scope/strategy; never infer broader staging, stash, cleanup, extra commits, hook bypass or weaker push gate. Partial earlier effects remain if the conflict emerges later.

## Validation route

For new commits, `git-commit-workflow` owns discovery and authorized execution. Plan mode can discover without executing. For existing commits, select standalone `project-validation` only when the user requests discovery or execution, or applicable project instructions explicitly require local checks for publication. A local test definition or a remote CI rule alone does not establish a local pre-push requirement. Pass the exact checkout/project scope, selected checks and authorization. Project evidence determines whether a check is required. Use the user's explicit validation request or an authorized complete goal covering the inspected ordinary local checks as execution permission. Discovery-only, proposal and a narrow push-only request do not grant new check effects. If a required check lacks execution permission, report it and stop before the dependent write. A plain push with no selected or evidenced required checks retains its five-folder route.

Inspect known validation requirements, owners and blockers before earlier writes. Run a standalone pre-push check against the final selected source after any selected sync. If sync changes the source, reuse earlier evidence only when it covers the final required content. When execution is authorized and the required scope is uncovered, delegate a matching check or stop. A failed, blocked, unrun, missing or out-of-scope required result stops its dependent write. A missing check is not itself a new requirement. Carry each check's command, source, observed directory, tested tree/revision or known scope, result, exit code and artifacts. Record the route as `builder` for `git-commit-workflow`, `standalone` for `project-validation` or `skipped` with a reason. Never infer scope from the current HEAD alone.

## Sequence and owner handoffs

Default applicable dependency order is branch -> commits with validation by `git-commit-workflow` -> explicit sync -> any standalone pre-push validation -> push -> selected request management -> explicit promotion. Unselected steps are skipped with reasons, never marked completed. A stricter user order binds; if it cannot achieve the goal (for example publish a new commit before it exists), resolve the conflict before effects. Do not silently reorder or add a second push.

1. **Branch:** delegate name, pinned source, selected mode and preservation to git-create-branch. Accept verified created/compatible no_op, with verified execution checkout, branch and source OID. Use that checkout for dependent local analysis, staging, checks, sync and push. Refresh its context before acting. Partial/uncertain/nonzero hooks stop dependent work even if the branch exists. No automatic retry or cleanup.
2. **Commit:** delegate the whole workflow to git-commit-workflow. Use its planner handoff with exact ordered groups, evidence, rationale and pending decisions before staging. Preserve intent boundaries, staged-first exclusions, complete-index accounting, message formatting and exact validation coverage. Each requested group needs its own verified commit receipt. A pending group or a required failed/blocked/not_run gate leaves the sequence incomplete. Dirty-worktree checks do not prove another selected tree. Preserve already-created commits if a later group fails.
3. **Sync:** only explicit fetch/fast-forward via git-update-branch. Its clean-state/effect/ref restrictions still bind. PR base is not implicitly sync source. Divergence needs a decision, never merge/rebase/reset/stash. Recognize verified own commit/fast-forward transitions, refresh actual final source and relevant checks, and retain stricter user-pinned constraints. Unexpected source movement stops; an old proposal cannot publish a newly observed tip silently.
4. **Push:** require all selected commit groups and required checks to be verified for their scope before pushing. Pass the fresh final raw full source OID, exact selected destination, actual permission and any required scoped check receipts to git-push-branch. Respect known ancestry, endpoint/hook/signing/clean-state/guard conditions. Missing remote objects do not authorize fetch. Full pinned refspec, normal push and independent verification remain owned there. Equal branch is no_op, not a reason to push again. Only explicit upstream setup permits its two local keys and usable existing mapping checks.
5. **Request:** only selected management, using verified publication, fresh source/target, available template selection evidence, and scoped validation results. Management selects and verifies the title/body format. Do not use pre-commit OID, confuse fork scopes, or invent check coverage. Exact existing open creation match is no_op without inferred edits; incomplete listing is not absence. Selected edit scope remains title/body only. Source movement, provider-interpreted text and failed acknowledgment retain the owner's decisions.
6. **Promotion:** only separately explicit merge, against actual selected existing request and refreshed policy/review/check/method/source gates. Do not equate a comment with authority/readiness, or pending acknowledgment with merged provenance. Keep merge result separate from mutable target containment; no source deletion, queue, release/deployment or cleanup inference.

## Stops and explicit continuation

Before moving to a dependent step, retain the owner outcome and separate its actual attempt, observed effects and verified or still-unknown postconditions. Preserve separate fetch/branch, push/upstream and merge/containment results where applicable. Never collapse a failed verification into overall success. Failure, unexpected effects, stale scope, uncertain response or pending operation stops dependent writes; retain earlier successful effects and report partial/pending/uncertain as appropriate. No automatic rollback/reset/amend/stash/branch deletion/cleanup, retry or background monitoring.

On a later explicit continuation, reobserve actual branch/ref/index/remote/request state through relevant owners and bounded selected read permissions. A retained receipt, checkbox or approving comment is not current proof. Reconcile prior actual effects and derive only remaining authorized work. Already-equal push or exact existing request may yield owner no_op. Lost acknowledgment needs bounded reconciliation; unknown request existence cannot trigger another create. Pending merge cannot trigger a second merge. If live evidence is unavailable, report the unresolved limit and stop. Do not infer a version update, native activation or authenticated hosting from local/test evidence.

## Example and result

“Prepare all selected parser edits by creating feature/parser in the current checkout, push it to the selected remote and open a PR to main” selects needed branch -> complete commit workflow -> normal push -> request. It skips sync, upstream setup and promotion. If all selected edits can be committed and all required owners/effects/checks are available, execute without per-step reconfirmation. If excluded dirty notes are already known, resolve that conflict before creating the branch.

Return:

```text
outcome: planned | completed | no_op | needs_decision | limited | blocked | stopped | partial | pending | uncertain
goal, mode, authorization: selected final scope and per-step permitted effects
owners: exact discovered identifiers and selected installation
steps: requested/skipped/completed/blocked state with real owner outcomes
source, destinations, request: actual full OIDs and exact scoped identities
validation: builder/standalone/skipped, per-check actual evidence and coverage or skip reason
effects: actual attempts and verified versus unknown postconditions
remaining, limitations: unfinished work, focused decisions and evidence/tool limits
```

`completed` requires every requested effect verified, not execution of every optional capability. Use `no_op` when all requested effects are already satisfied and verified without a mutation. Label supplied transcripts as reported evidence; planning never claims live actions. Missing native UI tools use fallback; missing capabilities do not.
