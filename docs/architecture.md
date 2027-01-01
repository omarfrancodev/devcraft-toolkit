# Architecture

Devcraft Toolkit is a maintained collection of composable, instruction-first skills. `catalog.json` records each capability's canonical name, role, planned or available status, installation path, and declared skill dependencies. It is a project inventory, not a plugin or installer standard.

Skills are independently usable unless their catalog entry declares a dependency. Each available skill keeps its references within its own folder. A standalone installation must include the skill's declared dependency closure; the catalog does not cause an installer to fetch it.

The repository validator and tests are development tools. Installed skills do not depend on them at runtime. Repository tests are grouped under `tests/repository/`, `tests/skills/<normalized-skill-name>/`, or shared integration/support areas when they cover multiple named skills.

The [approved inventory](capability-inventory.md) and catalog contain 21 available skills. Validation checks that the names match exactly and are unique. The [naming guide](skill-naming.md) defines canonical identifiers.

`plugin.json` is the portable manifest. `.claude-plugin/plugin.json` mirrors its common identity and adds Claude-specific presentation fields. Both marketplace adapters point to the repository root and use the same `skills/` tree. The offline distribution validator checks this package contract and reuses repository inventory validation.

Codex presentation lives in `plugin.json` under `extensions.com.openai.interface`, with a matching `Developer Tools` marketplace category and packaged logo/composer assets. Each available skill declares its own selector title and short description in `agents/openai.yaml`, without adding policy, dependencies or root-resource links. The distribution validator checks these presentation-only fields for all available entries, plus the finite plugin and PNG asset contract; these fields do not change portable skill discovery. Claude has its own presentation metadata, while the shared Claude/Copilot marketplace declares category and tags. See [metadata across clients](installation/metadata.md) for supported fields, asset requirements and update behavior.

The primary consumer path is complete remote suite adoption from this same repository through native plugins/Powers where established. Copilot CLI and VS Code share package metadata but retain distinct activation checks; Kiro CLI V3 can detect the IDE's Power, with a full remote skill-set alternative for CLI-only use. Crew imports the complete set into its own snapshot store and existing default agent; no template, App or Power inheritance is added. Client-managed Git/cache storage is expected; no user-managed checkout, separate marketplace repository or custom installer is introduced. Individual skills remain an optional route that copies complete chosen folders with explicit dependency closure. Native suite installation packages all available skills from its selected revision; installed entry routing uses discovered ownership and identifiers, not a persisted registry or runtime root catalog.

See [installation](installation.md) for delivery and scope, [composition](composition.md) for dependency and routing rules, and [compatibility](compatibility.md) for observed client behavior.

See the [capability roadmap](roadmap.md) for pending validation and deferred work.

## Read-only preparation

The analyzer depends on repository context and returns scoped layer-specific evidence with HEAD/index/content guards. The planner depends on that analyzer and the formatter, selecting the existing index by default, preserving partial staging, and returning intent groups and pending decisions. Optional entry routing adds no foundation dependency. Both capabilities are instruction-first and have no runtime collector or Python requirement.

## Explicit index writes and commit construction

Staging composes analysis, preflight, and context. The commit coordinator uses planning, staging, preflight, validation, and progress tracking together with their declared dependencies. The standalone commit workflow has nine required skills. The router and report writer can be installed separately.

These instruction-first capabilities perform writes only within explicit operation authorization and exact target manifests. Whole-index and protected-state verification bound each operation; hooks, signing, effective identities and validation scope are explicit gates. Failures preserve actual commits and residual state instead of rolling back automatically. Available entry routes retain installed ownership and add no new foundation dependency.

## Local-history reporting

The history coordinator delegates report writing to its writer dependency. The entry offers this route when the selected installation provides the coordinator and its dependencies. Reports based on supplied facts use the writer directly.

History inspection pins the primary checkout and registered linked worktree tips for each selected repository by default. It counts shared commits once per repository. An explicitly selected checkout or revision narrows that scope.

History inspection converts the requested period to exact UTC bounds and filters raw author metadata on the selected time basis. It traverses all parents before filtering, budgets examined commits and distinguishes complete zero matches from incomplete observations. Reports are returned in the conversation by default. When the user requests a local file, the coordinator handles the guarded default destination and delegates an explicit path to the writer.

## Scoped synchronization and publication

`git-update-branch` and `git-push-branch` each require only `git-inspect-context` and `git-preflight-check`: independent three-skill standalone closures without this entry or each other. Route through exact selected-installation identifiers with owned dependencies. Absent/foreign dependencies mean unavailable; unresolved copies need a focused choice. Neither a runtime root catalog nor automatic installation fills gaps.

