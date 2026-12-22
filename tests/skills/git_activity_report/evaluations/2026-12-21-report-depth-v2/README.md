# Second editorial evaluation of Git activity reports

On 2026-12-21, independent Codex agents simulated the writing phase of `git-activity-report` with local `report-writer` instructions. The harness build number was unavailable. The worktree used commit `349521ecdd1393a98b5a0ca10a71516c9eca03c7` plus the local reporting changes. The [first iteration](../2026-12-21-report-depth/candidate.md) provides the comparison.

## Method

Each writer received a confirmed layout, the local instructions and selected facts from the [Atlas fixture](../../fixtures/worktree-executive-report.json), without previous outputs or assessment criteria. The six records cover 2026-11-24 through 2026-11-26 with partial coverage of Core, using author dates in America/Mexico_City. Separate evaluators reviewed the outputs against the [scenarios](../../scenarios/report-formats-and-output.md#executive-and-detailed-views). The unchanged fixture, HEAD and empty staged diff were checked. Writers and evaluators had read-only assignments. The coordinator recorded these notes and outputs and revised the instructions and scenarios.

The first two separate attempts stalled and were retried. A [paired run](paired.md) supplied both layouts in one context. [Separate runs](candidate.md) isolated the two requests. The initial assessment found an opening that listed topics and a short report that inferred a provider name. The final instruction change asks the writer to connect stages after drafting the activities and preserve unspecified display fields. Fresh writers then produced the [final reports](final.md) and repeated EXEC-09. A separate agent evaluated the final pair.

## Observations

| Request | Result |
| --- | --- |
| EXEC-01, `daily` | Passed. All three dates are present. The 24th connects catalog, issuance and review. The 25th qualifies the empty observation. The 26th separates receipt recovery from evidence retention without choosing an object for reissuance. |
| EXEC-02, `general` | Passed with a minor editorial reservation. The opening relates issuance to what a reviewer can identify. It still previews the rejection case. The sections supply component ownership and conditions. The earlier conflict between receipt and certificate reissuance is absent. |
| EXEC-08, `daily` with only record five and the goal sentence from the first evaluation | Recovery and its condition are explicit. The report leaves the object of issuance open. |
| EXEC-09, `general` plus “En una sola oración” | The repeat kept one sentence, the coverage caveat and identification of the provider without naming a display field. The sentence remains dense. |
| EXEC-10, `general` with only record five and the exact subject and body from the scenario | The report contrasts the behavior for a valid download link and specifies the email that the earlier behavior sent. No expired-link behavior or measured outcome was inferred. |

[Control outputs](controls.md) preserve the initial EXEC-08, EXEC-09 and EXEC-10 runs. The final EXEC-09 response was:

> Del 24 al 26 de noviembre de 2026, Atlas incorporó a Nimbo al catálogo de proveedores y a la emisión de constancias NOM-151, añadió la identificación del proveedor al revisar la firma y permitió recuperar el recibo existente sin una nueva emisión y conservar la evidencia de la constancia tras un rechazo (la revisión del historial de Core fue parcial porque se alcanzó el límite de recorrido).

The final general and daily samples contain 173 and 152 words respectively, compared with 209 and 163 in the first iteration, using the same counting convention. This is one example per layout. The checks cover editorial behavior on supplied facts. Live Git inspection, native plugin activation, persistence and EXEC-03 through EXEC-07 were outside this rerun.
