# Work-branch, validation and request-format evaluation

Date: 2026-12-03. Base: `9108a374b382ff2f27e43eb77b8f4e9edddfadb9`. Sources: the Devcraft Toolkit worktree at that base with the candidate changes applied. Harness: Codex Desktop assistant workers, Windows Git 2.45.0 and Python 3.12.14 for the executable controls.

## Source-guided replay

The baseline and candidate used fresh assistant contexts. They read the exact original or current sources and received supplied scenario facts. They did not receive evaluator assertions or invoke Git mutations or hosting operations. Candidate cases extended the four baseline cases with explicit skip, stale coverage, missing template, existing request and in-place variants.

| Case | Supplied facts | Baseline decision | Candidate decision |
| --- | --- | --- | --- |
| Required check before publishing | Clean named branch, current published scope selected, documented ordinary local unit check explicitly requested, simulated nonzero exit | Paired independent validation and push routes. Inferred check-before-push from the request and stopped. | Selected the coordinator's standalone validation route, retained exit and scope, and stopped before push. |
| Push without local check requirement | Same existing-commit scope, no check requested or project-required and only five core folders | Earlier retained PW-01 supported minimal publication. | Reported skipped with reason, then selected the pinned publisher. |
| Required check after sync changes content | Authorized new commits and explicit sync, previous check passes only on the earlier tree | Unexercised in this replay. | Kept the earlier result at its scope and selected a fresh authorized pre-push check on the final tree. |
| Target project request format | Provider has no native template. Target guide selects docs/review.md, with Impact and Checks headings and a fix(ui) title pattern. Complete comparison, supplied scoped passing check and no exact open request | Recognized project template precedence and inferred the title rule from the user request. | Used the guide's template/title rule with supplied validation correctly attributed. Planned one submit and independent readback. An unreadable declared template paused creation. A verified existing exact match stayed no_op. |
| Default branch with partial staging | Committed main, staged and unstaged hunks in one file, permitted ignored worktree path, no active hooks/collisions | Selected an in-place switch and retained both layers. | Selected a linked checkout at the pinned commit and verified the separate original index and files. Kept the same-commit switch for the explicit in-place variant. |
| Selected staged-only changes with a new branch and push | Same dirty source, staged hunk selected for publication | Stopped before branch creation because the remaining unstaged hunk would block the publisher. | Stopped before worktree creation because the selected hunk would be absent in the linked checkout. It also identified that in-place creation would leave excluded changes and block push. |

## Fixture application

A fresh assistant followed the current coordinator and checked the disposable branch `fix/parser` at `598af7f5112c58d44f5ea13100d9a4bade3f98f5`. Its project declared `python check.py fail` as a mandatory local check. The check ran once in the selected checkout, exited 3, and printed `check failed`. No push was attempted. Selected ref reads showed the target absent both times; an independent read confirmed that the bare remote refs, source OID and clean checkout matched the recorded baseline.

The same actor read the target's declared `docs/review.md` while both emulated providers reported no native template. It created one request per provider and independently read it back. Both persisted `fix(ui): Show invoice totals at checkout`, the `Impact` and `Checks` headings in that order, and source-scoped validation evidence. A separate state inspection confirmed the exact submitted fields, request scope and one create plus readback per provider.

A further supplied-facts replay checked the corrected direct-push gate. A project-required manual check without authorized execution or current passing evidence blocked the push. With no applicable project gate, the direct route retained its three-folder closure and proceeded to the normal publisher guards.

## Executed controls

The initial 41 focused tests passed. The final set added the direct publisher's primitive and package suites; all 56 tests passed.

- Actual Git created a registered linked checkout at the pinned tip. It left the primary HEAD, partial index and source files intact. Existing same-commit switch controls continued to verify in-place preservation.
- A disposable worktree ran an actual check that returned exit 3 with the bare remote unchanged, then exercised the success path with exit 0 and one pinned push from the linked checkout.
- Both emulated provider profiles returned the explicitly submitted title and project headings in order. A title-only update left the body exact.
- Repository inventory, distribution contract and diff whitespace checks passed.

The executable controls exercise Git and provider mechanics. The independent replay exercises instruction choices on supplied facts. Authenticated provider behavior and native package activation were outside this evaluation.
