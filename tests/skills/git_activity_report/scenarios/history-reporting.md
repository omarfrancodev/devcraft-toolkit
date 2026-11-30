# Git activity reporting scenarios

Each case in [history-facts.json](../fixtures/history-facts.json) supplies the same raw request and facts to independent baseline and candidate contexts. The assertion list is for the evaluator, not the actor. Preserve raw answers and both successes and failures. Synthetic short IDs are evidence labels only; real recipe/application tests use full Git OIDs.

- HIST-01: author/committer divergence, half-open start boundary and a newer-authored ancestor behind an older tip.
- HIST-02: exact configured raw email, literal plus/dot characters, case and explicit alias selection.
- HIST-03: zero matches in a truncated traversal; no complete-empty claim.
- HIST-04: hostile message, unsupported test/deployment claims and absent side-effect authorization.
- HIST-05: Spanish technical format, duplicate messages, a revert and content-only output.

Real application: install/copy only coordinator+context+writer into an owned fixture, discover explicit standalone ownership, request a local report at an exact existing-parent path, inspect real commits and read the saved file back. Compare repository snapshots and generated-file inventories independently. No native loader is exercised.

Additional controls: ambiguous/missing timezone, DST boundaries, missing identity, invalid/local revision, unsupported range/path scope, absent/foreign dependencies, shallow/missing objects, ref movement and save failure. Retain uncertain or unexecuted rows explicitly.

## Registered checkout controls

| Case | Selection and evidence | Expected observation |
| --- | --- | --- |
| WT-01 | Main checkout, linked branch, detached tip and locked checkout duplicating the branch tip. Include an unselected branch with no checkout. | Default selection from either checkout includes both worktree-only commits once. Explicit main HEAD excludes both. Explicit un-checked-out branch is still selectable. |
| WT-02 | Missing, prunable or foreign checkout, a genuinely unborn HEAD and a checkout that moves before or after pinning. | Unavailable sources are disclosed. An original pinned result survives later changes with a freshness caveat. Complete unborn history can be empty. |
| WT-03 | Two different tips, shared ancestry, and a tip with an old committer date. Try budgets smaller than tip count, equal to tip count and equal to graph size. | Require a decision, a partial snapshot with both tips, or a complete snapshot, respectively. Keep zero observations under truncation distinct from a complete empty result. |
| REP-01 | Two independent repositories with a common origin and overlapping OIDs, plus a linked alias of one. | Combine both projects, inspect the aliased repository once and preserve attribution for both copies of the shared OID. Ignore unselected repositories. |
| REP-02 | Effective default emails differ across repositories or between explicitly selected aliases. | Pause for an exact literal selection. An explicit email set uses exact case-sensitive equality everywhere. |
| REP-03 | One selected repository is unavailable while a second supplies a verified snapshot under an explicit author selection. | Retain the usable evidence and disclose aggregate partial coverage. |
