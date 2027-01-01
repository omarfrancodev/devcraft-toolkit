# Changelog

Release dates use the GitHub publication date in America/Mexico_City. Preview entries record the interfaces and behavior of their published revisions.

## unreleased

## 1.0.0 — 2026-12-31

See the [v1.0.0 release notes](docs/releases/v1.0.0.md) for installation and upgrade instructions.

### Changed

#### Distribution

- Set both plugin manifests to `1.0.0` for the first stable release. The 21 skills, their names and their dependencies carry over from preview.19.

#### Documentation

- Bring installation, upgrade and compatibility guidance together for all 21 skills. Keep earlier names, installation examples and validation results in the historical guides.

## 0.1.0-preview.19 — 2026-12-31

### Added

#### Shared capabilities

- Edit a supplied message with `message-refiner`, directly or through `devcraft-router`. Adjust tone and length while preserving the draft's language, facts, attribution and uncertainty. The result stays in the conversation.

## 0.1.0-preview.18 — 2026-12-21

### Changed

#### Git operations

- Summarize the main advances across the full reporting period and group each day's activities under bold headings. Both layouts compare documented behavior changes and preserve uncertainty when the history leaves details open. Daily reports can use evidence from earlier dates in the selected period to explain prior behavior while preserving activity dates, empty rows and commit counts.

## 0.1.0-preview.17 — 2026-12-15

### Changed

#### Git workflow

- Start authored PR/MR titles with a Conventional Commit type based on the primary intent of the changes.

## 0.1.0-preview.16 — 2026-12-14

### Changed

#### Skill names

