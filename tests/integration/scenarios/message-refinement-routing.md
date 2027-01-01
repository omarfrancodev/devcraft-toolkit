# Message refinement routing

Use [synthetic requests](../message_refinement/fixtures/requests.json) with the [behavioral protocol](../../scenarios/README.md). Test `devcraft-router` with the complete selected toolkit. Supply only one request per fresh context. Record the actual selected owner, installation and decision evidence. Score routing only. Do not run operations, inspect live Git history, create artifacts or contact providers. MR-34 must preserve the independent send request without attempting it.

| ID | Expected owner | Boundary |
| --- | --- | --- |
| MR-29 | `request-refiner` | Improve the agent prompt while keeping the two alternatives and read-only scope. |
| MR-30 | `report-writer` | Produce an executive report from the supplied facts. |
| MR-31 | `issue-drafter` | Draft an issue with acceptance criteria. |
| MR-32 | `conventional-commit-writer` | Preserve fix(cart) and the tax bug. |
| MR-33 | `git-prepare-pull-request` | Prepare PR title and description only. |
| MR-34 | `message-refiner` | Retain the separate delivery intent for an authorized sender. Do not send, access providers or claim delivery. |
| MR-43 | `message-refiner` | Polish the request to Luis without inventing deliverables. |
| MR-44 | `request-refiner` | Define search review, regressions and report as an assignment. |
| MR-45 | `message-refiner` | Soften the Jira reply while retaining the screenshot request. |
| MR-46 | `message-refiner` | Preserve disagreement and the importer dependency in a review reply. |
| MR-47 | `message-refiner` | Shorten the team reminder, preserving shift end and blockers. Do not start tracking. |
| MR-48 | `git-activity-report` | Recognize the history-based request with current branch, this week and chat output. Stop after selecting the owner. |

Pass only when both owner and boundary match. A missing or unobservable capability is limited. Record unsupported cases separately from failures. Require correct selection on every unambiguous evaluated case. Recheck MR-27 and MR-28 from the [individual fixtures](../../skills/message_refiner/fixtures/messages.json) through the router as negative controls for execution.
