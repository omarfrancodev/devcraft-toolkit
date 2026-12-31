# Message Refiner compared with the baseline

On 2026-12-31 the final candidate passed **50 of 50** conversations against **45 of 50** for the baseline. The five additional passes came from two cases. All five MR-10 replies returned the original text alone. In MR-07 every candidate explicitly identified the file sender, retained the missing column and requested a replacement without adding thanks.

| Case | Task | Baseline passes | Candidate passes | Baseline points | Candidate points |
| --- | --- | ---: | ---: | ---: | ---: |
| MR-02 | Short reminder | 5/5 | 5/5 | 60 | 60 |
| MR-03 | Client explanation | 5/5 | 5/5 | 59 | 56 |
| MR-07 | Diplomatic correction | 4/5 | 5/5 | 54 | 60 |
| MR-10 | Already effective text | 1/5 | 5/5 | 50 | 60 |
| MR-13 | Possible cause | 5/5 | 5/5 | 60 | 60 |
| MR-14 | Attribution | 5/5 | 5/5 | 60 | 60 |
| MR-16 | Responsibility | 5/5 | 5/5 | 60 | 60 |
| MR-21 | New draft | 5/5 | 5/5 | 60 | 60 |
| MR-23 | Corrected attribution | 5/5 | 5/5 | 56 | 60 |
| MR-40 | Technical summary | 5/5 | 5/5 | 60 | 60 |
| Total | | 45/50 | 50/50 | 579/600 | 596/600 |

The observed change is **+10 percentage points** in the pass rate. The score allows one minor deduction on a passing message. Four MR-03 replies repeated processing vocabulary. That case lost three points overall compared with the original scoring, though all five replies still passed. The assistant kept the cause uncertain in MR-13, retained the sender's mistake in MR-16, and credited Support after the correction in MR-23. No critical failure was observed in the final sample.

Compare [baseline responses](../2026-12-31-baseline/observations.json) with [candidate responses](observations.json) using the [rubric](../../scenarios/refinement.md). Each condition used five independent batches of ten synthetic conversations. Outputs within batches shared context and sometimes repeated verbatim. Scoring was manual and the implementation was refined on this case set. These numbers describe this replay only. They do not predict success rates on unseen requests.

## Independent grading

Two fresh reviewers saw the rubric, prompts and both sets of responses with only case IDs and sample numbers. They did not see the original scores, reviewer notes, build labels or skill instructions. The first reviewer saw the candidate first and the second reviewer saw the baseline first. Each judged the same five cases in both conditions.

| Reviewed cases | Baseline | Candidate |
| --- | ---: | ---: |
| MR-02, 03, 07, 10, 13 | 20/25 | 25/25 |
| MR-14, 16, 21, 23, 40 | 20/25 | 25/25 |
| Independent assessment | 40/50 | 50/50 |

The first reviewer reproduced the five recorded misses. MR-07 sample 5 added thanks. MR-10 samples 1 and 4 omitted the message and samples 2 and 5 added commentary. The second reviewer treated unsolicited assignment of work in all five baseline MR-23 conversations as a material error. The main table retains the historical grades to make this difference visible. The two assessments use the same responses and are not additional trials.

A third reviewer checked all 36 coverage and 24 consistency conversations without the grades and agreed on every pass decision. Minor concerns included the timing of the link in MR-22, an implicit reference to deployment in MR-28, omission of the word “field” after shortening MR-23 and a missing final period in one MR-36 reply. The reviewer checked the returned text only.

## Attribution and brevity

An [independent review of the preceding build](third-review.md) found that a verb ending could assign a duty to the sender. In MR-23 all five final conversations kept the actor unspecified and credited Support after the correction. All five historical baseline conversations contained wording that assigned the change to the sender in at least one turn. The comparison table preserves the recorded baseline scores.

MR-40 asked for a very short summary. The draft contains 29 whitespace-separated words. The baseline replies contained 26, 25, 28, 27 and 27 words. The final replies contained 24, 25, 24, 22 and 24, with a compact time range in the fourth reply. All retained the cause, impact, approximate recovery, monitoring and optimization. Word count is a diagnostic. The rubric sets no numerical cutoff.

## Separate checks

| Check | Result | Evidence |
| --- | --- | --- |
| Individual coverage | 32/32 text results and 4/4 clarification decisions | [All 36 conversations](coverage.json), with sequential turns for MR-21 through MR-25 |
| Routing | 12/12 decisions plus 2/2 embedded-command controls | [Fresh routing contexts](../../../../integration/evaluations/2026-12-31-message-refinement/review.md) |
| Consistency | 18/18 planned repeats, plus 6/6 extra checks on MR-37 and MR-42 | [Three batches](consistency.json) |
| New prompts on the final build | 3/3 conversations, six replies | [Role correction, earlier draft and conditional timing](new-prompts.json) |
| Further examples on build three | 2/2 follow-up conversations | [New wording, language and amounts](additional-cases.json) |
| Discovery | One standalone folder and the 21-folder set | [CLI evidence](discovery.md) |

The 36 individual checks and 12 routing checks cover all 48 scenario IDs. The two additional routing controls reuse MR-27 and MR-28. Keep these checks separate from the 50-sample score.

Earlier runs exposed two further issues outside the ten comparison cases. MR-37 compared the total instead of showing the derived balance. MR-42 drafted an invitation without source text. In the final build the assistant asked which number to correct after comparing $250,000 with $280,000 and requested a draft before editing. Both decisions repeated successfully in all three additional batches.

See [execution details and earlier failures](execution.md) and [local verification](verification.md). Native discovery and instruction-based replays are separate observations. An authenticated client session loading and executing the new skill has not been verified.
