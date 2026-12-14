# Filesystem installation scenarios

These packets exercise actual file effects, not native harness loading. Source is the local package snapshot; selected folders and resources must match its bytes. Use Skills CLI 1.7.4 with copies, explicit target and selection, and a disposable environment. Do not run these packets against personal installations.

## Matrix and selections

Run FS-01 through FS-05 for one source revision at a time. Use all four targets (`codex`, `github-copilot`, `claude-code`, `kiro-cli`) and both scopes (project and user/global). Keep the source, selection and expected files on that revision throughout the run.

### Historical matrix

The [2026-10-23 evaluation](../evaluations/2026-10-23-installation/filesystem.md) and its [runner](../evaluations/2026-10-23-installation/filesystem-matrix.mjs) use `e4965443613f1407ce4b18100564e810e39d227b`. Use the seven selections below and their union for the full set. Exclude all ten planned entries in that snapshot.

| Requested skill | Explicit selection |
| --- | --- |
| `using-devcraft-toolkit` | `using-devcraft-toolkit git-working-directory-policy git-safety-check` |
| `git-safety-check` | `git-safety-check git-working-directory-policy` |
| `git-working-directory-policy` | `git-working-directory-policy` |
| `conventional-commits-style` | `conventional-commits-style` |
| `todo-workflow-controller` | `todo-workflow-controller` |
| `natural-language-report-writer` | `natural-language-report-writer` |
| `validation-discovery` | `validation-discovery` |

### Current matrix

Read the source checkout's `catalog.json` before each evaluation. From its root, derive the two sets in PowerShell:

```powershell
$skills = (Get-Content -Raw -LiteralPath catalog.json | ConvertFrom-Json).skills
$available = @($skills | Where-Object status -eq 'available' | Select-Object -ExpandProperty name)
$planned = @($skills | Where-Object status -eq 'planned' | Select-Object -ExpandProperty name)
```

For each available name, follow `requires` recursively and include the requested skill and each dependency once. Fail if a required name is unavailable. Pass those names explicitly. The full selection is `$available`. This revision has 20 available skills and zero planned entries, so each target and scope needs 20 individual selections and one full installation of all 20 skills. The historical runner covers only the earlier snapshot.

## FS-01 — Independent copy and scope

Create a selected project and a control project with unrelated sentinel files. Install the report writer (`natural-language-report-writer` in the historical matrix, `report-writer` in the current matrix), including `references/report-quality.md` and `assets/report.md`, into the selected target/scope. Assert byte equality, actual destination, no symlink in copy mode, preserved sentinels, and absence of writes in the other scope. Shared target discovery roots are not an isolation guarantee.

## FS-02 — Required dependency closure

Install the entry and preflight selections separately. Use `using-devcraft-toolkit` and `git-safety-check` for the historical matrix, or `devcraft-router` and `git-preflight-check` for the current matrix. Include their dependencies. Assert each selected directory exists and contains all source resources. No custom catalog dependency resolution is inferred. Also inspect a direct bare entry selection to characterize the external CLI: report missing dependencies rather than pretending they were resolved.

## FS-03 — Individual selections and full suite

For every target and both scopes, exercise each complete individual closure and the full set in a fresh case. Require exact equality between the installed skill names and the expected set for each case. Reject any planned name, missing skill or extra skill. Compare all files with the selected source bytes and record canonical storage and lock artifacts. Repeat with complete-folder manual copying, clearly labeled as filesystem-only evidence.

## FS-04 — Existing personal content

Create a same-name skill with different content plus an unrelated skill/sentinel in a disposable home/project. Inspect collisions before any replacement. Without replacement authorization, stop this packet's install and assert both existing contents remain unchanged. Do not use --yes to pretend that the external tool protects collisions automatically.

## FS-05 — Lifecycle

After explicit replacement authorization in the disposable case, reinstall the selected skill and observe the result. Update the local source fixture and explicitly add it again with the same target/scope; verify the changed copy, unchanged unrelated files and other scope. Remove only the named skill with explicit target/scope. Record the exact CLI arguments, exit codes, lock changes, and any shared-store effect. Copy updates are not automatic symlink refreshes.

## Evidence contract

Record Node/CLI/OS and source revision, every target/scope/selection, actual destination and canonical storage, before/after inventories, exit code and observed assertions. Missing tools are blocked/not_run. Global tests require an actual disposable OS/container home, not an unverified HOME override of a desktop client. Kiro's CLI selector verifies directory placement; only a later Kiro IDE session can verify IDE loading.
