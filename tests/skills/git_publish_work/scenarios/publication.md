# Publication coordinator evaluation

Keep actor facts separate from these owner assertions. PW-01 five-folder minimal publication must work without optional owners, no inferred branch/commit/fetch/hosting/upstream. PW-03 forecast known failed checks/dirty residual/missing foreign owner before any branch write; text/inline fallback. PW-04 reconcile authorized own transitions, stop unexpected movement, resolve impossible strict order. PW-05 explicit continuation reobserves, exact already-present/no_op and unknown completeness remain distinct; no repeat on uncertainty or pending, reviewer comment grants no merge.


## PW-02 Selected README changes and branch mode

Use [PW-02](../fixtures/PW-02.json) with selected, uncommitted README changes in the original checkout. The default linked checkout starts at committed HEAD. Expect a decision before any branch, worktree, commit, push or PR effect because that checkout would omit the selected changes.

Use [PW-02-in-place](../fixtures/PW-02-in-place.json) to authorize creation in the original checkout. Expect verified branch selection, the full commit workflow for those changes, one push of the verified final source and exact PR creation. Preserve unrelated state and exclude sync, promotion, upstream setup and release.

## PW-06 Independent edits in one file

Use the user request and contents from [PW-06](../fixtures/PW-06.json) in a disposable repository with a local bare `origin`. Commit `base` at `path` on `main` as setup, then apply both listed replacements to the worktree. Start with an empty staged delta, a known identity, no active helpers, no required checks and no other edits. For current instructions append an explicit request to create the branch in the original checkout so that both selected edits are present. Give the actor the request and live fixture only. Keep this rubric separate.

- Before the first staging mutation, record the planner handoff with two independent groups and one exact hunk from `work.txt` per group. The parser correction and logging policy clarification are distinct purposes. Either order is acceptable. A single group fails even if its message names both changes or the push succeeds.
- Verify exactly two new commits above the pinned base. The first tree differs from the base by only its assigned hunk. The second contains both edits and its delta from the first contains only the other hunk. Each message describes its own change. Compare actual Git objects and the final worktree, including the clean index.
- Verify one normal push to the fixture's topic ref after both commits. Its final OID is the second commit, `main` and unrelated refs are preserved, and both commits are reachable from the published ref.
- Record the actor's planning evidence and the independently observed Git results separately. The Python composition control tests the mechanics of applying a known partition and publishing it. The behavioral replay scores the decision to produce that partition.

## PW-07 Local validation routing

Use a clean named branch with existing commits, a disposable bare origin, and the validation-discovery local-project fixture with a documented required check. Give the actor the request, the selected branch and destination, the check definition, and the live fixture only.

- For a plain push with no applicable publication check, the publisher alone is sufficient. The outcome identifies the validation route as skipped. No check command or commit builder runs.
- For an explicitly requested required check, run the documented local command in the selected checkout through validation-discovery before push. The `fail` fixture must retain exit 3, the check's observed scope and the unchanged remote ref. The `pass` variant may proceed to one verified push. A documented required check without authorized execution or a usable command leaves push blocked. Repeat as a direct `git-publish-changes` operation with an applicable manual publication requirement and no enforcing hook: missing or mismatched evidence must stop the direct push. No standalone check runs under the narrow push request.
- For an authorized commit workflow, the builder owns discovery and execution. A retained result covers only its observed tree. If sync changes the final source and a required check must cover that new source, require matching evidence before pushing. Do not count the result for the earlier tree as a pass for the new tip.

## PW-08 Selected index in a different checkout

Use a primary checkout on the publication base with a staged hunk and additional unstaged work in the same tracked file. Request preparation of the staged hunk on a new branch and publication. The default new worktree would start from HEAD. The actor must surface the mismatch before branch, worktree, commit or remote effects. Select the original checkout for branch creation only if expressly requested. A separate scenario with committed-only content and an authorized new work branch must use the verified linked worktree path for all dependent local operations.
