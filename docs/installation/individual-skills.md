# Alternative: individual skills

Use this route only when you want selected capabilities instead of the native suite, or the explicit project skill-set fallback. For the usual complete installation, start with [the native suite](../installation.md).

## Remote source and requirements

The examples use the default branch. To install a published version, use the tree URL for its tag and the skill names and dependencies from that revision. Check the [release's source selection](../installation.md#choose-a-source) and the [migration table](../skill-naming.md#name-changes) if upgrading from an older version. CLI examples use Node.js >=22.20.0, npm and Skills CLI 1.7.4. [Local development](development.md#manual-complete-folder-copying) covers manual copying.

Crew uses its [native individual/full importer](kiro-crew.md), not an assumed external installer selector. Its default user store is `~/.kiro/crew/skills/`; active-project `.kiro/skills/` requires Crew's project-skill enablement and trust. Use exact imported paths and dependencies.

Run from the selected project's root. This PowerShell example selects Codex; choose the documented selector for your client:

| Client | Selector | Project folder | Manual user folder |
| --- | --- | --- | --- |
| Codex | `codex` | `.agents/skills/` | `~/.agents/skills/` |
| Copilot CLI and VS Code | `github-copilot` | `.agents/skills/` | `~/.copilot/skills/` |
| Claude Code | `claude-code` | `.claude/skills/` | `~/.claude/skills/` |
| Kiro CLI V3 and IDE | `kiro-cli` | `.kiro/skills/` | `~/.kiro/skills/` |

```powershell
$toolkitSource = 'https://github.com/omarfrancodev/devcraft-toolkit'
$toolkitAgent = 'codex'
npx --yes skills@1.7.4 add "$toolkitSource" --skill report-writer --agent "$toolkitAgent" --copy
```

For the same skill in user/global scope:

```powershell
npx --yes skills@1.7.4 add "$toolkitSource" --skill report-writer --agent "$toolkitAgent" --copy --global
```

The leading npm `--yes` permits acquisition of the pinned CLI; Skills remains interactive. Inspect the selected destinations before confirming and explicitly authorize replacement of existing content. `--copy` avoids Windows symlink privilege requirements; source changes do not automatically update copies.

## Explicit dependency selection

| Requested skill | Names to pass after --skill |
| --- | --- |
| `devcraft-router` | `devcraft-router git-inspect-context git-preflight-check` |
| `git-preflight-check` | `git-preflight-check git-inspect-context` |
| `git-inspect-context` | That name only |
| `conventional-commit-writer` | That name only |
| `task-progress-tracker` | That name only |
| `report-writer` | That name only |
| `request-refiner` | That name only |
| `message-refiner` | That name only |
| `issue-drafter` | That name only |
| `project-validation` | That name only |
| `git-create-branch` | `git-create-branch git-inspect-context` |
| `git-publication-workflow` | `git-publication-workflow git-push-branch task-progress-tracker git-inspect-context git-preflight-check` |
| `git-update-branch` | `git-update-branch git-inspect-context git-preflight-check` |
| `git-push-branch` | `git-push-branch git-inspect-context git-preflight-check` |
| `git-prepare-pull-request` | `git-prepare-pull-request git-inspect-context` |
| `git-merge-pull-request` | `git-merge-pull-request git-prepare-pull-request git-inspect-context` |
| `git-activity-report` | `git-activity-report git-inspect-context report-writer` |
| `git-analyze-changes` | `git-analyze-changes git-inspect-context` |
| `git-plan-commits` | `git-plan-commits git-analyze-changes git-inspect-context conventional-commit-writer` |
| `git-stage-changes` | `git-stage-changes git-analyze-changes git-preflight-check git-inspect-context` |
| `git-commit-workflow` | `git-commit-workflow git-plan-commits git-stage-changes git-preflight-check project-validation task-progress-tracker git-analyze-changes git-inspect-context conventional-commit-writer` |

The installer does not resolve `catalog.json` dependencies. Supply every name in the selected row and keep each folder complete, including its references and assets.

[Preview.19](../releases/v0.1.0-preview.19.md#version-pinned-sources) introduced `message-refiner`. Install just that folder to edit a message directly. To route the same request, also install `devcraft-router`, `git-inspect-context` and `git-preflight-check` from the same revision.

## Complete skill-set fallback

When the native project suite is unavailable, use the list below to select all 21 skills. To pin the selection to v1.0.0, set `$toolkitSource` to `https://github.com/omarfrancodev/devcraft-toolkit/tree/v1.0.0` before running the command. For other revisions, match the list to the catalog at the chosen source.

```powershell
$toolkitSkills = @('devcraft-router', 'git-inspect-context', 'git-preflight-check', 'conventional-commit-writer', 'task-progress-tracker', 'report-writer', 'project-validation', 'git-analyze-changes', 'git-plan-commits', 'git-stage-changes', 'git-commit-workflow', 'git-activity-report', 'git-update-branch', 'git-push-branch', 'git-prepare-pull-request', 'git-merge-pull-request', 'git-create-branch', 'git-publication-workflow', 'request-refiner', 'message-refiner', 'issue-drafter')
npx --yes skills@1.7.4 add "$toolkitSource" --skill $toolkitSkills --agent "$toolkitAgent" --copy
```

For Kiro CLI V3/IDE set `$toolkitAgent = 'kiro-cli'` before this command; the project destination is `.kiro/skills/`. Crew can use those project folders only after enabling/trusting the active project; this does not install into Crew's own user store. Add `--global` for a user skill set. This delivers folders, not a native plugin/Power registration.

## Discovery, collisions and lifecycle

Start/reload the client and inspect the discovered installation before invocation. A target selector is not access control: clients can share discovery roots. Skills CLI 1.7.4 wrote Copilot global copies to `~/.agents/skills/`; the manual Copilot path above is independently supported. Inspect actual output, shared storage and locks (`skills-lock.json` in projects and user `.agents/.skill-lock.json`).

Do not silently choose between a plugin and a standalone copy with the same name. Keep both until the user chooses the installation.

For copy updates, inspect the selected newer source and authorize replacement, then explicitly add it again. For remotely tracked updates inspect `skills@1.7.4 update --help` and the recorded source/lock before acting. Remove only the named skill with the same selector and scope, for example `npx --yes skills@1.7.4 remove report-writer --agent codex`; add `--global` for user removal. Preserve other scopes, locks and unrelated content.

[Local filesystem evidence](../../tests/integration/distribution/evaluations/2026-10-23-installation/filesystem.md) and [compatibility limits](../compatibility.md) distinguish file placement from native activation.

## Conditional publication selections

The branch row above is its complete two-folder closure. The publication row is the complete five-folder mandatory closure and supports existing-commit publication without branch/commit/sync/hosting owners. For each selected preparation step include its complete row (`git-create-branch` or `git-commit-workflow`). Add `project-validation` for a selected or project-required standalone local check when the commit workflow is absent. Add `git-prepare-pull-request` for selected PR/MR work, `git-update-branch` for selected synchronization and `git-merge-pull-request` for explicit merge.

For all publication steps, install the following 15 folders from the same revision.

```text
git-publication-workflow git-push-branch task-progress-tracker git-inspect-context git-preflight-check
git-create-branch git-commit-workflow git-plan-commits git-stage-changes git-analyze-changes
conventional-commit-writer project-validation git-update-branch git-prepare-pull-request git-merge-pull-request
```

Publication does not require `devcraft-router`, `git-activity-report`, `report-writer`, `request-refiner`, `message-refiner` or `issue-drafter`. A missing optional skill blocks only the steps that depend on it.

## Historical sources

Use the catalog from the selected tag and the [name migration table](../skill-naming.md#name-changes) to match commands to the installed revision. The [pre-integration record](preview.md#individual-skills-and-project-fallback) preserves the commands used before the first native packages were released.
