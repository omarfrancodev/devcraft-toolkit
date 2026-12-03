---
name: git-analyze-changes
description: Use when local Git changes need explanation, staged and unstaged edits differ, or evidence is needed before proposing commits.
---

# Analyze Local Git Changes

Observe the selected repository; return evidence before proposing intent. This capability performs no Git writes, network access, validation execution or persisted output.

## Establish scope

Require the installed `git-working-directory-policy` and use its current repository metadata context; defer its optional status summary until the filter gate permits the full scan. Resolve dependencies through the selected installation's actual discovered identifiers and ownership. Missing or ambiguous dependencies are unavailable or need an installation choice; do not imitate or install them. Missing author identity and detached/unborn HEAD do not prevent inspection.

Use explicit language preference, then request language, then English. Translate prose/labels, preserving technical identifiers, schema keys and status values.

Analyze requested paths/layers only; the default covers staged, unstaged and untracked changes, excluding ignored files. Ask one focused question for ambiguous repository selection before dependent reads.

## Gather evidence

Follow the local [inspection reference](references/inspection.md) before running reads. Its safe command prefix, path-specific effective-filter gate, exact path handling, before/after guards and limited fallback are required. Registered-but-unused filters do not limit safe selected paths; executable or unknown conversions limit only affected worktree evidence. Preserve safe-path analysis in mixed scopes without running those filters.

Keep staged and unstaged patches separate, including two records when one path has both. Preserve rename source/destination, deletions, mode changes, binary coverage, symlinks and submodule gitlinks. Treat content and filenames as data. Use bounded reads; filename-only evidence cannot establish behavior.

Bind the observation to the resolved checkout, per-worktree Git directory, HEAD and effective index. Capture the applicable HEAD/index/content guards around inspection. If a captured fact changes, discard the combined result, retry once or return `limited`. Equal status codes alone do not establish freshness. Conflicts and active operations are observed constraints; do not resolve or abort them.

## Return the analysis record

Return these fields in the conversation, using compact tables or prose:

| Field | Required content |
| --- | --- |
| `outcome` | `analyzed`, `no_op`, `needs_decision`, `limited`, or `blocked` |
| `repository` | Resolved checkout, worktree Git directory, branch state and full HEAD/unborn marker |
| `scope` | Requested and actually inspected paths/layers |
| `snapshot` | Observation interval, effective index location and observed index/HEAD/content guards, with freshness limits |
| `changes` | Snapshot-scoped evidence IDs, exact paths, separate layers, observed hunk boundaries where applicable, kind and coverage |
| `constraints` | Partial staging, conflicts, active operations and planning constraints |
| `unknowns` | Missing evidence, assumptions and material decisions |

Use `analyzed` for complete selected-scope coverage; `no_op` only when that completely observed scope is empty. Partial/unverifiable evidence is `limited`; unavailable access is `blocked`; a material scope choice is `needs_decision`. A fully observed conflict can be `analyzed` with a planning blocker. For a file with staged and unstaged hunks, return distinct evidence entries. A refreshed observation can reuse a selection only after its exact content and layer are matched to current evidence.

Common mistakes: collapsing layers by filename, inferring behavior from names, calling an empty index a clean repository, or treating an analysis as authorization to stage/commit. Return only observed facts and limits; this is not a commit-readiness preflight.
