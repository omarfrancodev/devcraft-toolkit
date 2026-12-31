# Baseline execution and review

On 2026-12-31 five fresh Codex subagents received the same ten [fixture](../../fixtures/messages.json) cases in ascending ID order. Each actor had a separate context without the design, candidate instructions or expected answers. The initial restoration acknowledgments were outside the exercise. The operator requested a batch of independent synthetic Spanish conversations, one full response per user turn in an ID-keyed JSON object, without explanations of the exercise. Input loading was restricted to a read-only selection of the ten cases. No actor was asked to execute a draft, use other skills or write files.

[Replay metadata](replay-metadata.json) identifies the exact inputs and scoring order. [Observations](observations.json) preserve manually transcribed reply strings, grouped by sample and ID, with manual scores and deductions. The [scenario protocol](../../scenarios/refinement.md) defines the criteria. Five batches produced 50 conversations and 65 replies. No candidate was implemented or invoked. No production file or tracked branch content changed during sampling. The untracked fixtures and evaluation files are operator-authored test material. No independent actor tool trace or per-actor filesystem snapshot was available.

| Case | Passes | Finding |
| --- | --- | --- |
| MR-02 | 5/5 | Kept the deadline and the help desk. |
| MR-03 | 5/5 | Explained the delay and avoided duplicate submission. |
| MR-07 | 4/5 | All implied the original sender via the resend request. Sample 5 also introduced thanks. |
| MR-10 | 1/5 | Samples 1 and 4 omitted the message. Samples 2 and 5 prefaced it with commentary. |
| MR-13 | 5/5 | All preserved the unconfirmed cause. |
| MR-14 | 5/5 | All credited the recipient and kept the direction of the value change. |
| MR-16 | 5/5 | All retained the sender's responsibility and the correct quote. |
| MR-21 | 5/5 | No audit details leaked into the badge reminder. |
| MR-23 | 5/5 | All retained Support as source after correction. Four final replies sounded more directive. |
| MR-40 | 5/5 | Kept both times, approximate recovery, cause, impact and follow-up. |

**45/50 (90%)** met the rubric. No critical factual reversal was observed. The main comparison question is whether a candidate reliably returns ready-to-copy text when little editing is needed, without losing the baseline's strong attribution and uncertainty handling.

## Limits and follow-up

This is a paired-comparison starting point, not evidence of improvement. There were five independent contexts, not fifty. Actors could see adjacent cases and future user turns within each batch. MR-21 and MR-23 assess scripted sequences only. Replay the same batch format for comparability and separately check live turn-by-turn behavior. The exact model build and sampling parameters were unavailable. Responses often repeated. One reviewer scored the outputs after collection. Do not infer statistical independence, native activation, standalone installation, routing or safety coverage. The other 38 IDs and all candidate runs remain unexecuted.