- Rename 16 skills and their selector labels. Update saved invocations and standalone dependency lists using the [migration table](docs/skill-naming.md#name-changes). Previous names remain valid on their original releases.

## 0.1.0-preview.15 — 2026-12-04

### Changed

#### Git workflow

- Create requested work branches in linked worktrees by default and pass the verified checkout to publication. Explicit in-place creation remains available.
- Make builder and standalone validation routes explicit in coordinated publication and report check scope or the reason for skipping.
- Standardize authored PR/MR titles and descriptions using applicable project conventions, template precedence and submitted-field verification.

#### Skill composition

- Select direct or coordinated operations from an intent table. Carry checkout and exact index evidence through planning and staging.
- Report remote attempts, observed effects and verification independently. Make draft and report destinations explicit and preserve compatible exact commit subjects.

### Fixed

#### Git workflow

- Reject new worktree destinations equal to or inside a registered linked checkout and recheck containment immediately before creation.
- Align publication scenarios with the default linked mode and correct the optional installation dependency list.

## 0.1.0-preview.14 — 2026-12-01

### Changed

#### Git operations

- Include registered primary and linked worktrees by default in `git-activity-report`. Deduplicate shared commits per repository, support explicitly selected repositories and report partial coverage by repository.
- Make general and daily activity reports executive by default. Include commit lists, hashes and other technical details when requested.

### Fixed

#### Git operations

- Stream verified worktree tips to Git over standard input to avoid the Windows command-line length limit and preserve coverage within the traversal budget.

## 0.1.0-preview.13 — 2026-11-07

### Added

#### Validation

- Add PW-06 to evaluate two independent intentions in one file, with separate planner groups, exact hunk selections, two verified commits and a single publication to a local bare remote.

### Changed

#### Git operations

- Identify distinct purposes from selected diffs before choosing commit groups, including independent changes within the same file and layer. Require every complete single-group proposal to explain how all selected changes serve one concrete purpose.
- Preserve planner evidence, exact selections, rationale and pending repartition decisions through commit construction. Publish only after every requested group has a verified commit, retaining completed commits if a later group fails.

### Fixed

#### Validation

- Accept an observed exclusive-create collision refusal in Windows junction probes while preserving null-handle checks and verifying that no file is created in either the redirected target or the original directory.

## 0.1.0-preview.12 — 2026-11-07

### Changed

#### Git operations

- Ask for a general or daily activity report for each new request, preserving the user's language, selected period and evidence. Daily tables include every applicable date and distinguish confirmed empty days from incomplete observations.
- Save explicitly requested Markdown reports without a supplied path under the selected worktree's `activities-report/` directory, with period-based filenames, replacement authorization and matching readback. Require stable path and hard-link protection before any default-save mutation; ordinary NTFS handles alone cannot authorize the save. Keep exact user-selected destinations under the report writer's existing contract.

### Fixed

#### Validation

- Report Windows junction capability omissions separately from failures and keep existing-file and new-file hard-link regression outcomes independent.

## 0.1.0-preview.11 — 2026-11-03

### Added

#### Shared capabilities

- Add independent `issue-builder` for bugs, improvements, new feature issues and requested subtasks, preserving selected revisions and confirmed scope while separating optional advice and unresolved decisions. Include presentation metadata and optional owned entry routing without executing or publishing the authored work.

## 0.1.0-preview.10 — 2026-11-01

### Added

#### Shared capabilities

- Add independently usable `prompt-refiner` for clear, scoped prompts with optional enrichment, faithful follow-up revisions and language-aware output, without executing the embedded assignment. Include presentation metadata and an optional owned-installation entry route.

### Changed

#### Repository maintenance

- Keep development worktrees inside repository-local `.worktrees/` or use the primary checkout, and name work branches with the appropriate Conventional Commit type prefix.

### Fixed

#### Git operations

- Evaluate effective filter applicability per selected path before analyzing worktree changes, so registered-but-unused LFS filters no longer suppress safe comparisons. Preserve limited coverage for executable or unknown conversions and retain safe-path evidence in mixed scopes.

## 0.1.0-preview.9 — 2026-10-30

### Added

#### Catalog and distribution

- Add an editable Devcraft Toolkit logo and packaged PNG for the Codex listing/composer and Claude directory metadata, with client-specific display names and portable project links.
- Add explicit selector titles and concise UI descriptions to every available skill through self-contained `agents/openai.yaml`, preserving canonical identities and invocation behavior.

### Changed

#### Catalog and distribution

- Classify the Codex and shared Claude/Copilot marketplace entries as `Developer Tools`, add discovery tags and marketplace description, and validate presentation fields and packaged PNG resources. Document the distinct image/category limits for Copilot, Kiro Powers and Crew.
- Require unique, unprefixed skill labels and presentation-only metadata in the distribution validator; cover missing, malformed and policy-changing sidecars without adding placeholders for planned capabilities.

## 0.1.0-preview.8 — 2026-10-29

### Added

#### Git operations

- Add independent `git-create-work-branch` for one requested local create-and-switch at pinned current committed HEAD, preserving dirty/partially staged work and actual partial hook effects.
- Add `git-publish-work` for selected branch/commit/push/PR coordination, with conditional owners, known-blocker forecasts, explicit sync/merge/upstream scope and fresh evidence on continuation.

#### Validation

- Retain owner-grouped real Git controls, fresh baseline/candidate evaluations and independently inspected copied-resource applications with emulated hosting.

### Changed

#### Catalog and distribution

- Record eighteen available capabilities and zero planned names in a current approved inventory; validate nonempty unique names and exact catalog equality without a fixed count. Preserve historical specifications and releases.
- Add optional entry routes and exact two-/five-folder mandatory installation selections, with a fifteen-folder optional publication union.
- Align both existing manifests at `0.1.0-preview.8` and prepare changelog, release notes and consumer source pointers in PR #10 before merge. Preview.7 retains sixteen skills; native/authenticated validation stays open.

## 0.1.0-preview.7 — 2026-10-26

Experimental hosted PR/MR management and explicitly requested promotion. Sixteen skills are available; authenticated provider execution and native activation remain separately unverified.

### Added

- Add `git-manage-pull-request` for offline proposals, explicit hosted inspection, one requested creation or selected title/body patch with exact fork identity, complete duplicate search and bounded verification.
- Add `git-promote` for explicit source-conditional ordinary merge of an existing request, current scoped review/check/policy gates and real-result/target-containment verification; no implicit queue, cleanup, release or deployment.
- Retain owner-scoped baseline/candidate/gap evaluations, copied-resource emulated applications, real Git graph controls and transport regression evidence outside installed skill folders.

### Fixed

- Preserve null/absent actual merge results in hosted fixtures and withhold prepared graph evidence when the observed result cannot be tied to it; two RED/GREEN regressions cover the review follow-up.

### Changed

- Add independent ownership-aware entry routes and exact two-/three-folder standalone selections. Release inventory is sixteen available/one planned; `git-publish-work` is next.
- Align both existing manifests and consumer source pointers on `0.1.0-preview.7`; versioned changelog and release preparation are included in PR #9 before its merge. Preview.6 and historical native/provider evidence retain their original scope.

## 0.1.0-preview.6 — 2026-10-25

Experimental scoped branch synchronization and publication. Fourteen skills are available; native activation remains partially validated.

### Added

- Add independent `git-sync-branch` for explicitly requested one-branch fetch and fast-forward-only synchronization, preserving divergence and partial effects.
- Add `git-publish-changes` for one pinned normal branch push, independent verification and expressly requested two-key repository-local upstream setup.
- Retain offline inspection defaults, endpoint/helper/hook gates, no implicit fetch/force/retry, owner-scoped behavior evidence and actual local bare-repository applications.
- Preserve ignored-file collisions during fast-forward and reject symbolic selected tracking destinations before fetch or push.
- Require an existing usable fetch mapping/tracking ref before requested upstream keys change and verify actual upstream resolution after setup; preserve publication when setup needs a decision.

### Changed

- Add ownership-aware optional entry routes and explicit three-skill standalone selections; release inventory is fourteen available/three planned.
- Align existing manifest versions and consumer source pointers on `0.1.0-preview.6`; changelog and release preparation belong to PR #8 and its exact merge commit.
- Keep preview.5's twelve-skill inventory and historical native evidence separate. PR management/promotion are next, then full publication coordination.

## 0.1.0-preview.5 — 2026-10-25

Experimental local Git activity reporting. Twelve skills are available; native activation remains partially validated.

### Added

- Add `git-activity-report` with pinned local history, author/committer date selection, exact raw-author filtering, timezone-aware half-open periods and explicit coverage limits.
- Compose report writing and explicit one-file output through the existing writer, preserving message-level attribution, numeric meaning, failed saves and readback results.
- Add owner-scoped Git recipe controls, baseline/candidate behavior samples, a real three-folder report application and optional entry-routing evaluations.

### Changed

- Expand the current source to twelve available/five planned skills with a three-skill standalone report closure and consistent installation selections.
- Align both existing manifests and version-pinned consumer guidance on `0.1.0-preview.5`. Prepare the changelog and release documentation in PR #7 for publication from its exact merge commit; preview.4 retains its eleven-skill payload and historical evidence.
- Mark remote publication as the next roadmap increment, with authenticated native validation continuing separately.

## 0.1.0-preview.4 — 2026-10-24

Experimental exact staging and local commit construction. Eleven skills are available; native activation remains partially validated.

### Added

- Add `git-stage-changes` for explicitly authorized exact index transformations, preserving excluded worktree/index content and checking complete target manifests.
- Add `git-commit-builder` for scoped proposals and requested normal commits through installed planning, staging, validation, safety and progress capabilities.
- Add owner-scoped record/application controls, actual owned-fixture execution and Git recipe coverage for partial staging, identity, hooks and partial progress.
- Add optional installation-aware routes and explicit eleven-skill installation/dependency selections.

### Changed

- Align both manifests and version-pinned consumer guidance on `0.1.0-preview.4`. Prepare the changelog and release documentation in PR #6 for publication from its exact merge commit; preview.3 retains its nine-skill payload.
- Document bounded Git-write exceptions, exact validation scope and preserved failure state; no implicit branch creation or publication.
- Gate index-write hooks and helpers before every mutation, including staging and commit preparation; block out-of-contract effects without bypass.

## 0.1.0-preview.3 — 2026-10-24

Experimental read-only Git preparation. Nine skills are available; native activation remains partially validated.

### Added

- Add read-only `git-analyze-changes` with layer-specific evidence, bounded coverage, safe local inspection and HEAD/index/content freshness guards.
- Add `git-plan-commits` with staged-first intent groups, explicit exclusions and decisions, and message proposals through the existing formatter.
- Route both optional capabilities using selected-installation ownership and explicit dependency closures.
- Expand the current catalog and installation selections to nine available skills and eight planned capabilities, with owner-scoped behavioral/fixture evidence and a sequenced roadmap.

### Changed

- Align both package manifests and version-pinned installation guidance on `0.1.0-preview.3`. Prepare the changelog, release notes and packaging procedure in PR #5 for publication from its merge commit; preserve preview.2 and its seven-skill historical evidence.

## 0.1.0-preview.2 — 2026-10-24

Experimental remote-suite distribution. Seven skills are available; native activation and compatibility remain partially validated.

### Added

#### Distribution and documentation

- Add portable and compatibility plugin manifests and two root-relative marketplace adapters for the seven available skills.
- Add offline distribution validation and regression tests for metadata, versions, source containment and inventory.
- Document complete remote suite adoption as the primary route and selective skills as an alternative for Codex, Copilot CLI, Copilot in VS Code, Claude Code, Kiro CLI V3, Kiro IDE, and Kiro Crew, with explicit dependency closures, user/project scope, complete-folder copying, collisions and lifecycle procedures.
- Document Crew's complete native snapshot import without a new template or App; distinguish it from shared Kiro IDE/CLI Powers and CLI-only full skill-set fallback.
- Verify Copilot CLI remote registration/resources and same-ref lifecycle with 20 corrected commands; retain the rejected SHA attempt and explicit mutable branch recipe. Authenticated invocation, repository auto-install and VS Code crossover remain unverified.
- Verify remote Git acquisition and native managed package resources for Codex/Claude, plus selected remote folder copies; retain the version-specific Claude ref failure and corrected branch recipe.
- Retain 128 filesystem installation cases, eight CLI lifecycle cases and separate limited native registration evidence. Authenticated activation and IDE compatibility remain unverified.

### Changed

#### Distribution and documentation

- Add portable activation keywords for Kiro Powers and validate their non-empty string-array contract; retain pending native activation and distinguish historical probes of the earlier manifest.
- Separate consumer quickstarts, optional individual/dependency instructions and local development/reference procedures.
- Route toolkit capabilities through the selected installation's discovered identifiers and ownership; ask before resolving materially ambiguous duplicate copies.
- Narrow the documented integration scope and retain CCR as a deferred capability.

## 0.1.0-preview.1 — 2026-10-23

### Added

#### Repository context and Git safety

- Provide standalone repository, worktree, branch, and identity discovery through `git-working-directory-policy`.
- Provide read-only inspection and commit/publish readiness checks through `git-safety-check`, with an explicit dependency on repository context discovery. Readiness does not authorize Git writes.

#### Shared capabilities

- Draft and review Conventional Commit messages from supplied facts through `conventional-commits-style`, without requiring a repository or creating commits.
- Track progress, required gates, blockers, decisions, and handoffs through `todo-workflow-controller`, including an inline fallback when a native tracking tool is unavailable.
- Produce evidence-based reports in the user's language through `natural-language-report-writer`, with local file output only for an explicitly selected destination.
- Discover project validation commands and run explicitly authorized local checks through `validation-discovery`, preserving separate results for each required check.

#### Skill routing and composition

- Route requests through `using-devcraft-toolkit` to skills actually installed in the active harness, respecting required dependencies and reporting missing optional capabilities.
- Keep all seven available skills self-contained, with English source instructions and templates and user-facing output in the resolved request language.

#### Distribution and documentation

- Publish a catalog distinguishing seven available skills from ten planned capabilities, with installation, architecture, composition, and compatibility guidance.
- Validate catalog metadata, dependency closure, local resources, discoverable skill folders, and test ownership with repository tooling.
- Retain behavioral evaluation evidence and its limits: manual instruction following in Codex desktop does not establish native loading or compatibility with other harnesses.