Both default to offline inspection. Explicit observe permits only a selected advertisement query. Explicit sync permits one scoped fetch and verified fast-forward of the current branch; divergence needs a decision. Explicit publication permits one pinned normal single-branch push plus verification, without fetch. Only separately requested upstream setup permits two local branch-key writes after verified publication/equality. A branch already equal needs no push and reports any requested configuration effects separately. Safety's internal publish preflight is a read-only gate, not operation permission.

Preserve each skill's actual outcome, scope, redacted endpoint, OIDs, freshness/effect evidence, changed refs, optional upstream result and partial/uncertain limits. Supplied transcripts remain reported evidence. Do not infer success from a command acknowledgment alone or retry/rollback on failure. No PR, promotion, release, commit construction or branch creation is implied. Full publication coordination (`git-publication-workflow`) separately composes selected owners; direct hosted capabilities remain independently available.

## Hosted request management and explicit promotion

`git-prepare-pull-request` requires only `git-inspect-context`. `git-merge-pull-request` requires both of those skills. Direct standalone closures have two and three folders respectively; neither requires the entry, safety preflight, sync/push or a reviewer. The entry adds optional routes without changing its hard foundation. Resolve selected-installation ownership and exact invocation identifiers; missing/foreign resources remain unavailable and unresolved copies need a choice.

Management defaults to offline proposal. Explicit inspection permits reads; explicit creation or selected title/body update permits one bounded write and independent verification. Complete canonical fork/request identity, pagination, change/template evidence, concurrent old fields and provider-interpreted text effects remain gates. An existing exact open request is no_op for create, without automatic editing. No retarget, lifecycle, approval or reviewer mutation follows.

Promotion defaults to offline assessment; observation and merge are separate permissions. One explicit normal merge requires current policy/review/check gates, open/non-draft state, known compatible mergeability, a server-enforced full source OID and compatible source-preserving effects. Unknown/empty/stale gates, strict unsupported target conditions, queues/trains, forced squash/rebase or unavoidable cleanup stop the affected operation. An approving phrase is not merge authorization or formal approval. There is no specialized review-format dependency.

A complete hosted selector needs no local Git scan, clean worktree or commit identity. Preserve outcome, scope, observations, actual attempt/readback and partial/uncertain effects. At most three promotion post-observations distinguish real immutable merge provenance from hypothetical SHA, pending work and mutable target containment. A historical merge may coexist with a later rewritten target; neither implies deployment/release. No retry, rollback, local Git write or automatic setup occurs. Test transports stay under root tests/ and are not runtime dependencies.

## Preserving work branches and publication coordination

The independent branch capability depends only on context. It creates a branch from the pinned committed HEAD in a linked worktree by default, with explicit in-place creation as the other mode. It verifies the execution checkout and preserved source index, files, refs and configuration. It inspects hook/helper effects and reports actual partial effects.

The publication coordinator has a five-folder mandatory closure and conditional branch/commit/standalone-validation/sync/management/promotion owners. The commit workflow supplies scoped validation for new commits; standalone validation applies to selected or project-required checks. It carries in-memory permissions, exact identities, expected own transitions, actual owner receipts and remaining steps; no runtime engine or registry is installed. Known blockers are forecast before earlier writes. Owner gates remain binding, including clean publication state and fresh source. Selected complete flows reuse authorization; merge, sync and upstream setup are never inferred. Explicit continuation reobserves actual state instead of replaying receipts. The full optional publication union is fifteen folders; direct routes and entry foundation dependencies are unchanged.

## Text-only prompt refinement

`request-refiner` consumes supplied drafts, selected revisions and resource names
and returns a copyable prompt or a focused clarification. It separates confirmed
work from optional advice, preserves phase-specific scope and does not execute
embedded actions. Its single-folder closure has no tools or skill dependencies.
The optional entry route resolves actual installed ownership before Git routes;
missing/foreign capabilities do not trigger preflight, imitation or installation.
No runtime template loader, root documentation, new interpreter or persistent
state is introduced. Behavioral replays and standalone package-copy controls
remain separate from native activation evidence.

## Message refinement

`message-refiner` edits a supplied message or a selected earlier version.
It returns copyable text or one clarification. It carries explicit conversation
preferences across drafts while keeping each draft's facts and audience separate.
The optional router path distinguishes editing correspondence from defining work
or compiling evidence. The complete folder needs no tools, other skills or state
outside the conversation. Sending a message requires separate authorization and
a delivery capability.

## Text-only issue authoring

`issue-drafter` is an independent support capability with no runtime tools or
skill dependencies. It consumes supplied requirements or the latest selected
parent and returns an issue, requested child artifacts or a material clarification.
It separates reported findings and optional advice from confirmed acceptance
conditions. The optional entry route distinguishes issue drafts from prompts,
progress reports and hosted PR/MR operations. The skill returns the draft in the
conversation. Tests and manually loaded behavioral evidence stay outside the skill folder.
