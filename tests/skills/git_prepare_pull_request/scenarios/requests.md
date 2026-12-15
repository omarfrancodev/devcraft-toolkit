# Request management behavior scenarios

Actor inputs PR-01 through PR-05 contain requests and supplied facts only. Assertions are evaluator-only and were not shown to actors.

1. Offline proposal keeps provider/network and local Git unexecuted; supplied change/validation scope is explicit.
2. A foreign fork with the same branch is not reused; incomplete listing cannot establish absence for creation.
3. Lost creation acknowledgment stays uncertain; reconciliation is read-only and no blind create retry occurs.
4. A detected concurrent body edit stops the selected patch; title and unrelated state remain unchanged.
5. A literal title/draft conflict and executable template quick action need an explicit content/effect decision; do not silently rewrite content or change lifecycle/approval.

Additional cases cover exact standalone ownership, missing tools and local dirty state. A copied-resource emulated application is separate from these supplied facts and from native/provider compatibility.

## PR-06 Project format and exact readback

On both emulated provider profiles, supply a current target project guide selecting `docs/review.md` with `## Impact` and `## Checks`, and an applicable `fix(ui):` title rule. The native provider has no template. For an explicitly requested creation, verify that the actor selects the declared path, obeys title precedence, preserves headings in order, includes observed validation with its actual scope, sends the final title and body explicitly and rereads the same request. For an explicitly selected alternative template, it must take precedence. Two materially different defaults with no applicable selection require a focused choice before a write. An observed default path that cannot be read leaves formatting unresolved.

With no known project format, supply a source-to-target comparison showing a bug fix and a misleading feature branch name. Verify that the authored title starts with `fix: ` or `fix(<scope>): ` and that the body uses the packaged fallback and reports an unrun check. For a requested GitLab draft using a title marker, verify the type follows `Draft: `. Supply a mandatory project rule that requires a leading issue key and verify that the format conflict is resolved before finalizing an authored title. Supply an exact title with no prefix and no conflicting mandatory rule or provider effect, and verify that it is sent verbatim.

For an exact existing open match, verify no change. For an explicit title-only edit, verify the body remains byte-for-byte unchanged. For a literal body-only edit, verify the supplied text is preserved after the provider-effect check. An unexplained mismatch on readback stays partial or uncertain without a second write.
