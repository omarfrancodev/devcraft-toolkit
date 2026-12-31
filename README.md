# Devcraft Toolkit

A modular toolkit of composable skills for repository context, Git inspection and planning, exact authorized staging, requested local commits, scoped branch synchronization and publication, hosted PR/MR management and explicit promotion, project validation, reporting, message and prompt refinement, issue authoring, and portable progress tracking. Compatibility is recorded only for harnesses actually exercised.

This source targets [v0.1.0-preview.19](docs/releases/v0.1.0-preview.19.md) and adds `message-refiner` for editing correspondence. Git activity reports retain worktree coverage and executive summaries. Default saves require protection against concurrent hard links. Ordinary NTFS handles alone do not meet that requirement. CCR integration remains deferred.

Skill definitions and default templates use English. User-facing content follows an explicit language preference or the language of the user's request, defaulting to English when neither can be determined. Tests are maintained outside individual skill directories, grouped by the owning skill and then by test scope; repository infrastructure and cross-skill coverage have separate shared groups.

The [inventory](docs/capability-inventory.md) lists all twenty-one skills in this source. Start with `devcraft-router` to select one. See the [naming conventions and migration table](docs/skill-naming.md) for the sixteen identifiers that changed after preview.15. Check the [catalog](catalog.json), [architecture](docs/architecture.md), [language behavior](docs/language.md) and [compatibility evidence](docs/compatibility.md) for implementation details.

The [capability roadmap](docs/roadmap.md) links the self-contained designs and plans for upcoming increments.

## Install the complete suite

Install the complete toolkit directly from GitHub using your client's documented route. Native plugins/Powers deliver all available skills from the selected source; Crew imports the complete skill set. Kiro CLI without an IDE has an explicit full-set alternative. No user-managed clone is needed.

Choose [Codex](docs/installation/codex.md), [Copilot CLI](docs/installation/copilot-cli.md), [Copilot in VS Code](docs/installation/copilot-vscode.md), [Claude Code](docs/installation/claude-code.md), [Kiro CLI V3](docs/installation/kiro-cli.md), [Kiro IDE](docs/installation/kiro.md), or [Kiro Crew](docs/installation/kiro-crew.md). The [installation overview](docs/installation.md) explains scope and the Kiro project fallback.

