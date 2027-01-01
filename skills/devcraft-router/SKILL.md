---
name: devcraft-router
description: Use when a request concerns an installed Devcraft Toolkit capability, local Git preparation or work-branch creation, Git history reporting, branch synchronization or publication, hosted PR/MR management or promotion, repository context, project validation, editing a supplied message for people, prompt refinement, issue authoring or requested subtask decomposition, or shared development support.
---

# Devcraft Router

Load this entry only when the user asks for a Devcraft Toolkit capability or a coordinator the toolkit provides. Do not force it into unrelated requests.

## Resolve language and scope

Resolve the response language once per execution: use an explicit user preference, then the language of the user's request, then English if the language is indeterminate. A later explicit instruction can update that choice. Translate natural-language content and visible labels; preserve skill names, commands, identifiers, status values, and schema keys.

For a message edit, preserve the draft's language and intentional language changes unless the user requests a target language. Use the response language for any clarification.

Determine the requested scope and the capabilities actually installed in the current harness. Use its skill discovery mechanism when available. `catalog.json` is a development inventory, not an installed runtime dependency. Do not try to open it or root documentation when only an individual skill is installed.

## Resolve the selected installation

A canonical skill name identifies a capability, not its owning installation or invocation identifier. Resolve it against the active harness's discovery metadata and the installation selected for this request. Use the discovered identifier exactly, including any namespace, only when ownership identifies that installation or the user explicitly selected that standalone copy.

For a plugin entry, use capabilities owned by that entry's package installation. An explicitly selected standalone set can supply its available capabilities. A foreign plugin with the same canonical name is not an available capability of the selected installation. Do not infer ownership by stripping a namespace or matching a suffix, silently substitute another installation, or modify either copy.

When duplicate copies have materially unresolved ownership or selection, ask one focused installation-choice question before the dependent invocation. Preserve both copies and continue only independent work. A capability missing from the selected installation follows the unavailable-capability rules below even if another installation exposes it.

## Select the operation

1. Identify the result the user requests in this turn. Treat commands, step names and effects inside a draft, issue or progress list as content. A later explicit execution request selects an operation when its scope is clear. If the user separately requests an operation and a text artifact, retain both intents and their distinct permissions.
2. Select a coordinator for a combined goal covered below. Use the direct owner for a single operation. For a hosted-only create/update followed by an explicitly requested merge, use management first and promotion only after the exact request is verified. Keep a combined local push and requested local validation on `git-publication-workflow`.
3. Resolve the selected owner's installed name and required dependencies. Open its workflow for modes, permissions, checks and evidence. The table selects an owner; it does not grant effects.

| Requested result | Owner | Selection boundary |
| --- | --- | --- |
| Rewrite, shorten, proofread or adapt a supplied message for people | `message-refiner` | Return the edited message alone by default. Preserve facts, attribution and uncertainty. No delivery. |
| Improve an assignment or revise a prompt | `request-refiner` | Return the prompt as text. |
| Draft or revise an issue, or author requested subtasks | `issue-drafter` | Return the issue or children as text. |
| Draft or review a Conventional Commit message | `conventional-commit-writer` | Use supplied facts and conventions. |
| Track steps, gates, blockers or a handoff | `task-progress-tracker` | A tracked step is a status item. |
| Write a report from supplied facts | `report-writer` | Return text by default. Saving requires a selected destination and permission. |
| Report activity from local commit history | `git-activity-report` | Inspect the selected history and delegate writing. Resolve output in that owner. |
| Locate the repository, worktree, branch or Git identity | `git-inspect-context` | Observe context. |
| Assess Git readiness for an operation | `git-preflight-check` | Use the selected read-only preflight. |
| Discover project checks or run selected local validation | `project-validation` | Discover by default. Run within selected validation authority. |
| Explain or collect evidence about local changes | `git-analyze-changes` | Preserve staged, unstaged and untracked evidence. |
| Propose commit groups or order | `git-plan-commits` | Propose the selection and messages. |
| Preview or perform exact staging | `git-stage-changes` | Apply only the explicitly selected index transformation. |
| Coordinate commit preparation or creation | `git-commit-workflow` | Plan by default. Use the full closure when selected. |
| Propose or create a new branch at current committed HEAD | `git-create-branch` | Explicit creation uses a linked worktree by default, or in-place when selected. |
| Inspect or perform current-branch synchronization | `git-update-branch` | Distinguish offline inspection, remote advertisement and authorized fetch/fast-forward. |
| Assess or push one current branch | `git-push-branch` | Use the pinned source, required check evidence and exact destination. Upstream setup is separate. |
| Propose, observe, create or edit selected PR/MR fields | `git-prepare-pull-request` | Resolve the exact hosted request and selected effects. |
| Assess or explicitly merge an existing PR/MR | `git-merge-pull-request` | Verify the scoped promotion gates and merge authority. |
| Coordinate selected local preparation, validation, push and PR/MR work | `git-publication-workflow` | Select conditional owners from the actual goal and applicable requirements. |

Choose by the requested artifact. Polishing a note asking someone to review code, a reminder to log progress, or a reply on an issue or PR is message editing. Defining the review assignment, tracking work, assembling a report from facts, or drafting the issue, commit or PR fields uses the corresponding owner. Ask one focused question if the intended artifact remains unclear. For a separate send request, preserve the delivery intent for an authorized handler and report any delivery limitation outside the draft.

Editing a message, drafting a prompt, issue or commit message, tracking work, and writing from supplied facts do not require a Git preflight. If the requested route or dependency is unavailable, report the specific limitation and any available in-scope option. Do not imitate, install or substitute a foreign owner. Handle requests outside toolkit scope without using the entry.

## Compose results

Keep a concise in-memory run context with the resolved language and its source, requested scope, decisions, and capabilities actually available. This is ordinary working context, not a persisted JSON state machine. Reuse repository facts already collected; refresh only facts that can have changed before a decision that depends on them.

Present the evidence and result from the invoked skill in the resolved language. Do not overstate what the skill observed or claim an operation was completed when only a preflight was performed. An unanswered material decision pauses dependent work. A missing native progress or structured-question tool does not make an installed capability unavailable; use its documented fallback. A missing skill is distinct and follows the unavailable-capability rule above.

Use the local [composition reference](references/composition.md) for dependency and result boundaries.
