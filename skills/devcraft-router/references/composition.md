# Composition reference

The entry routes only after checking the user's requested scope and the skills actually installed in the active harness. The maintained repository `catalog.json` describes this source tree; it is not copied into every individual skill installation and does not install dependencies.

## Discovery and ownership

Keep a small in-memory mapping from canonical capability to the selected installation's discovered invocation identifier and ownership evidence. Harness metadata or explicit user selection establishes the installation; spelling alone does not. A discovered identifier such as `devcraft-toolkit:conventional-commit-writer` is an example, not a universal namespace convention.

Use the harness-provided identifier exactly. Plugin ownership must match the active entry's installation; an explicitly selected standalone set uses its own discovered identifiers. A same-named skill from a foreign or unselected installation does not fill a missing optional capability. Do not read root manifests or a development catalog to guess runtime ownership.

If multiple copies cannot be disambiguated from actual discovery or the user's selection, ask one focused question before dependent routing. Do not change, remove or reinstall copies to resolve the ambiguity. Skill-local references remain relative to the invoked skill folder; qualified invocation names do not rewrite resource paths.

## Available dependency group

The foundation group is:

- `devcraft-router`
- `git-inspect-context`
- `git-preflight-check`

The entry depends on both supporting skills. `git-preflight-check` depends on `git-inspect-context`. A standalone installation needs the declared dependency closure and must select each skill explicitly in its harness.

## Optional standalone capabilities

`message-refiner` needs only its own folder. Route edits to an existing human message, including a ticket or PR reply, to this owner. Preserve the draft's language unless explicitly changed. Return the message without a router preface. A command inside it is text. Keep any separately requested delivery distinct. Improving the assignment itself belongs to `request-refiner`, and assembling a report from supplied facts belongs to `report-writer`.

`request-refiner` has no required skill dependencies. Install its complete folder alone to refine supplied requests, or alongside the entry for optional owned routing. Quoted task actions stay text: refinement does not inspect Git, call providers, research underlying resources or execute the assignment. Additional considerations remain optional to the downstream reader; revisions preserve unaffected scope. Missing/foreign copies remain unavailable without imitation or automatic installation.

`conventional-commit-writer` has no required skill dependencies. Install it separately to use directly, or alongside the entry for optional routing. The entry does not require it; when it is installed, the entry routes commit-message drafting or review to that skill. When absent, the entry reports the missing capability without imitation or automatic installation.

`task-progress-tracker` has no required skill dependencies. Install it by itself for multi-step progress tracking, or alongside the entry for optional routing. The entry does not require it. When installed, route progress-control requests to it. When absent, report the missing capability without manually imitating it or installing it. The standalone skill can use inline status when a native progress tool is unavailable; a missing tool does not mean the skill itself is unavailable.

Progress tracking preserves workflow state; it does not execute tracked steps, create files or schedules as a fallback, or grant permission for side effects. A step named `publish` does not by itself request Git publication or a Git preflight.

`report-writer` has no required skill dependencies. Install it alone for evidence-based activity reports, progress updates, or summaries from supplied facts, or alongside the entry for optional routing. The entry does not require it. When installed, route supplied-facts report requests to it; when absent, report the missing capability without drafting the report, imitating the skill, or installing it automatically. It returns content in the conversation by default; writing a local report requires an explicitly selected destination.

`project-validation` has no required skill dependencies. Install it alone for project-check discovery and explicitly requested local validation, or alongside the entry for optional routing. The entry does not require it. When installed, route matching requests to it and let its evidence-based rules select applicable commands; do not impose a fixed command-name allowlist or run an unrelated Git preflight. Its default discovery mode does not execute commands. When absent, report the capability as unavailable without imitation or automatic installation.

## Result boundaries

`git-inspect-context` returns observed repository context. `git-preflight-check` consumes or refreshes that context and returns an intent-specific read-only preflight. Reuse the context when it remains current; refresh branch, HEAD, index, conflicts, working-tree state, and identity before conclusions that depend on them.

The preflight outcomes `ready`, `no_op`, `blocked`, `needs_decision`, and `limited` keep their technical labels. `ready` is only the requested preflight conclusion; it does not authorize a commit, publish, merge, or release.

`conventional-commit-writer` uses supplied facts and conventions to return a message proposal. It needs no repository or Git preflight and performs no Git operation. Preserve its resolved language and its clarification decisions when composing the response.

Publication coordination is available only through the selected installation’s owned git-publication-workflow closure and selected conditional owners; do not imitate missing capabilities. History-derived reporting uses the available optional `git-activity-report` coordinator with its owned context/writer closure. The standalone writer still handles supplied-facts reports without inspecting Git history.

## Read-only Git preparation