Remote recipes use the skill names in the selected revision. Preview.16 introduced the new names. See [version-pinned sources](docs/releases/v0.1.0-preview.19.md#version-pinned-sources) for tag availability and [earlier preview sources](docs/installation/preview.md) for historical evidence. Native activation remains partially validated. The toolkit does not claim an official catalog listing.

Need selected capabilities instead? Use [individual skill installation](docs/installation/individual-skills.md). Package contributors and manual-copy users can use [local development/reference](docs/installation/development.md).

## Preview versions

[Preview.19](docs/releases/v0.1.0-preview.19.md) includes 21 skills. Use a checkout containing `message-refiner` until the version tag is available.

[v0.1.0-preview.18](https://github.com/omarfrancodev/devcraft-toolkit/releases/tag/v0.1.0-preview.18) expands Git activity summaries and daily descriptions, including comparisons supported by evidence from different dates. See the [changelog](CHANGELOG.md), [release details](docs/releases/v0.1.0-preview.18.md) and [installation guide](docs/installation.md).

Preview.6 introduced independent synchronization and push. Synchronization performs an explicitly requested one-branch fetch and eligible fast-forward only. Publication sends one pinned commit to one branch and verifies its effective endpoint. Each has an independent context/safety closure of three skills and defaults to offline inspection. Ignored-file collisions and symbolic tracking destinations stop affected writes. Requested upstream setup requires an existing usable mapping/ref and actual resolution; incomplete setup preserves verified publication and actual state. See the [design](docs/superpowers/specs/2026-10-25-git-sync-publish-design.md), [plan](docs/superpowers/plans/2026-10-25-git-sync-publish.md) and [roadmap](docs/roadmap.md).

[Preview.9](docs/releases/v0.1.0-preview.9.md) introduced plugin branding and skill-selector labels while retaining eighteen skills. Earlier [preview.8](docs/releases/v0.1.0-preview.8.md) introduced work branches/publication coordination with eighteen skills; [preview.7](docs/releases/v0.1.0-preview.7.md) retains sixteen skills; [preview.6](docs/releases/v0.1.0-preview.6.md) retains fourteen skills, and [preview.5](docs/releases/v0.1.0-preview.5.md) retains twelve skills with local-history reporting. [Preview.4](docs/releases/v0.1.0-preview.4.md) retains eleven skills with staging and local commit construction, [preview.3](docs/releases/v0.1.0-preview.3.md) has nine, [preview.2](docs/releases/v0.1.0-preview.2.md) has seven, and preview.1 is source-only. Historical native registration/resource evidence does not establish activation of added skills.

## Preparing and merging pull requests

`git-prepare-pull-request` proposes or observes a selected PR/MR and may create it or edit selected title/body fields when explicitly requested. Authored text follows applicable project formatting and uses the bundled structure as a fallback. The owner verifies the submitted fields. Its direct closure has two folders: management and context. `git-merge-pull-request` adds a third folder and may perform one expressly requested source-conditional normal merge of an existing request after current policy/review/check gates. Both default to offline assessment, preserve local work and do not imply push, branch cleanup, release or deployment.

See the [approved design](docs/superpowers/specs/2026-10-25-git-pr-promotion-design.md), [plan](docs/superpowers/plans/2026-10-25-git-pr-promotion.md), [standalone selections](docs/installation/individual-skills.md) and [evidence limits](docs/compatibility.md). The changelog and release preparation belong to PR #9; its exact merge commit is the tag/asset source. Preview.6 retains fourteen skills and historical native probes keep their original scope.

## Work branches and publication coordination

`git-create-branch` creates a branch at the current committed HEAD in a linked worktree by default. Explicit in-place creation preserves partial staging and local work in the selected checkout. `git-publication-workflow` carries the verified checkout through preparation, selected validation, push and PR/MR work. Validation goes through `git-commit-workflow` for new commits and stays conditional for existing commits. The coordinator forecasts known blockers before earlier writes and preserves actual partial effects.

Standalone branch creation needs two folders; basic coordination needs five. Additional owners are conditional on the selected flow. See the [design](docs/superpowers/specs/2026-10-26-git-work-publication-design.md), [plan](docs/superpowers/plans/2026-10-26-git-work-publication.md), [composition](docs/composition.md) and [exact installation selections](docs/installation/individual-skills.md). Native activation and authenticated provider validation remain open.

## Message refinement

Use `message-refiner` to shorten an email, clarify a team announcement or adjust the tone of a reply. Supply the message and any constraints, such as “Make this more diplomatic and keep the deadline.” Follow up with edits or supply a new draft. You get the revised text in the draft's language by default. Nothing is sent.

The [standalone folder](skills/message-refiner/SKILL.md) has no dependencies. Choose it for direct use or select it through `devcraft-router`.

## Request refinement

`request-refiner` turns supplied drafts into clear, ready-to-copy prompts, keeps
suggestions optional, applies revisions consistently and preserves the user's
language and execution boundaries. It does not carry out the embedded task.
It is independently installable with no dependencies. See the [design](docs/superpowers/specs/2026-10-31-prompt-refiner-design.md),
[plan](docs/superpowers/plans/2026-10-31-prompt-refiner.md) and
[individual selection](docs/installation/individual-skills.md).

## Issue authoring

`issue-drafter` writes ready-to-copy bugs,
improvements, feature issues and requested subtasks. It preserves selected
revisions and confirmed scope while separating optional advice and unresolved
decisions. It returns conversation text without implementation or tracker actions.
Its standalone selection is one folder with no dependencies. See the [design](docs/superpowers/specs/2026-11-03-issue-builder-design.md),
[plan](docs/superpowers/plans/2026-11-03-issue-builder.md) and
[installation selection](docs/installation/individual-skills.md).
