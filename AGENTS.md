# Repository instructions

- Keep maintained source skills, documentation, examples, and default templates in English.
- All automated tests, scenarios, fixtures, and retained evaluations belong under the root `tests/` directory, grouped by skill and scope.
- Follow [skill naming conventions](docs/skill-naming.md) for new skills and renames.
- Keep available skills self-contained. Declare cross-skill dependencies in `catalog.json`; do not link installed skills to root documentation.
- Planned catalog entries do not get placeholder `SKILL.md` files.
- Use explicit working directories for terminal commands. Inspect repository-local Git identity before Git writes; never change global identity.
- Create worktrees only under the repository-local `.worktrees/` directory, or work in the primary checkout on the selected branch. Do not use external harness-default worktree locations.
- Name work branches with the applicable Conventional Commit type as a prefix, such as `feat/`, `fix/`, `refactor/`, `docs/`, or `chore/`.
- Repository inspection, preflight, change analysis, and commit planning do not write Git state, access the network, or change credentials. Capabilities that perform writes or remote operations follow their own authorization and effect boundaries below.
- `report-writer` may write only one explicitly requested, user-selected local report file and must read it back. It must not choose a destination, create extra files or directories, overwrite an existing file without explicit replacement authorization, or post externally; this exception grants no Git or network access.
- `git-activity-report` may create the direct child `activities-report/` of the selected worktree and save one period-named Markdown report there only for an explicit local-file request without a path, after the format choice and scope are resolved. Verify containment, reject redirected entries, require explicit replacement authorization and verify matching readback. Delegate explicit destinations to the report writer under its existing rules. This exception grants no other directory, file, Git or network writes.
- `project-validation` may execute only inspected local validation checks that the user or an authorized composing workflow requested, within the selected project or owned temporary fixture. Disclose expected local artifacts. Installation, update, autofix, cleanup, migration, deployment, publication, destructive operations and external business mutations need separate explicit authorization. Preserve unexpected changes and pause affected downstream writes; do not clean, reset, stage or rerun to hide them.
- Do not add plugin manifests, release automation, CCR integration, or a license without a separate approved design.
- Keep specifications, plans and skill instructions self-contained: define behavior, inputs, outputs, decisions and evidence without depending on conversations, personal paths, untracked material or unavailable projects.
- Describe capabilities through their current requirements and observable behavior. Use repository-local references and accessible official technical references; include all information needed to execute the design.

- `git-stage-changes` may perform only explicitly authorized exact index transformations and necessary Git-object writes after fresh evidence/preflight; preserve excluded worktree/index content, HEAD/refs and configuration. No implicit staging permission comes from a plan or ready preflight.
- `git-commit-workflow`, when available, may additionally create explicitly requested normal new commits through its bounded workflow, inspected local checks and known approved effects. Preserve actual state on failure; no automatic branch creation, reset, cleanup, amend, history rewrite, network, publication or identity/credential changes.

- Inspect effective index-write hooks and referenced helpers before staging, deferral/restoration or commit-related index writes; unknown or unauthorized effects block before mutation. Never bypass hooks to force an operation.

- `git-update-branch` may perform explicitly requested single-branch fetch/tracking updates and verified fast-forward-only current-branch updates after protected reads and fresh effect/authorization gates. Preserve unrelated refs/configuration and actual partial effects; no merge commit, rebase, stash, reset, cleanup, branch creation, publication or automatic retry. Default inspection remains offline.

- `git-push-branch` may perform one explicitly requested normal single-branch push plus bounded remote verification after fresh protected/effect gates. Only explicitly requested upstream setup may update the selected branch's two repository-local tracking keys after verified publication/equality. Preserve other/global config, source/index/worktree and actual partial/uncertain effects. No implicit fetch, force, PR, promotion, release or retry; default inspection stays offline.

- `git-prepare-pull-request` may perform explicitly requested hosted PR/MR creation or selected title/body updates through inspected provider capabilities and bounded verification. Preserve other fields/lifecycle and local Git state; provider-interpreted text does not authorize extra actions. No implicit push, merge, review/notification mutation, credentials or policy change. Development applications use owned emulated providers unless a real operation is separately requested.

- `git-merge-pull-request` may execute one explicitly requested ordinary hosted merge of an existing request after fresh scoped policy/review/check gates and a server-enforced full source OID condition. Preserve source branches and local Git state; no automatic queues, squash/rebase, bypass, cleanup, retry, release or deployment inference. Bound post-attempt recovery to three read observations. Development applications remain owned emulation.

- `git-create-branch` may create one explicitly authorized local branch at the pinned current committed HEAD in a linked worktree under `.worktrees/` by default. In-place creation requires explicit selection. Check literal name, destination, helper/effect and preservation gates. Dirty work stays in the source checkout by default. Preserve actual partial effects. No hook bypass, reset, history removal, alternate-base/unborn creation, network, tracking setup or rollback.

- `git-publication-workflow` may compose only explicitly selected branch/commit/validation/sync/push/request/promotion effects through their owned capabilities and current gates. Forecast known blockers before earlier writes; preserve actual receipts/partial effects. No inferred fetch, merge, upstream setup, retry, cleanup, release or background monitoring.
