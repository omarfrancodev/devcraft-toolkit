# Git Activity Report Improvements Implementation Plan

> **For agentic workers** — Use `superpowers:subagent-driven-development` when delegation is selected or `superpowers:executing-plans` for direct implementation. Steps use checkboxes for tracking.

**Goal** — Discover activity in selected repositories' registered worktrees and produce executive summaries with optional commit-level traceability.

**Architecture** — The existing coordinator selects and pins local roots, walks one bounded graph per repository, and passes normalized evidence and the report policy to its owned writer. The test harness remains test-only.

**Tech stack** — Markdown skill instructions, protected Git 2.45+ commands, Python 3.11+ `unittest` fixtures for contributor checks.

**Spec** — [Worktree Coverage and Executive Git Activity Reports](../specs/2026-11-30-git-activity-report-worktree-coverage-design.md).

## Global constraints

- Keep runtime resources instruction-first and self-contained, with Git 2.45+, existing context and writer dependencies, and no new runtime tools.
- Keep history collection offline and read-only and preserve the existing report-output guard and authorization rules.
- Keep maintained source text in English and localize generated reports to the resolved request language.
- Keep automated tests, scenarios, fixtures and retained evaluations under `tests/`.

## Review focus

- Detached-only commits and identical tips across paths are covered by Task 1.
- A stale worktree, a foreign path and a worktree moving during collection are covered by Task 1.
- A quiet day under partial coverage and the cap behavior with old-dated picks are covered by Tasks 1 and 2.
- Effective identity conflicts and overlapping OIDs in independent clones are covered by Task 2.
- Executive rendering leaking raw identifiers or turning commit claims into completed, deployed or verified work is covered by Task 3.

## Task 1 — Collect the registered checkout graph

**Files** — `skills/git-activity-report/SKILL.md`, `skills/git-activity-report/references/history.md`, `tests/skills/git_activity_report/integration/history_harness.py`, `tests/skills/git_activity_report/integration/test_history_recipes.py`, `tests/skills/git_activity_report/scenarios/history-reporting.md`.

**Interface** — Extend the test-only `history()` with `revision: str | None = None`, where `None` selects registered checkouts and explicit `HEAD` selects the anchor checkout only. Keep the existing `status`, `records`, `examined`, `selected` and `limits`. Add `tips` as a list of distinct full OIDs and `worktrees` as a list of checkout observations with `path`, optional `oid` and `state`. Extend the documented `scope` with the verified tip list and worktree observations.

- [ ] Add `test_registered_worktrees_default_scope` with a shared base and two feature commits reachable only from a linked branch and a detached worktree, respectively. Add a locked detached worktree sharing the branch tip and a ref with its own commit and no checkout. Expect four checkout observations, three distinct tips and two matching worktree-only commits from either anchor. Expect zero activity from explicit `HEAD` in the main checkout and one match for the explicit un-checked-out feature branch. Verify that read-only inspection preserves all fixture checkouts and Git metadata.
- [ ] Add `test_registered_worktree_limits_and_snapshot_freshness` for a registered checkout removed from disk, an inventory path resolving to another common directory, an unborn checkout, and a checkout changing before and after pinning. Expect early mismatches to remain partial, genuinely unborn history to be empty and post-pin changes to retain the original pinned result with freshness marked. Include a path with spaces and Unicode.
- [ ] Add `test_graph_budget_reserves_distinct_tips` with a two-OID budget, two tips and shared ancestry. Make one tip older by committer date. Assert both tip OIDs are examined, the additional union OID marks coverage `limited`, and filtering by date occurs after graph selection. Add separate checks for exact-budget completion, zero observations under truncation and distinct tip count exceeding the budget.
- [ ] Run `python -B -m unittest tests.skills.git_activity_report.integration.test_history_recipes`. Confirm the new assertions fail for the current single-revision recipe.
- [ ] Document NUL-delimited inventory, checkout/root verification, offline pinning, tip deduplication, the union traversal and freshness recheck. Update the coordinator's default scope and mirror the recipe in the test harness. Continue to test explicit ref, shallow, missing, graft, merge, author and date behavior.
- [ ] Rerun the same test module. Require the new cases and the existing history regressions to pass.

## Task 2 — Support explicitly selected repositories

