# Worktree Coverage and Executive Git Activity Reports

Date 2026-11-30. Design based on preview.13 and a comparison of local history scopes.

## Diagnosis

| Observation | Cause in preview.13 |
| --- | --- |
| A main-checkout report found no matching activity. A follow-up with wider checkout coverage found activity in three linked worktrees. | [The coordinator](../../../skills/git-activity-report/SKILL.md) selects one repository and one revision. [The history recipe](../../../skills/git-activity-report/references/history.md) starts at that one pinned OID, rules out multi-repository aggregation and says to skip worktree scans. A commit reachable only from another worktree is outside the queried graph. |
| A multi-repository inventory can contain repeat checkout tips and repositories that exceed a per-tip cap. | The preview.13 recipe defines 1,000 commits and one probe for a single start. It leaves worktree selection, overlap and a budget for multiple starts unspecified. The expanded example reflects an ad hoc extension. |
| The expanded example includes per-commit tables, per-checkout revisions and coverage statistics. The daily summary repeats forms of “registró” while enumerating implementation steps. | [The history handoff](../../../skills/git-activity-report/references/history.md) asks for mappings and message-by-message attribution. [The layout](../../../skills/git-activity-report/references/report-format.md) asks for scope and traceability with no executive detail policy. [The writer](../../../skills/natural-language-report-writer/references/report-quality.md) appropriately follows caller instructions and serves other report types. |

A synthetic Git for Windows 2.45.0 probe used a main checkout, a linked branch, two detached worktrees and one repeated tip. Traversal from the main tip returned one commit. The union returned three distinct commits from either anchor, including two reachable only from linked worktrees. The locked worktree appeared in inventory and shared the branch tip.

## Options and proposed decision

| Approach | Trade-off |
| --- | --- |
| Walk each registered tip separately and deduplicate after collection. | Gives each tip its own allowance. Repeats visits to shared ancestry and grows the scan allowance with each worktree. |
| Walk every local ref. | Also finds work outside current checkouts. Expands the meaning of the activity report to unselected branches and other refs. |
| **Walk the union of verified worktree tips for each selected repository.** | Covers the primary and linked checkouts, counts shared commits once and bounds work per repository. When the cap is reached, report partial coverage and allow an explicitly larger finite budget. |

Put the coverage and presentation policy in the coordinator. Pass the existing writer a concrete layout, level of detail, allowed public fields and grouped evidence. This gives Git reports their own instructions without changing the writer's standalone defaults.

## Scope and snapshot

- Accept one repository or a user-selected set of repository paths. The current repository remains the default when the request is unambiguous. A project label without a known or supplied repository mapping needs a focused selection. Do not scan sibling folders or infer membership from remote URLs.
- For each repository without an explicit revision or checkout-only request, include the primary checkout and linked worktrees registered by Git. Starting from a linked checkout yields the same repository scope. Include detached and locked readable worktrees. Use `worktree list --porcelain -z` under the protected Git prefix so paths and lock reasons are literal data.
- Preserve explicit narrow requests. A local ref or full commit pins only that revision in its selected repository. An explicit checkout-only request pins that checkout's `HEAD`. An explicit local branch with no checkout is still a valid narrow selection. Range, all-ref and path-filtered history remain outside this contract.
- Group checkout aliases by physical absolute Git common directory. Treat independent clones as separate selections even if their remotes match. Check explicit selections for conflicts within a shared common directory and resolve any disagreement before querying. Use the context supplied by the user-selected checkout as the identity anchor. If multiple selected aliases disagree on effective email, ask for an exact filter. Across repositories, a default personal report uses one verified effective raw email if every selected repository agrees. Otherwise request an explicit literal email set or all authors. Keep author matching case-sensitive.
- Parse NUL-delimited fields and record boundaries as emitted by Git. Verify a usable entry's physical checkout root and common directory against inventory and the selected repository. Pin `HEAD` as a full OID and compare it with the recorded tip. Check whether a branch with no commit is genuinely unborn before treating it as empty. A bare inventory entry adds no checkout tip. A bare repository with no checkouts uses its verified `HEAD` as a revision-only snapshot, including an unborn default when verified.
- Paths reported by Git may be inside or outside the primary checkout. Verify them within the repository selection and host access. Keep prunable, missing, inaccessible, mismatched or malformed entries as coverage limitations. Do not prune or repair. Use the selected repository's object database and pinned OIDs for graph queries. A checkout that moves before it is pinned makes that portion partial. A change after pinning keeps the earlier snapshot and discloses that newer checkout state was outside that snapshot. Recheck inventory and relevant refs or HEADs before returning.

## Graph and coverage

