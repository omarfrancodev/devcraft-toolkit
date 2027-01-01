# Capability roadmap

The [capability inventory](capability-inventory.md) describes the current toolkit. Follow the [changelog](../CHANGELOG.md) and [release notes](https://github.com/omarfrancodev/devcraft-toolkit/releases) for delivered changes.

## Open validation

1. In an authenticated Codex session, confirm the installed revision and try `message-refiner` directly and through `devcraft-router`. Check that it can read [the bundled examples](../skills/message-refiner/references/examples.md) and shorten a supplied reply without changing its meaning. Check that refining a work assignment selects `request-refiner` instead. Record the results separately from [local discovery](history/compatibility.md#message-refinement-in-preview19). Repeat these checks from the stable tag once published.
2. Repeat the applicable installation, invocation, scope, update and removal checks for Claude Code, Copilot CLI, Copilot in VS Code, Kiro IDE, Kiro CLI V3, and Kiro Crew. Keep Power and folder delivery separate. Record the client version and unobserved cases in [compatibility](compatibility.md).
3. Extend coverage for authenticated hosted operations and for a successful guarded default activity-report save on a suitable host.

## Deferred work

CCR integration, a custom installer, CI distribution, release automation, and public directory submission remain deferred.

## Design and release history

The [specifications](superpowers/specs) and [implementation plans](superpowers/plans) record decisions and acceptance criteria for the delivered work. The [historical roadmap](https://github.com/omarfrancodev/devcraft-toolkit/blob/v0.1.0-preview.19/docs/roadmap.md) preserves the earlier delivery sequence and its links. [Historical compatibility notes](history/compatibility.md) retain release-by-release evidence.