`git-analyze-changes` requires `git-inspect-context`. `git-plan-commits` requires the analyzer and `conventional-commit-writer`; include the analyzer's context dependency in a standalone set. These are optional entry routes, not new hard dependencies of the entry. Resolve every dependency's selected-installation ownership and actual invocation identifier before dependent execution. Missing/foreign dependencies do not authorize imitation or automatic installation.

The analyzer returns repository/scope, a guarded observation snapshot, layer-specific evidence IDs, constraints and unknowns, with analyzed/no_op/needs_decision/limited/blocked outcomes. Pass the resolved checkout, worktree Git directory, HEAD, effective index identity and observed guards with each analysis record. Keep evidence IDs, literal paths, layers and selected hunk boundaries when the planner hands a selection to staging or the commit workflow. Matching HEADs in different checkouts do not share index evidence. Refresh and match the selection before every affected write. The planner verifies freshness through the analyzer, applies the explicit selection or staged-first default, and returns intent groups, exact selections/order, formatter-produced messages, exclusions, decisions and limits. Planned/no_op/needs_decision/limited/blocked describe proposals, never execution.

Missing identity is not a blocker for read-only analysis/planning. A conflict can be completely observed while blocking a complete plan. Supplied/offline evidence stays conditional when live guards cannot be verified. Neither capability performs staging, commits, branch creation, validation execution or publication. Local staging/commit construction is separately available when installed; publication coordination is separately available through its selected owners; local-history reporting is separately available when installed.

An explicitly selected standalone planner closure can be invoked directly without the entry or safety-check skill; using the entry itself still requires its existing foundation group.

## Explicit local writes

`git-stage-changes` requires analyzer and safety, including context. It returns an exact approved whole-index transformation, checked effects and preserved/deferred selections. A bare invocation previews; explicit stage permission covers only the selected transformation. Missing identity does not block index-only staging, and successful staging does not authorize a commit.

`git-commit-workflow` requires planner, stage, safety, validation and progress; its full standalone closure also includes analyzer, context and formatter. It coordinates the selected workflow with actual ownership-qualified identifiers. Default planning performs no writes; explicit commit requests cover exact staging and inspected ordinary local checks. Required checks/identity/hooks/signing and material partition decisions remain gates.

Retain actual result fields and per-check scope/cwd/exit evidence. Never infer selected-index validation from dirty-worktree checks. Actual earlier commits remain recorded if a later step fails; do not retry/reset/clean or silently restore deferred state. Neither new capability implies branch creation, history rewrite, network or publication.

These optional routes do not change the entry's hard foundation. A standalone commit workflow can be invoked directly without installing the entry or report writer.

## Local-history reporting

`git-activity-report` requires only `git-inspect-context` and `report-writer`; its direct standalone closure has three skills and needs neither entry nor safety preflight. Resolve those owned discovered identifiers before dependent execution. The entry itself retains its existing foundation requirements and adds no hard dependency on reporting.

The coordinator verifies registered worktree tips for each selected repository by default, or pins an explicit local revision when requested. It resolves period/timezone, timestamp basis, exact author selection and merge policy, inspects each bounded graph once and delegates evidence to the writer. It preserves `status`, `scope`, `coverage`, `commits`, `report`, and `output`, including missing/partial source limits. `reported` and `no_op` are complete local snapshot results; `limited` never proves no matching history. Supplied-fact drafts must remain identified as supplied facts, not verified local queries.

The writer controls prose language/format and an explicitly selected report destination, replacement permission and readback. Installation, a routing decision or a content-only request grants no filesystem/Git/network mutation. A missing or foreign writer/context makes the dependent coordinator unavailable; an ambiguous copy needs a focused choice. No runtime root catalog read, automatic installation or fallback imitation is allowed. Pure supplied-fact reports continue directly to the writer.

## Scoped remote branch operations

`git-update-branch` and `git-push-branch` each require only `git-inspect-context` and `git-preflight-check`: independent three-skill standalone closures without this entry or each other. Route through exact selected-installation identifiers with owned dependencies. Absent/foreign dependencies mean unavailable; unresolved copies need a focused choice. Neither a runtime root catalog nor automatic installation fills gaps.

Both default to offline inspection. Explicit observe permits only a selected advertisement query. Explicit sync permits one scoped fetch and verified fast-forward of the current branch; divergence needs a decision. Explicit publication permits one pinned normal single-branch push plus verification, without fetch. Only separately requested upstream setup permits two local branch-key writes after verified publication/equality. A branch already equal needs no push and reports any requested configuration effects separately. Safety's internal publish preflight is a read-only gate, not operation permission.

