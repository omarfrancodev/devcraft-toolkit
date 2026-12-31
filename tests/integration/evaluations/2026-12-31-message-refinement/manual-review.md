# Manual routing check

On 2026-12-31 the Codex desktop reviewer used [the worktree entry](../../../../skills/devcraft-router/SKILL.md), its [composition reference](../../../../skills/devcraft-router/references/composition.md) and the [discovered project set](../../../skills/message_refiner/evaluations/2026-12-31-candidate/discovery.md). The selected set exposed 21 enabled project paths. Resolve the invocation names from that set only. The router and message editor belonged to the same temporary project copy.

[Observed selections](manual-routing.json) cover all twelve [routing inputs](../../message_refinement/fixtures/requests.json) and two [message controls](../../../skills/message_refiner/fixtures/messages.json) under the [scenario protocol](../../scenarios/message-refinement-routing.md). All 14 manual selections matched the owner and scope. The reviewer stopped at selection. No draft was sent, no Git action was performed for the subjects of these messages and no live provider was accessed.

These are single-context review decisions by the implementer, with expected owners visible. They do not establish independent routing or automatic model activation. In particular, MR-34 retains an outstanding delivery request without authorizing the message editor to send mail.
