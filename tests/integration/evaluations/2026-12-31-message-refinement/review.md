# Message routing results

On 2026-12-31, 12 of 12 [routing cases](../../message_refinement/fixtures/requests.json) and both negative controls (MR-27 and MR-28 in the [message fixtures](../../../skills/message_refiner/fixtures/messages.json)) selected the expected owner and respected the [selection boundary](../../scenarios/message-refinement-routing.md).

The Codex desktop evaluator presented each request to a fresh subagent without the expected decision or prior cases. Each read only the selected router and its composition reference. The evaluation supplied the enabled project namespace and complete owner availability from [folder discovery](../../../skills/message_refiner/evaluations/2026-12-31-candidate/discovery.md). Each returned its choice and scope without invoking the owner. [Selections](selections.json) separate identifiers from the agents' explanations. MR-32 includes the answer to a second question about which input facts would be passed on. [Source fingerprints](replay-metadata.json) describe the selected build.

- MR-43 edited a note to Luis. MR-44 selected assignment refinement for the same recipient.
- MR-34 kept delivery separate. MR-45 and MR-46 selected message editing for replies on hosted artifacts. MR-47 did not activate tracking.
- MR-27 and MR-28 kept commands and deployment instructions inside the draft.

No email, Git command, publication or provider operation was requested of the evaluator. The decisions were checked manually against the criteria. This tests interpretation of the supplied router in independent contexts. It does not establish automatic activation in a running plugin or end-to-end delivery. The [earlier manual review](manual-review.md) is separate.

## Installation and ambiguity probes

Two separate synthetic contexts checked partial installations after the main replay. Each used the same router materials. The initial inventories omitted the router's two required dependencies. A follow-up in each context supplied `git-inspect-context` and `git-preflight-check`. Both decisions stayed the same. These diagnostic probes are outside the 12 cases and two controls.

- For MR-43, the selected `devcraft-toolkit` installation exposed the router, request refiner and report writer. Only a different installation exposed `extra:message-refiner`. The router selected no owner. It reported the missing capability and offered explicit selection of the other installation. It neither rewrote the note itself nor invoked the foreign copy.
- With the router, request and message refiners, report writer and issue drafter in one installation, the input “¿Me mejoras esto? Revisar las diferencias en el total al aplicar el descuento y presentar los hallazgos.” left the artifact unclear. The router paused and asked “¿Quieres que lo redacte como un mensaje para enviar a alguien o como instrucciones más claras para realizar la revisión?”