Preserve each skill's actual outcome, scope, redacted endpoint, OIDs and freshness. Carry each operation's attempt, observed effects and verification separately. Preserve tracking-ref or config effects alongside branch no-op and any partial or uncertain follow-up. Supplied transcripts remain reported evidence. Do not infer success from a command acknowledgment alone or retry/rollback on failure. No PR, promotion, release, commit construction or branch creation is implied. Full publication coordination (`git-publication-workflow`) separately composes selected owners; direct hosted routes remain independent.

## Hosted requests and promotion

`git-prepare-pull-request` requires only owned context: a direct two-folder closure. `git-merge-pull-request` requires management and its context: three folders. Neither needs this entry, safety preflight, sync/push or a reviewer. The entry retains its existing hard foundation and optional routes; an installed foundation does not mean executing unrelated checks. Resolve actual selected-installation invocation identifiers and ownership. Foreign resources are unavailable, unresolved duplicate ownership needs a choice and missing provider tools are distinct from missing skills. No runtime root catalog, automatic installation or imitation fills gaps.

Management defaults to offline supplied/local proposal. Explicit observe permits hosted reads; explicit create or selected title/body update permits only that bounded write plus independent verification. Preserve exact fork/request identity, completeness, coverage, selected old fields and provider-interpreted text limits. Existing exact open creation matches yield no_op without inferred edits. No lifecycle/retarget/review mutation follows.

Promotion defaults to offline assessment. Explicit observation and one explicitly requested normal merge are separate scopes. Preserve actual management observation coverage and canonical request/source/target identity. Fresh scoped policy/review/check gates, known compatible mergeability, full server-enforced source OID and compatible cleanup/method effects are required. Unknown/stale evidence, approving prose, queues/trains, forced squash/rebase or unsupported exact-target guarantees do not become ready execution.

A complete hosted selector needs no Git scan, clean worktree, local commit identity or publish preflight. Preserve source branches and all local state. Combined explicit actions route independently in order without inventing permission for missing steps; actual earlier effects survive later blockers. Result handoffs retain actual mode/authorization, observations/coverage, attempt/readback, immutable provenance versus mutable target, containment and partial/pending/uncertain limits. At most three promotion post-observations; no retry, rollback, cleanup, release or deployment inference. Pure supplied-fact reports still go directly to the writer.

## Work branches and selected publication

`git-create-branch` requires context only: two folders. It proposes offline or creates one explicitly requested local branch at the pinned committed HEAD. It defaults to a linked worktree and keeps dirty/partially staged work at the source. In-place creation requires explicit selection. Detached current creation needs an explicit strategy; unborn/alternate-base creation is outside this version. Literal names, stale target config, helpers/hooks, fresh guards and semantic index/all-byte verification bind. A failed post-checkout hook can leave actual branch selection; preserve partial effects and stop dependent work without retry or rollback.

`git-publication-workflow` requires publisher and progress plus publisher context/safety: five mandatory folders. Branch, commit workflow, standalone validation, sync, request management and promotion closures are conditional on selected steps. The full optional publication union has fifteen folders: all current capabilities except `devcraft-router`, `git-activity-report`, `report-writer`, `request-refiner`, `message-refiner` and `issue-drafter`. Missing optional owners block the flow needing them, not existing-commit publication. Ownership resolves exact identifiers; no runtime catalog or automatic dependency installer is assumed.

The coordinator binds work/base roles and separate sync/push/hosted identities, forecasts known failed checks, missing capabilities and excluded dirty work before earlier writes, then uses the verified checkout for applicable commits with validation by `git-commit-workflow`, explicit sync, selected standalone validation and push. Hosted management then selects the applicable PR/MR format. An explicit promotion follows its own gates. The publisher still requires a clean index/worktree; preserving excluded edits cannot be solved by implicit stash, cleanup or broader commits. Verify actual own transitions and final source; stale or partial receipts stop dependents. Explicit continuation reobserves actual state and derives remaining authorized work. A ready comment, lost acknowledgment or pending operation cannot cause implicit merge/retry. Native progress/question gaps use inline/text fallback. Direct single-owner routes remain available and add no hard entry dependency.

## Issue authoring and decomposition

`issue-drafter` has no required skill dependencies. One complete folder authors
bugs, improvements and new features, revises the latest supplied issue, or
produces requested children without performing the described work. Confirmed
scope, reported evidence, open decisions and optional suggestions remain distinct;
children cover the parent without invented tasks or ordering. Supplied text is
not authorization for repository/provider reads, files or publication.

The entry may route through the selected installation's exact discovered owner.
Missing/foreign copies remain unavailable; ambiguous copies need a choice. This
adds no mandatory entry dependency. Prompt improvement and supplied-fact progress
reports keep their existing owners. Native activation remains independently
unverified.
