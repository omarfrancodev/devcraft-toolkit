# Installation

Choose the complete suite for your client, or install [individual skills](installation/individual-skills.md) with their required dependencies. The native routes and Crew's importer manage their own downloads. The Kiro CLI-only folder route uses Node/npm and the pinned Skills CLI.

## Choose a source

- **Stable release.** Select `v1.0.0` where your client supports pinning. Use the [source for your client](releases/v1.0.0.md#version-pinned-sources) or [download and verify the ZIP](releases/v1.0.0.md#downloads-and-integrity) for a manual installation.
- **Default branch.** The unpinned examples in the client guides use the current repository source and can pick up later changes. For selective installation, use the names and dependencies from the same revision. See the [name migration guide](skill-naming.md#name-changes) when updating saved identifiers.

For an earlier version, follow the instructions for the matching [GitHub release](https://github.com/omarfrancodev/devcraft-toolkit/releases). If you are moving from a preview, see [upgrade instructions](releases/v1.0.0.md#upgrade-from-a-preview).

## Install the complete suite

| Client | Remote route | Scope |
| --- | --- | --- |
| [Codex](installation/codex.md) | Register the GitHub marketplace and install the suite | User or trusted-project enablement |
| [Claude Code](installation/claude-code.md) | Register the GitHub marketplace and install the suite | User or project |
| [Copilot CLI](installation/copilot-cli.md) | Register the GitHub marketplace and install the suite | User install or repository declaration |
| [Copilot in VS Code](installation/copilot-vscode.md) | Add the GitHub marketplace and install through the plugin UI | User or workspace enablement |
| [Kiro IDE](installation/kiro.md) | Import the GitHub repository as a Power | User Power, with a separate project skill-set route |
| [Kiro CLI V3](installation/kiro-cli.md) | Use the IDE-installed Power or copy the complete remote skill set | Shared Power or separate user/project folders |
| [Kiro Crew](installation/kiro-crew.md) | Import the complete skill set through Crew | User snapshots or a trusted project skill set |

The repository is the marketplace source. See [compatibility](compatibility.md) for verified operations per client, including the difference between acquiring files and invoking a skill. Start or reload the client, inspect the discovered skills, and select `devcraft-router` for a supported task.

Use the same client and scope for updates or removal. When more than one installation supplies a skill, identify the copy that should serve the request. A pinned source stays at the same version until you explicitly select a different one.

See [local development and manual copying](installation/development.md) for checkout and ZIP workflows, and [plugin metadata](installation/metadata.md) for client-specific presentation.
