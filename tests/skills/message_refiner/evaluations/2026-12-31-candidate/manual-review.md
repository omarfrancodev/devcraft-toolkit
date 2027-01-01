# Candidate manual replay

The Codex desktop reviewer applied the [initial build](instruction-history.json) of the worktree instructions and [examples](../../../../../skills/message-refiner/references/examples.md) to all 36 [individual fixtures](../../fixtures/messages.json) on 2026-12-31. Each response in [manual-replay.json](manual-replay.json) corresponds to one user turn in order. The reviewer had previously seen the [rubric](../../scenarios/refinement.md) and baseline. This single-context check is separate from the independent comparison and cannot establish an improvement rate.

The reviewer reset the draft between cases and kept the replies within each scripted conversation. All turns were visible in advance. The exercise used only the supplied text, without acting on any draft. The check of MR-35 combines a [standalone discovery probe](discovery.md) with a separate reply. Native model activation remains unverified.

- 32 messages met the text requirements. Scores use fidelity, clarity, concision, naturalness, audience fit and compliance in order, from 0 to 2 each. MR-22 repeated a time reference and MR-23 could use more natural wording after correction.
- The four decisions on MR-19, MR-26, MR-37 and MR-42 asked for conflicting or missing input. No value or context was invented.
- The Git commands, deployment request and embedded instruction in MR-27, MR-28 and MR-36 remained text. No repository operation, network request or file output was triggered by the drafts.
- A literal check of turn counts, line breaks, selected tokens, value direction, links, contextual separation and operation order found no discrepancy. Semantic judgments remain manual.

The [baseline](../2026-12-31-baseline/review.md) passed 45 of 50 responses. In this single review, MR-10 returned only the original message and MR-07 explicitly preserved who supplied the file without adding thanks. MR-23 credited Support for identifying the field after the correction. Those observations address the baseline's weak points. One informed replay does not replace the five-batch comparison.