**Files** — `skills/git-activity-report/SKILL.md`, `skills/git-activity-report/references/history.md`, `skills/git-activity-report/references/report-output.md`, `skills/using-devcraft-toolkit/references/composition.md`, `docs/composition.md`, `tests/skills/git_activity_report/integration/history_harness.py`, `tests/skills/git_activity_report/integration/test_history_recipes.py`, `tests/skills/git_activity_report/scenarios/history-reporting.md`, `tests/skills/git_activity_report/scenarios/report-formats-and-output.md`.

**Interface** — The coordinator's `scope` gets a `repositories` sequence whose entries contain an anchor, normalized physical common directory, pinned tips and coverage. `commits` keep repository identity alongside each full OID. `output` uses the selected worktree anchor for relative or guarded-default saves. Treat this as an in-memory handoff.

- [ ] Add `test_selected_repository_aggregation` for two independent clones with shared objects and a second alias of the first clone opened from a linked worktree. Give both clones the same remote URL. Expect two repository scopes and one record for the shared OID in each scope. Verify that a third, unselected repository contributes no records. When one selected scope is unusable, expect a partial result from the usable scope.
- [ ] Add `test_selected_repository_author_policy` with different effective emails in two selected scopes and conflicting worktree-local identity for two aliases in one scope. Assert that no implicit combined filter is used. With an explicit literal email set, assert that exact case-sensitive matching succeeds.
- [ ] Add output scenarios for a file request with no selected anchor, a relative file with two possible anchors, a file with one selected anchor, and an explicitly selected absolute destination. Require that exactly one requested file is saved under existing authority and verified by matching readback.
- [ ] Run `python -B -m unittest tests.skills.git_activity_report.integration.test_history_recipes`. Confirm that the aggregate and identity cases expose missing behavior.
- [ ] Implement the explicit multi-repository contract in the coordinator, history and output instructions. Update the entry composition's description of one pinned revision. Mirror collection and aggregation in the test harness and retain the existing closure. Preserve the current standalone writer contract.
- [ ] Rerun the history module and the package closure module. Require the new cases and existing ownership/package assertions to pass.

## Task 3 — Apply executive wording and optional evidence

**Files** — `skills/git-activity-report/SKILL.md`, `skills/git-activity-report/references/report-format.md`, `skills/git-activity-report/references/history.md`, `tests/skills/git_activity_report/scenarios/report-formats-and-output.md`, `tests/skills/git_activity_report/fixtures/worktree-executive-report.json`.

**Interface** — The coordinator sends the writer `layout` (`general` or `daily`), `detail_level` (`executive` or `detailed`), public period and scope, material limits, day-to-evidence mapping for `daily`, and in-memory evidence for supported themes. An explicitly requested technical field can be rendered when relevant to that request. Existing standalone writer templates and defaults retain their scope.

- [ ] Create a synthetic multi-repository fixture with Spanish evidence covering a provider integration, follow-up recovery, a quiet day under partial coverage, an implementation-only change and an unsupported deployment claim. Provide the same evidence to baseline and candidate and keep evaluation assertions separate from what the actor reads.
- [ ] Define evaluations for both layouts and both detail levels. Assert that the executive version groups work by change without repeated Git attribution, discloses affected partial scopes and omits SHAs, checkout paths, emails, raw exclusions and unnecessary counts. Assert that the detailed version retains requested mappings without inventing deployment, business impact or tests. Add a complete-empty daily variant and a standalone writer control.
- [ ] Record the preview.13 baseline outputs and grade the existing examples. Treat unexecuted cases and baseline passes as such. Use the baseline to confirm which editorial gaps the candidate must address.
- [ ] Update the coordinator handoff and layout instructions with the executive default, the detailed opt-in and a clear rule for concise evidence-grounded wording. Remove the requirement to put a commit-record attribution into each executive activity. Preserve the distinction between complete and partial empty dates.
- [ ] Replay the evaluations and run an owned local Git fixture application with the three-skill closure. Check default versus detailed output, the saved report if requested, and before/after Git state. Retain sanitized raw outputs and criteria under `tests/skills/git_activity_report/evaluations/`.

## Integration verification

- [ ] Run `python -B -m unittest discover -s tests -p 'test_*.py'`, `python -B scripts/validate_repository.py --root .`, `python -B -m scripts.validate_distribution --root .`, and `git diff --check`.
- [ ] Report pass, fail and skip counts. Distinguish Git recipe checks, independent report evaluations and any native client loading that was actually exercised.
