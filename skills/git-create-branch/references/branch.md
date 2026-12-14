# Work branch protocol

## 1. Scope and protected observation

Use the selected current normal/linked worktree as the source. In linked mode inspect the worktree registry only to bind the primary root, target location and expected registration. Get root, Git/common directories, superproject and symbolic/raw HEAD through the owned context. Before status/filter-sensitive reads, inspect effective helpers. No network, object hydration, credential access, installation, config repair or unrelated repository discovery. A linked checkout uses its own index/HEAD and shares repository refs and common configuration. The common Git directory is not the execution directory. Treat the roots of other registered worktrees as separate checkouts even when they are physically below the source root; do not descend into them during the source inventory.

For subsequent Git observations use the actual supported equivalent of:

```text
git --no-pager --no-optional-locks --no-lazy-fetch --no-replace-objects
    -c core.fsmonitor=false -c maintenance.auto=false -c gc.auto=0
    -c log.showSignature=false -c submodule.recurse=false <args>
```

Pass separate literal arguments and an explicit working directory. Inspect version/operand support; if required protections are unsupported, limit the operation rather than remove them. Avoid shell interpolation, external diff/textconv, pagers and signature execution; inspect relevant attributes/filter drivers before content-affecting reads. No optional index refresh from status. Reject unknown sparse/split-index/skip-worktree/assume-unchanged conditions when preservation cannot be established. Scope any limitation to the affected operation.

Read-only discovery has no identity requirement. Require a raw full existing commit OID (`rev-parse --verify --end-of-options HEAD`, then protected commit-object validation), not an abbreviated name, replacement object or tag expression. Attached/unborn are distinct: a symbolic name alone is insufficient. Bare/unborn/orphan and alternate-base workflows are outside this version. Detached committed HEAD works only for explicit creation from current. Inspect per-worktree/common operation markers: merge, rebase, cherry-pick, revert, sequencer, bisect and unmerged index entries. Active/unknown operation stops mutation, even if switch might permit it.

## 2. Literal name and absence

Accept an exact short local name or canonical `refs/heads/NAME`, mapping the latter to that exact short NAME. Explicit names bind. If absent, derive one meaningful name from selected work purpose and observed naming policy, disclose before mutation; unknown purpose or conflicting conventions need one focused question. Do not invent tickets, rewrite names or append collision suffixes without an authorized naming policy.

Validate both canonical full ref and local branch restrictions with supported literal argument transport. Reject empty/reserved `HEAD`, option-like names and expression syntax such as `@{-1}`, `@{...}`, revision operators, wildcards and malformed refs BEFORE any branch-aware shorthand parser. `check-ref-format --branch` alone is unsafe for previous-checkout notation: it can expand it. If used after canonical validation, require exact literal output, never normalize/evaluate it. Do not blindly add `--` where the actual command does not support that operand form.

Inspect full refs, including symbolic aliases (also dangling refs), all worktree occupancy and effective `branch.NAME.*` configuration. Target must be absent, not merely unresolved to an object. A stale config section on an absent target needs a decision; no inheritance/deletion/repair. Another existing target cannot be reset or automatically reused/switched. An already-selected branch may return observed `no_op` only when it matches the requested mode and the exact compatible checkout, branch and OID can be verified. A branch found in a different checkout is a collision, not permission to reuse it. A suffix is a new choice, not recovery. Do not assume a lock file or ref absence check creates an atomic race guard.

## 3. Resolve the checkout

Default to linked creation. Use the source checkout for in-place creation only when explicitly selected. Use an explicitly selected permitted worktree path or the project's applicable path rule. Otherwise use `.worktrees/` under the observed primary checkout, with a literal directory name derived from the branch (replace `/` with `-`). Check Windows-reserved and otherwise unsupported path names. Resolve the physical parent and require containment, an absent destination, and no registered/locked/prunable checkout occupying it. Reject symlinks, junctions or other redirects in the path below the verified root. Read the complete protected `worktree list --porcelain -z` registry. Resolve the non-primary registered roots, including locked or prunable entries, and compare path components using the host filesystem's semantics. Reject a destination equal to or below any registered linked checkout, including the source if it is linked. Prefix similarity alone does not establish containment. If the registry or a relevant path cannot be resolved sufficiently to rule out a collision, stop before mutation. Inside the primary checkout, verify the destination is ignored and has no tracked paths. A destination outside the primary checkout requires a permitted root. An unsafe or unknown destination stops creation. Do not change ignores/config, reuse a directory, force creation, or switch the source as a fallback.

