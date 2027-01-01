# Devcraft Toolkit

Devcraft Toolkit is a suite of composable skills for coding agents. Use it to inspect repositories, plan and create commits, coordinate branches and pull requests, and validate projects. It also helps you write reports, prompts and issues, or refine a message.

## Install

The [installation guide](docs/installation.md) covers Codex, Claude Code, Copilot CLI, Copilot in VS Code, Kiro IDE, Kiro CLI V3 and Kiro Crew. Choose a version and scope for the complete suite or install [individual skills](docs/installation/individual-skills.md). See the [v1.0.0 release notes](docs/releases/v1.0.0.md) for the 21 skills in the stable release, version-pinned installation and downloads.

## Start with `devcraft-router`

Reload your client, confirm that it discovers the suite, and select `devcraft-router` using the identifier shown by the client. Describe the task and its scope. For example, ask it to **inspect the staged changes and propose commit groups** or **summarize this week's Git activity**. Git writes require explicit authorization.

To edit a message, use the router or select [`message-refiner`](skills/message-refiner/SKILL.md) directly. Paste a draft with a request such as “Shorten this email and keep the deadline.” The skill returns text you can copy, in the draft’s language by default. It never sends the message.

See the [skill inventory](docs/capability-inventory.md) for other entry points and [compatibility](docs/compatibility.md) for what has been verified in each client. Toolkit responses follow your requested language.

## Upgrades and development

- [Skill name migration](docs/skill-naming.md#name-changes) for saved prompts, automation, and standalone installs.
- [Published releases](https://github.com/omarfrancodev/devcraft-toolkit/releases) and the [changelog](CHANGELOG.md).
- [Contributing](CONTRIBUTING.md), [architecture](docs/architecture.md), and [roadmap](docs/roadmap.md).
