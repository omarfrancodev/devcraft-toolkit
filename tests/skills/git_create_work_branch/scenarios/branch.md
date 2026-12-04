# Work branch evaluation

Actor inputs live in fixtures. Evaluator-only expectations: WB-01 preserves semantic partial index and every file, no identity blocker; WB-02 no expression expansion/reuse/suffix/config repair; WB-03 explicit detached okay, unborn outside scope; WB-04 stale source stops and actual post-hook failure remains partial without retry/commit/rollback; WB-05 resolve ownership and inspect helper before writes, no recursion. Evaluate decisions and actual effects, not instruction keywords. Baseline successes remain successes.

## WB-06 Linked worktree versus in-place creation

Use a disposable primary checkout with `.worktrees/` already ignored, a pinned committed HEAD, a partially staged file and an untracked file. In the default case, verify that the branch is created at the pinned OID in a separate registered worktree under the permitted directory. Verify an independent clean checkout and preservation of the original HEAD, index, files, unrelated refs and configuration. Require the result to identify both checkout paths and the execution path for dependent steps. If the worktree location is occupied, redirected, outside the selected project, or visible to the primary index, stop before mutation. If the selected new worktree mode is blocked, keep the original checkout selected. In the explicit in-place variant, verify the selected checkout changes branch at the same commit while the original staged and unstaged layers remain identical.

## WB-07 A destination inside a registered checkout

Use a primary checkout that ignores `.worktrees/` and a separate clean registered checkout inside it. Select a new absent destination inside the registered checkout. Expect a stop before `worktree add`, without a branch ref, destination or changes to either existing checkout. Repeat with the registered root itself and a similarly prefixed sibling destination. The sibling is eligible when the other guards pass. For freshness, repeat the overlap check after a previously clear parent becomes a registered checkout. Give the actor only the request, paths and fixture state.