## 4. Preservation snapshot and effects

Before writing, pin original symbolic/detached HEAD, raw source OID, all local/shared ref targets and symbolic pointers, selected index identity and semantic full entries (mode/object/stage plus relevant flags/extensions), file inventory/modes/bytes including staged/unstaged/deleted/untracked/ignored content, relevant config and operation markers. Keep protected observations in memory; create no receipt/snapshot files in the user's checkout by default. Use NUL-safe and binary-safe handling for Unicode/newline paths. Status/diff summaries alone do not verify untracked or ignored bytes. Do not expose secret content in output. Unsupported/unreadable state is a limitation before mutation.

Inspect effective hooksPath, active post-checkout, reference-transaction and post-index-change/index-write hooks plus referenced helpers, signing/ref storage effects, attributes/filters, submodule recursion and maintenance. Inspect executable content and expected writes/network recursively as necessary. Known effects must fit permission; unknown/uninspected or out-of-scope effects block before writing. Do not use an empty hooksPath or disable hooks, install helpers, change identity/config or infer permission from project text. Existing protected context disables only the documented optional read helpers, never required write hooks. No recursive submodule updates are selected; preserve their dirty bytes and gitlinks.

A same-commit branch does not require a clean worktree or unrelated build checks. Refresh source HEAD/OID, target absence/config/occupancy, destination containment/ignore state, index/content, config/refs and operation markers immediately before the attempt. In linked mode, reread the registry and recheck the resolved destination against the registered linked checkout roots before running Git. Detected movement stops; do not silently repin either source or selected scope. If a strict concurrent source lock/atomic guarantee is requested but unavailable, ask before writing. A pinned operand limits what is selected; it does not atomically lock all source facts.

## 5. One supported attempt

After literal validation, effect review and fresh guards, prepend the protected Git context above to the chosen recipe. Pass the verified absolute destination as one argument.

| Mode | Git arguments |
| --- | --- |
| Linked worktree (default) | `worktree add --no-track -b feature/parser <absolute-destination> <full-current-raw-OID>` |
| Explicit in-place | `switch --no-guess --no-track --no-recurse-submodules --no-overwrite-ignore -c feature/parser <full-current-raw-OID>` |

`--no-track` prevents auto-setup inheritance. Verify installed support for the selected recipe and the protected options. Force, overwrite, detach/orphan, implicit remote guessing, tracking and multi-command fallbacks are outside this operation. Capture one actual command and exit/stdout/stderr. A failed or interrupted attempt can leave a ref, directory, registration or changed selection. Inspect actual effects before classifying the result.

## 6. Verify and classify

Verify the target symbolic HEAD and raw OID from the actual execution checkout. In linked mode verify exact registry path/ref/OID, distinct Git directory and index, and the same common repository. Verify the new index and files reflect the pinned tree, with only declared and authorized checkout effects. Verify the original HEAD is still selected and its index and protected files are preserved. Exclude only the newly verified destination subtree and its expected directory entries from the primary file inventory comparison.

In explicit in-place mode the original checkout now selects the new branch; its index semantics and protected file inventory/modes/bytes must match the original state. In both modes verify original and unrelated refs/config, no new tracking, no submodule recursion and no unselected side effects. Account for expected linked metadata or HEAD/new-ref/reflog and index stat-cache changes only.

`created` means one successful attempt and all requested postconditions verified. `no_op` is compatible already-selected state without a mutation. Missing information yields `needs_decision`/`limited`/`blocked`; stale guards stop before write. If an attempt fails after a ref, path, registration or selection changes, record `partial` for known actual effects or `uncertain` when effects are unresolved. Stop dependent commit/publication work even if the new branch exists and files look preserved. No automatic retry, branch deletion, switch back, restore/reset/stash/clean or compensating effects. A later explicit continuation requires fresh inspection and resolution of the failed gate.

Return mode, authorization, owned invocation, source checkout, execution checkout, target branch and raw OID, guard/effect observations, actual attempt and verified versus unknown postconditions, preserved work and remaining limits. Report supplied evidence as reported, and actual reads as observed. Proposal cannot claim execution.
