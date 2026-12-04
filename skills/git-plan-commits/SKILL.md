---
name: git-plan-commits
description: Use when local Git changes need a proposed commit sequence, an existing staged selection contains multiple intents, or commit boundaries are unclear.
---

# Plan Commits from Evidence

Propose reviewable commits; leave repository state unchanged. Planning performs no staging, commits, branch creation, validation execution, network access or persisted output.

## Establish inputs

Require installed `git-analyze-changes` (and its `git-working-directory-policy` dependency) plus `conventional-commits-style`. Resolve actual discovered identifiers/ownership in the selected installation. Missing dependencies make this capability unavailable; do not emulate, install or substitute a foreign copy.

Resolve language from explicit preference, then request language, then English. Preserve technical names, keys and status values.

Obtain or refresh the selected repository/scope analysis through the analyzer. Reuse a prior record only after its checkout, Git directory and effective index match and the applicable HEAD/index/content guards are verified current. Equal OIDs across checkouts or matching path names do not establish this match. A supplied/offline record without live verification supports only a conditional `limited` proposal. Missing author identity does not block read-only planning or establish commit readiness.

## Choose commit boundaries

Follow the local [planning reference](references/planning.md).

First narrow to requested paths. Explicit layers select layers; a path alone never selects all layers. Without an explicit layer request, default to nonempty staged content within that path scope; otherwise consider its unstaged/untracked work. Preserve an explicit empty staged-only scope. Record exclusions; broaden only when requested.

Read the selected diff before choosing groups. Identify each distinct purpose supported by the evidence, then assign each selected change to exactly one group using its evidence ID, layer and exact hunk boundaries when needed. Split independently describable purposes even within one file and layer. A shared path, ticket or publication goal does not establish a shared intent. For a complete single-group plan, use its `rationale` to explain the common purpose and how all selected changes serve it.

Propose any evidenced split of existing staged content and record the required repartition decision. Combining layers without an explicit layer request also requires a decision before execution.

Give dependent groups a justified order. If intent, boundaries or selected content are materially unknown, ask one focused question and keep affected groups pending. Conflicts and active operations block a complete plan; preserve useful unaffected proposals as conditional. Do not invent resolutions, tickets, outcomes or validation success.

Use the installed formatter for each evidenced group's proposed message and explicit conventions. A pending material decision means a pending message, not a fabricated completed proposal. Formatting text alone needs no preflight.

## Return the proposal

| Field | Required content |
| --- | --- |
| `outcome` | `planned`, `no_op`, `needs_decision`, `limited`, or `blocked` |
| `analysis_snapshot` | Resolved checkout and Git directory, branch/HEAD, effective index and observed guards, coverage and freshness |
| `selection_policy` | Explicit scope or staged-first default; any requested broadening |
| `groups` | Each group's `id`, `intent`, `evidence`, `selection`, `depends_on`, `rationale`, `message`. For every selection retain the evidence ID, literal path, layer and exact hunk boundaries when applicable. |
| `excluded` | Omitted layers/changes and why |
| `decisions` | Material choices and affected pending groups |
| `limitations` | Coverage, freshness and execution limits |

Return this semantic record in conversation prose/tables, not a required JSON serialization. `planned` needs complete current selected evidence and no pending decision; `no_op` needs a completely observed empty selection. Otherwise state the applicable decision, coverage or access blocker. A proposal never authorizes later writes.

Common mistakes: grouping only by extension, treating a partially staged file as wholly selected, turning metadata-only evidence into intent, or mistaking a plan/message for an executed commit.
