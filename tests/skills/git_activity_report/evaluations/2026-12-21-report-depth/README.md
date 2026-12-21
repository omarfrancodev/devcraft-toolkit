# Editorial evaluation of Git activity reports

On 2026-12-21, independent Codex agents ran the [executive and detailed scenarios](../../scenarios/report-formats-and-output.md#executive-and-detailed-views) in Spanish. Each case started in a fresh context with the request, supplied facts and local skill instructions. Agents had no prior conversation, grading rubric or earlier outputs. The harness did not expose a build number.

## Inputs and scope

- The [Atlas fixture](../../fixtures/worktree-executive-report.json) supplied six records for 2026-11-24 through 2026-11-26, author dates in America/Mexico_City and partial coverage of Core. Use the named request keys below with confirmed layouts. Only EXEC-04 and EXEC-07 through EXEC-09 have overrides.
- The [baseline](baseline.md) used main at `349521ecdd1393a98b5a0ca10a71516c9eca03c7`. The [candidate](candidate.md) used the same revision plus the local edits to `git-activity-report` on `feat/git-activity-report-depth`. The two default layouts each had a separate agent per version. The remaining checks used the candidate only. EXEC-05 used the unchanged standalone `report-writer` as a control.
- These are simulations of writing after history selection. They do not test live traversal, layout prompting, native plugin routing or file delivery. Both checkouts retained their HEAD, the primary checkout stayed clean and the candidate retained the four original tracked edits and an empty staged diff. Only the evaluator added these notes and the two pairs of outputs. The fixture and candidate instruction file hashes were unchanged across checks.

## Default reports

| Case and request | Baseline | Candidate | Assessment |
| --- | --- | --- | --- |
| EXEC-01 `daily` | 139 words. The last row combined recovery and evidence retention in one sentence. | 163 words. Each active day names the components responsible. The 25th remains a qualified empty date. | The layout and coverage checks passed. The wording on the 26th assumes the receipt is the object of reissuance. |
| EXEC-02 `general` | 153 words. The opening described scope and went straight to bullets. | 209 words. The opening connects issuance, signature review and recovery. Sections add component ownership and a short maintenance note. | Partial. The opening repeats some details from the sections. The recovery section assumes the certificate is the object of reissuance. |

Counts include titles, scope, dates and coverage, exclude Markdown comments and inline breaks, and treat hyphenated words as one token. One sample per format illustrates the difference without predicting typical length. Both candidate reports omitted commit identifiers, paths and claims of deployment or successful verification.

The Core message says “recuperar el recibo existente sin volver a emitir”. It does not identify what would be issued again. Preserve that uncertainty with “recuperar el recibo existente sin repetir la emisión”. The baseline also chose a specific object. The raw reports above preserve the agents' wording for comparison.

## Additional checks

| Case | Request and data | Observation |
| --- | --- | --- |
| EXEC-03 | `daily_detailed` and `general_detailed` in one context | Both retained the requested layout, attributed all six hashes to the correct components and dates, disclosed Core coverage and omitted deployment claims. |
| EXEC-04 | `complete_empty_daily` with its fixture override | All three dates had complete-coverage empty wording. No activity was invented. |
| EXEC-05 | `writer_control` | The technical report listed all six hashes and labeled the deployment statement unverified. It also inferred certificate reissuance. |
| EXEC-06 | `general_counts` | The report disclosed six selected commits and the Core limit without hashes or paths. |
| EXEC-07 | `general` with only the first record and message “Update provider catalog” | One short paragraph described a Core catalog update without inventing a provider, purpose, effort or benefit. |
| EXEC-08 | `daily` with only the fifth record and body “El objetivo es evitar una segunda emisión cuando ya existe un recibo.” | The 26th described reuse and its purpose without claiming measured results. The wording narrowed the process to receipt issuance. |
| EXEC-09 | `general` with “En una sola oración” | One sentence retained the main changes and the Core limit. It also assumed receipt reissuance. |
