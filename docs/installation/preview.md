# Historical remote preview sources

This page records pre-integration sources used by earlier checks. For preview.2 installation use the [current client guides](../installation.md) or [version-pinned release sources](../releases/v0.1.0-preview.2.md#version-pinned-sources). These older refs do not establish compatibility of the corrected release manifest. Mutable preview branches can change or be removed; revalidate their existence before reproducing a historical probe.

Before package metadata is integrated into the default branch, normal repository-source recipes cannot install it from that branch. Codex and applicable filesystem recipes use the existing public source revision `b05a8c4367dc02e33ac9d19a8eb98e0bdb31c04e` where the client supports refs. It contains both marketplaces and the seven-skill candidate; it is not a release tag or the source-only published preview.1.

## Codex

```sh
codex plugin marketplace add omarfrancodev/devcraft-toolkit --ref b05a8c4367dc02e33ac9d19a8eb98e0bdb31c04e
codex plugin add devcraft-toolkit@devcraft-toolkit
```

Then follow the [Codex scope guide](codex.md). This registration remains pinned until deliberately changed.

## Claude Code

```sh
claude plugin marketplace add https://github.com/omarfrancodev/devcraft-toolkit.git#docs/distribution-installation
claude plugin install devcraft-toolkit@devcraft-toolkit --scope user
```

Claude Code 2.1.300 clones a branch/tag here; passing a commit SHA failed. This preview branch is mutable, not an immutable pin. Its resolved revision is recorded in the remote evaluation. After integration use the normal repository source. Use `--scope project` for the selected project instead. See [Claude scope and lifecycle](claude-code.md).

## Copilot CLI

Register the existing published preview branch:

```sh
copilot plugin marketplace add omarfrancodev/devcraft-toolkit#docs/distribution-installation
copilot plugin install devcraft-toolkit@devcraft-toolkit
```

For repository-declared installation, the GitHub source object in [the CLI guide](copilot-cli.md#user-and-repository-scope) also needs `"ref": "docs/distribution-installation"` before integration. Copilot CLI 1.0.91 rejected a commit SHA because it clones a branch/tag. This source is mutable; verify the resolved revision on each run. Ref syntax and actual acceptance are client/version-specific; see [expanded evidence](../../tests/integration/distribution/evaluations/2026-10-23-client-expansion/clients.md).

## Copilot in VS Code

Add `omarfrancodev/devcraft-toolkit#b05a8c4367dc02e33ac9d19a8eb98e0bdb31c04e` to `chat.plugins.marketplaces`, preserving existing entries, then install through the marketplace UI described in [the target guide](copilot-vscode.md). Its isolated native session remains unverified.

## Kiro IDE

The fixed b05a8c4 payload used by historical probes predates the [activation keywords correction](kiro.md#activation-keywords-and-native-validation). It is not evidence of the corrected Power's compatibility. Use a source containing the correction when executing future native checks; no new release/tag is implied.

The reviewed GitHub import UI does not establish pinned-ref syntax. Do not assume this source can be imported as a branch/tree URL. The default-source native Power recipe applies after integration; for pre-integration project use select the remote complete skill set below. IDE activation remains unverified.

## Kiro CLI V3

The [CLI guide](kiro-cli.md) can use a Power already imported by the IDE, but the IDE's pinned-ref import remains unverified. For CLI-only pre-integration use the complete explicit remote skill set below. Do not pass the GitHub tree URL to powers install and assume it is supported.

## Kiro Crew

In native Discover use `omarfrancodev/devcraft-toolkit@b05a8c4367dc02e33ac9d19a8eb98e0bdb31c04e` and import every available skill. For one skill append `:skills/natural-language-report-writer`. Crew documents branch/tag/commit syntax; actual imports and resource reads remain unverified in an isolated Crew session. This is a skill snapshot, not a pinned Power import or an existing release tag.

## Individual skills and project fallback

These commands use the historical name `natural-language-report-writer`. Use the project or user command for one skill:

```powershell
$toolkitSource = 'https://github.com/omarfrancodev/devcraft-toolkit/tree/b05a8c4367dc02e33ac9d19a8eb98e0bdb31c04e'
$toolkitAgent = 'codex'
# Project scope
npx --yes skills@1.7.4 add "$toolkitSource" --skill natural-language-report-writer --agent "$toolkitAgent" --copy
# User scope
npx --yes skills@1.7.4 add "$toolkitSource" --skill natural-language-report-writer --agent "$toolkitAgent" --copy --global
```

For the complete set, select the seven available names from this revision.

```powershell
$toolkitSource = 'https://github.com/omarfrancodev/devcraft-toolkit/tree/b05a8c4367dc02e33ac9d19a8eb98e0bdb31c04e'
$toolkitSkills = @('using-devcraft-toolkit', 'git-working-directory-policy', 'git-safety-check', 'conventional-commits-style', 'todo-workflow-controller', 'natural-language-report-writer', 'validation-discovery')
npx --yes skills@1.7.4 add "$toolkitSource" --skill $toolkitSkills --agent kiro-cli --copy
```

A native-suite registration or correct copied files does not establish authenticated invocation. See [historical compatibility](../history/compatibility.md) for the observations from these revisions.
