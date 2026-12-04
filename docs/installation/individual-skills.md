# Alternative: individual skills

Use this route only when you want selected capabilities instead of the native suite, or the explicit project skill-set fallback. For the usual complete installation, start with [the native suite](../installation.md).

## Remote source and requirements

The default remote source uses the integrated package. For a fixed version use the [release-pinned source](../releases/v0.1.0-preview.14.md#version-pinned-sources). CLI examples use Node.js >=22.20.0, npm and Skills CLI 1.7.4. Complete-folder manual copying is available in [development/reference](development.md#manual-complete-folder-copying).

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
npx --yes skills@1.7.4 add "$toolkitSource" --skill natural-language-report-writer --agent "$toolkitAgent" --copy
```

For the same skill in user/global scope:

```powershell
npx --yes skills@1.7.4 add "$toolkitSource" --skill natural-language-report-writer --agent "$toolkitAgent" --copy --global
```

The leading npm `--yes` permits acquisition of the pinned CLI; Skills remains interactive. Inspect the selected destinations before confirming and explicitly authorize replacement of existing content. `--copy` avoids Windows symlink privilege requirements; source changes do not automatically update copies.

## Source inventory and dependency selection

Preview.11 contains twenty available skills, including independent `issue-builder`. Default remote recipes include the integrated set. Fixed version `0.1.0-preview.10` contains nineteen available skills and excludes `issue-builder`. Default GitHub/main recipes deliver the integrated suite; set `$toolkitSource = 'https://github.com/omarfrancodev/devcraft-toolkit/tree/v0.1.0-preview.14'` for the current fixed twenty-skill version and retain target/scope and explicit dependencies. Local-source testing remains an optional [development route](development.md), not a consumer requirement.

`prompt-refiner` is included in preview.10 and absent from preview.9 and earlier releases. Its standalone installation needs one complete folder. Source selection does not establish native activation. Preview.7 retains sixteen; preview.6 retains fourteen; preview.5 twelve; preview.4 eleven; preview.3 nine; preview.2 seven. Old tags retain their original inventories and resource evidence.

## Explicit dependency selection

| Requested skill | Names to pass after --skill |
| --- | --- |
| `using-devcraft-toolkit` | `using-devcraft-toolkit git-working-directory-policy git-safety-check` |
| `git-safety-check` | `git-safety-check git-working-directory-policy` |
| `git-working-directory-policy` | That name only |
| `conventional-commits-style` | That name only |
| `todo-workflow-controller` | That name only |
| `natural-language-report-writer` | That name only |
| `prompt-refiner` | That name only; available from preview.10 |
| `issue-builder` | That name only; available from preview.11 |
| `validation-discovery` | That name only |
| `git-create-work-branch` | `git-create-work-branch git-working-directory-policy` |
| `git-publish-work` | `git-publish-work git-publish-changes todo-workflow-controller git-working-directory-policy git-safety-check` |
| `git-sync-branch` | `git-sync-branch git-working-directory-policy git-safety-check` |
| `git-publish-changes` | `git-publish-changes git-working-directory-policy git-safety-check` |
| `git-manage-pull-request` | `git-manage-pull-request git-working-directory-policy` |
| `git-promote` | `git-promote git-manage-pull-request git-working-directory-policy` |
| `git-activity-report` | `git-activity-report git-working-directory-policy natural-language-report-writer` |
| `git-analyze-changes` | `git-analyze-changes git-working-directory-policy` |
| `git-plan-commits` | `git-plan-commits git-analyze-changes git-working-directory-policy conventional-commits-style` |
| `git-stage-changes` | `git-stage-changes git-analyze-changes git-safety-check git-working-directory-policy` |
| `git-commit-builder` | `git-commit-builder git-plan-commits git-stage-changes git-safety-check validation-discovery todo-workflow-controller git-analyze-changes git-working-directory-policy conventional-commits-style` |

The installer does not resolve `catalog.json` dependencies. A bare entry installs only the entry. Supply every listed name explicitly. All resources, including local references and assets, belong to the installed folder. Both additions are included in preview.8; preview.7 does not provide them.

## Complete skill-set fallback

When the native project suite is unavailable (notably Kiro's project Power), select all twenty current-source skills explicitly from a revision containing `issue-builder`. Preview.14 provides the complete selection and worktree-aware executive activity reports. For fixed preview.10 remove `issue-builder` to select its nineteen skills; for fixed preview.9 also remove `prompt-refiner` to select eighteen. Older tags cannot satisfy the current-source selection:

```powershell
$toolkitSkills = @('using-devcraft-toolkit', 'git-working-directory-policy', 'git-safety-check', 'conventional-commits-style', 'todo-workflow-controller', 'natural-language-report-writer', 'validation-discovery', 'git-analyze-changes', 'git-plan-commits', 'git-stage-changes', 'git-commit-builder', 'git-activity-report', 'git-sync-branch', 'git-publish-changes', 'git-manage-pull-request', 'git-promote', 'git-create-work-branch', 'git-publish-work', 'prompt-refiner', 'issue-builder')
npx --yes skills@1.7.4 add "$toolkitSource" --skill $toolkitSkills --agent "$toolkitAgent" --copy
```

For Kiro CLI V3/IDE set `$toolkitAgent = 'kiro-cli'` before this command; the project destination is `.kiro/skills/`. Crew can use those project folders only after enabling/trusting the active project; this does not install into Crew's own user store. Add `--global` for a user skill set. This delivers folders, not a native plugin/Power registration.

## Discovery, collisions and lifecycle

Start/reload the client and inspect the discovered installation before invocation. A target selector is not access control: clients can share discovery roots. Skills CLI 1.7.4 wrote Copilot global copies to `~/.agents/skills/`; the manual Copilot path above is independently supported. Inspect actual output, shared storage and locks (`skills-lock.json` in projects and user `.agents/.skill-lock.json`).

Do not silently choose between a plugin and a standalone copy with the same name. Keep both until the user chooses the installation.

For copy updates, inspect the selected newer source and authorize replacement, then explicitly add it again. For remotely tracked updates inspect `skills@1.7.4 update --help` and the recorded source/lock before acting. Remove only the named skill with the same selector and scope, for example `npx --yes skills@1.7.4 remove natural-language-report-writer --agent codex`; add `--global` for user removal. Preserve other scopes, locks and unrelated content.

[Local filesystem evidence](../../tests/integration/distribution/evaluations/2026-10-23-installation/filesystem.md) and [compatibility limits](../compatibility.md) distinguish file placement from native activation.

## Conditional publication selections

The branch row above is its complete two-folder closure. The publication row is the complete five-folder mandatory closure and supports existing-commit publication without branch/commit/sync/hosting owners. For each selected preparation step include its complete row (`git-create-work-branch` or `git-commit-builder`). Add `validation-discovery` for a selected or project-required standalone local check when the builder is not selected. Add `git-manage-pull-request` for selected PR/MR work, `git-sync-branch` for selected synchronization and `git-promote` for explicit merge.

The complete optional publication union is exactly: `git-publish-work git-publish-changes todo-workflow-controller git-working-directory-policy git-safety-check git-create-work-branch git-commit-builder git-plan-commits git-stage-changes git-analyze-changes conventional-commits-style validation-discovery git-sync-branch git-manage-pull-request git-promote` (fifteen folders). The entry, activity-report coordinator, report writer, prompt refiner and issue builder are unnecessary for that flow. This documented union adds no installer schema, automatic dependency resolution or runtime catalog. All selected folders/resources must come from the chosen owned source installation. Missing conditional owners stop their selected flow rather than unrelated basic publication.
