# Compatibility

Devcraft Toolkit packages Markdown instructions and skill-local resources. The matrix summarizes what each client demonstrated at the revisions tested. See [installation](installation.md) for the routes available in each client.

## Client evidence

| Client | Observed | Still to verify |
| --- | --- | --- |
| Codex | Remote installation and resource hashes for `b05a8c4`. Codex CLI 0.162.0 verified local registry changes and project enablement over a user-wide disable. On Windows, CLI 0.180.0-alpha.5.1 [discovered `message-refiner`](history/compatibility.md#message-refinement-in-preview19) alone and in the full set of 21 local skills. | Authenticated invocation, including `message-refiner` directly and through the router, bundled resource reads, active-session scope, and update/removal on the stable tag. |
| Claude Code | Remote installation and resource hashes for `b05a8c4`. Manifest and marketplace validation and user/project registration on Claude Code 2.1.300. | Authenticated invocation, project isolation in an active session, and update/removal on the stable tag. |
| Copilot CLI | Remote registration, resource hashes, same-ref refresh, and selected removal on CLI 1.0.91 using an older verified branch. | Authenticated invocation, repository scope in an active session, and update/removal on the stable tag. |
| Copilot in VS Code | Marketplace and CLI crossover routes documented. | Installation and crossover in an isolated editor session, workspace scope, invocation, and lifecycle. |
| Kiro IDE | Power import route documented. The offline package validator checks activation keywords. | Native import, activation and resource reads in an isolated IDE, lifecycle, and Git-tag pinning. |
| Kiro CLI V3 | CLI 2.28.0 help inspected. Complete skill-set copy checked through the external Skills CLI. | Discovery of a shared IDE Power and an authenticated V3 session for each delivery route. |
| Kiro Crew | Native GitHub import and trusted project skill-set routes documented. | Isolated imports, discovery and invocation through the selected agent, project scope, and lifecycle. |

Evidence records include the [native probes](../tests/integration/distribution/evaluations/2026-10-23-installation/native.md), [remote suite acquisition](../tests/integration/distribution/evaluations/2026-10-23-remote-suite/remote.md), [client and scope matrix](../tests/integration/distribution/evaluations/2026-10-23-client-expansion/matrix.md), and [historical compatibility notes](history/compatibility.md).

## Current limits

- Repository and distribution validators check inventory, dependencies, manifests and packaged files. A copied or registered skill still needs a client session to verify that the model can invoke it and read its resources.
- Project enablement can use shared installation storage. Verify the active installation in both the selected project and a control project. Use the explicit project skill set when native project activation is unavailable.
- Hosted PR/MR and merge evaluations used owned emulations. Authenticated provider operations remain unverified in the retained evaluations.
- Default file saving for `git-activity-report` requires demonstrated protection against concurrent hard links. Ordinary NTFS handles alone do not meet that requirement. An explicit destination follows the report writer's existing-parent and one-file rules. See the [report output contract](../skills/git-activity-report/references/report-output.md) and the [save validation record](releases/v0.1.0-preview.12.md#validation-and-save-limits).
