# Skill naming conventions

Choose a name that helps someone select a skill from a list. Start with the result a user wants, then compare the name with its closest neighbors. A canonical name identifies the same capability in the catalog, its folder and its frontmatter.

## Choosing a name

Use English, lowercase ASCII letters and digits, with single hyphens between words. Keep the identifier within 64 characters. Use established Git terms for Git operations. Leave the client namespace to the client.

| Purpose | Pattern | Examples |
| --- | --- | --- |
| One Git operation | `git-<verb>-<object>` | `git-push-branch`, `git-merge-pull-request` |
| Several coordinated Git operations | `git-<process>-workflow` | `git-commit-workflow`, `git-publication-workflow` |
| Writing content | `<artifact>-writer` or `<artifact>-drafter` | `report-writer`, `issue-drafter` |
| Transforming supplied content | `<object>-<function>` | `request-refiner` |
| Checking readiness or validating a project | `<domain>-<check>` | `git-preflight-check`, `project-validation` |
| Tracking progress | `<object>-tracker` | `task-progress-tracker` |
| Routing requests | `<product>-router` | `devcraft-router` |

Use a familiar output name when it already conveys the task, as in `git-activity-report`. Apply the workflow suffix when a user selects a sequence of operations. A skill that uses several dependencies to produce one report can keep the report name.

## Reviewing a proposal

- Write one example request and name the closest alternative. A request to push an existing branch belongs to `git-push-branch`. Preparing commits, running checks and pushing them together belongs to `git-publication-workflow`.
- Distinguish a text artifact from an external action. `issue-drafter` returns copyable text. `git-prepare-pull-request` can inspect, create or edit selected fields. An explicit merge belongs to `git-merge-pull-request`.
- State important defaults and limits in the description. For example, `git-create-branch` uses a linked worktree by default and `git-update-branch` permits fast-forward updates only. An action verb grants no permission to write.
- Prefer the user's vocabulary. Avoid generic terms such as *builder*, *controller*, *policy* or *promote* when they hide the action, its direction or its output.
- Give the selector a short, unique English title and an action-oriented description. Follow the [metadata requirements](installation/metadata.md). Keep the canonical name independent of the display label.

## Renaming a skill

1. Update the [approved inventory](capability-inventory.md), `catalog.json` paths and dependencies, `skills/<name>/SKILL.md` frontmatter, selector metadata, routing table and references in other skills.
2. Move the matching test package under `tests/skills/` using underscores. Update imports, fixtures, scenarios and active documentation. Preserve historical results and repair links to moved files.
3. Update the [installation selections](installation/individual-skills.md), changelog and migration table. Run the [repository checks](../CONTRIBUTING.md#checks), including the standalone dependency tests.

## Name changes

The current names shipped in `0.1.0-preview.16`. The previous column describes version `0.1.0-preview.15`. Earlier tags contain only the skills that existed at the time. The package exposes one identifier per skill, with no aliases.

| Previous | Current |
| --- | --- |
| `conventional-commits-style` | `conventional-commit-writer` |
| `git-commit-builder` | `git-commit-workflow` |
| `git-create-work-branch` | `git-create-branch` |
| `git-manage-pull-request` | `git-prepare-pull-request` |
| `git-promote` | `git-merge-pull-request` |
| `git-publish-changes` | `git-push-branch` |
| `git-publish-work` | `git-publication-workflow` |
| `git-safety-check` | `git-preflight-check` |
| `git-sync-branch` | `git-update-branch` |
| `git-working-directory-policy` | `git-inspect-context` |
| `issue-builder` | `issue-drafter` |
| `natural-language-report-writer` | `report-writer` |
| `prompt-refiner` | `request-refiner` |
| `todo-workflow-controller` | `task-progress-tracker` |
| `using-devcraft-toolkit` | `devcraft-router` |
| `validation-discovery` | `project-validation` |

For a pinned installation, use the names shipped with that revision. When upgrading, update saved requests, automation references and explicit installation lists together. Install the new folders and their dependencies from the same revision, reload the client and verify its discovered identifiers. Check for stale standalone copies before removing anything. A client can prefix the canonical name with its own namespace.