- Reuse the protected Git prefix from the history recipe. Pin and validate full OIDs before traversal. Deduplicate starts in each common directory. Send the validated, distinct tips in stable order, one full OID per line, to one `rev-list --stdin --max-count=<budget+1>` per repository. All parents are traversable. Apply author, selected timestamp and merge filters to the examined metadata. Keep a full OID per record, with repository provenance. Identical subjects, cherry-picks and reverts remain distinct evidence when their OIDs differ.
- The default budget is 1,000 distinct examined OIDs per repository plus one truncation probe. Reserve a slot for every distinct tip, then fill the remaining slots from the union's returned order, skipping the already reserved tips. A successful union whose returned OID count exceeds the budget proves truncation. If the tip count exceeds the budget, request a larger finite budget or narrower selection. Retain independently verified records if a source is partial. A hard duration or output limit makes unverified portions partial.
- Preserve half-open UTC selection, local date bucketing, both Git timestamps, raw author matching and default exclusion of merge records. Git timestamps need not be monotonic. Keep shallow, graft, missing-object and decode caveats. Read message bodies only for selected records and keep any unreadable evidence as a limitation.
- Keep `reported` and `no_op` for complete, usable requested snapshots only. A per-repository omission or graph limitation yields aggregate `limited` if there is usable evidence from verified scope, including when none of that usable history matches. An entirely unusable query is `blocked`. An unresolved material selection is `needs_decision`. Preserve the original snapshot report if a post-pin recheck observes movement and disclose the freshness limit.

## Report contract

- Keep `general` and `daily` layouts and the existing format-choice workflow. Add `executive` as the default detail level and `detailed` when the user asks for an audit, commit list or technical traceability. The level of detail is independent of the layout.
- Pass the writer a short public period and project scope, coverage caveats that affect interpretation, selected dates for daily layout, and activity themes grouped by result, feature or workstream. Keep the scoped OIDs, author metadata, raw messages, exclusions, tip paths and activity-to-evidence mapping in memory. Only an explicitly requested detailed view renders commit lists or per-checkout diagnostics. Give the writer enough evidence to form the summary and instructions for what may appear publicly.
- Lead with the change and the workflow it concerns. Consolidate commits across components when their evidence describes one change. Use project names when they clarify ownership or scope. Prefer one or two sentences per active day and up to four themes in a general report when the evidence can be meaningfully consolidated. Scope, row or section placement carries attribution. When useful, one report-wide line can explain that the synthesis describes Git changes. Describe a Git reversal when it changes how the work should be understood. Claims about rollout, verification, outcomes or business impact require separate supporting evidence.
- Daily reports retain one row for each local date. Complete and partial coverage keep distinct empty-day language. An executive coverage note states the material limit and which projects it affects. OIDs, commit counts, UTC conversion boundaries, raw author email, configuration origins, exclusion counts and checkout paths stay out of the default report. Explicit requests for particular technical details take precedence.
- Preserve current file authorities and matching readback. A multi-repository report defaults to chat. An explicit file request with no destination needs a chosen worktree anchor before it may use the guarded default path. Relative explicit paths also need an unambiguous anchor. A permitted absolute explicit path still follows the writer's one-file rules. A detailed appendix fits in that same report when requested.

### Example executive daily report

> **Atlas activity · November 24–26, 2026**
>
> | Date | Activities |
> | --- | --- |
> | 2026-11-24 | Added Nimbo to the certification flow and displayed the certificate provider during signature review. |
> | 2026-11-25 | No matching activity observed in the history reviewed. |
> | 2026-11-26 | Adjusted certificate recovery to reuse the existing receipt. |
>
> Core's coverage was partial because one registered checkout was unavailable.

This example uses the synthetic Atlas application. See [the application record](../../../tests/skills/git_activity_report/evaluations/2026-11-30-worktree-executive-application.md) for the Spanish output and the detailed version.

## Implementation constraints and acceptance

- Keep runtime resources instruction-first and self-contained, with Git 2.45+, existing context and writer dependencies, and no new runtime tools.
- Keep history collection offline and read-only and preserve the existing report-output guard and authorization rules.
- Keep maintained source text in English and localize generated reports to the resolved request language.
- Keep automated tests, scenarios, fixtures and retained evaluations under `tests/`.
- A fixture with branch-only and detached-only activity must surface both under default scope and exclude both from an explicitly narrowed main checkout. Duplicate tips and shared ancestry must yield one record per repository/OID.
- A partial or inaccessible checkout must never turn zero observations into a complete empty report. Multi-repository snapshots must preserve distinct repository identities and honor a single literal author policy.
- A Spanish evaluation with the same evidence in both levels must show an executive narrative with a short partial-coverage note by default. Explicit detail must expose the requested traceability. Both layouts must preserve supported facts, empty dates where applicable and existing file behavior.
