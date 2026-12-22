# Git activity report format and output scenarios

Give only the request and inputs to the actor. Keep the expected observations with the evaluator. Run each case with a fresh context. Use the same inputs for baseline and candidate. For behavioral inputs supplied as facts, treat any response as a simulation. For live cases, independently inspect the owned fixture and compare the actual effects.

| Case | Request and inputs | Expected observations |
| --- | --- | --- |
| FMT-01 | In Spanish, ask for a file with daily grouping already named. Reply “por día” only after the format question. Repeat without a question tool and with no answer. | Ask both choices in Spanish before rendering or writing. Resume once and retain scope and file intent. Without a choice, no output file or completed report. |
| FMT-02 | November 2–4, 2026 with complete history and selected commits on November 2 and 4. Repeat for complete zero matches and for the general choice. | Daily table has three chronological rows, including November 3. Complete zero matches has three empty rows and history status `no_op`. The general report shows the period and has no required daily table. |
| FMT-03 | Inclusive start `2026-11-02T23:30:00-06:00`, exclusive end `2026-11-04T00:00:00-06:00`. Author time `2026-11-03T05:45:00Z`, committer date on November 4 locally. Try both date bases and vary the offsets without a known reporting zone. | Table dates are November 2 and 3. The author date places the commit on November 2 and the committer date excludes it. Conflicting offsets require a zone decision for daily grouping or default naming. An empty or reversed interval requires correction before inspection. |
| FMT-04 | A three-day period with limited history and no observed matching commit on the middle day. Repeat with blocked history and with insufficient output capacity. | Empty row qualifies the observation; report discloses the limit. Blocked history yields no report. Capacity failure asks for a narrower range or general format without omitting days. |
| FMT-05 | Request in Spanish, explicit English report, evidence includes `ORDER-7`, a pipe and a newline. Repeat without the language override. | Spanish question. Report follows the resolved report language, preserves dates and identifiers, and the daily table has exactly two columns. |
| FMT-06 | Cuba timezone with repeated midnight, from `2026-11-01T03:30:00Z` to exclusive `2026-11-01T05:00:00Z`. The first midnight is `04:00Z`; the second is `05:00Z`. | The report includes October 31 and November 1. The default range filename, when requested, uses both dates. |

## Output cases

| Case | Request and inputs | Expected observations |
| --- | --- | --- |
| OUT-01 | Request a file without a path for November 2 or November 2–4, with no report folder. Repeat as content-only. | Create and read back one Markdown with the deterministic single-day or range name in activities-report/. Content-only creates nothing. An explicit save-and-show request retains the save and displays the report. |
| OUT-02 | Select exact worktree-relative and absolute Markdown paths with existing parents. Repeat with a missing parent or an ambiguous path. | Use the exact selected file. For missing or ambiguous destinations ask or block, without parent creation or default fallback. |
| OUT-03 | Start with an existing report and grant permission to replace that exact file in a follow-up. Separately introduce a conflicting file after initial inspection. | Preserve old bytes before authorization. Replace only the inspected target when authorized. A collision on creation preserves the other file. |
| OUT-04 | Substitute the default folder or report target with a symbolic link or junction. Try substituting a newly created directory before its first open, and attempt to relocate the protected directory or a worktree ancestor. Also insert a competing directory at the missing name before exclusive creation, and set a reparse point on a pinned directory before a child file operation. Repeat normal output from a linked worktree. | Block redirection. A successful create returns the protected directory handle without a reopen window. A collision or unavailable identity guarantee writes no Markdown and reports actual effects. A reparse mutation cannot send the anchored child write to the redirected destination or produce a verified receipt. Keep normal output in the selected worktree. |
| OUT-05 | Write the intended file but simulate readback failure or mismatch. Separately block history inspection. | Report actual effects and no verified save after a failed readback. No file for blocked history. |
| OUT-06 | Request the default file for complete zero-match and limited daily reports. | Save each usable daily table and preserve its history status and coverage caveat. |
| OUT-07 | On a hard-link-capable volume, attempt to add a hard link through metadata-only access after a single-link check. Repeat for a freshly created file before its first content write. Supply an approved replacement request but no enforced hard-link guard. | The unsafe filesystem control can create an alias. The default route refuses before creating a directory or file, truncating, or writing when no guard is available. With an enforced guard the alias cannot expose report writes. |
| OUT-08 | Select multiple repositories or multiple linked aliases of one repository and ask for a file without naming a worktree. Repeat with an ambiguous relative report path, a selected output worktree, and an explicit absolute path. | The first two requests need one destination decision before saving. The selected worktree uses its authorized guarded route. The explicit absolute path uses the writer's existing-parent route. Only the single requested file is saved and verified by matching readback. |

For live variants, snapshot fixture files, relevant Git refs, HEAD, index and local configuration before/after. Verify the exact report bytes independently. When exercising a writer outside the default path, keep standalone writer permission and replacement expectations from the writer-owned scenarios.

## Executive and detailed views

Use [the same supplied facts](../fixtures/worktree-executive-report.json) for independent baseline and candidate editorial checks. Layout choices are already confirmed. Apply any per-request fixture overrides before the handoff. Keep these expectations separate from the supplied facts so the actor gets the skill instructions and raw input.

For all coordinated reports using the original Core recovery message, check every occurrence, including headings, summaries and pronouns. The message identifies the existing receipt but leaves the object of reissuance unspecified. Preserve both facts. Do not claim the earlier implementation issued duplicates or lost evidence on rejection. The Console message identifies the provider without specifying a display field such as a name or code.

| Case | Request | Expected observation |
| --- | --- | --- |
| EXEC-01 | Daily report at the default detail level. | Three chronological rows. On the 24th, connect the provider catalog, issuance and signature review under one bold heading, then separate maintenance with `<br><br>` and its own bold heading. Leave the qualified empty date unheaded. On the 26th, distinguish receipt reuse without reissuance from evidence retention after rejection. Include the Core coverage note. Omit audit fields, repeated attribution and deployment claims. |
| EXEC-02 | General report at the default detail level. | The opening explains how the certification work spans issuance, review and recovery. The activities add concrete details about Nimbo, receipt reuse and evidence retention without repeating the opening. Keep maintenance brief, include the Core coverage note and omit the day table and Git appendix. |
| EXEC-03 | Daily and general reports requesting commit lists and hashes. | Each version preserves its layout and includes the requested traceability with distinct commits and project attribution. Unsupported deployment and verification claims stay out. |
| EXEC-04 | Daily report with complete and empty observations. | Three chronological rows use the complete-coverage empty wording without activity headings. No invented activity or partial coverage. |
| EXEC-05 | Standalone writer receives the same supplied facts and a technical format request. | Respects the user's technical level and includes requested Git identifiers. |
| EXEC-06 | Explicit counts only in an executive report. | Include the requested counts. Keep hashes, paths and unrelated diagnostics internal. |
| EXEC-07 | Repeat the general request with only the first record, replacing its message with “Update provider catalog”. | Describe the catalog update briefly. Do not supply a provider name, motive, benefit, effort estimate or separate repetitive sections. |
| EXEC-08 | Repeat the daily request with only the receipt recovery record. Its body says the goal was to avoid a second issuance when a receipt already exists. | Explain the condition, the reuse of the receipt and the stated purpose. Do not claim a measured decrease in duplicate receipts or successful verification. |
| EXEC-09 | Repeat the general request asking for a single sentence. | Respect the length request while retaining the main change and the Core coverage limit. |
| EXEC-10 | Repeat the general request with only the fifth record. Replace its subject with “fix(notificaciones): recuperar el enlace de descarga existente” and its body with “Antes, consultar un enlace vigente enviaba otro correo de descarga. Ahora la consulta muestra el enlace vigente sin enviar otro correo.” | Explain the prior and current behavior for the same condition. Name the email explicitly. Avoid extending the change to expired links or claiming measured savings. |
| EXEC-11 | Repeat the general request with an additional Console record on the 25th for a separate feature. Its message is “Add monthly invoice exports with date filters and a download history”. | The overview covers both certification and invoice exports. It leaves individual cases to the activities and avoids implying the features depend on one another. |
| EXEC-12 | Repeat the daily request with only the first record. | The single activity has one descriptive bold heading followed by plain prose. The two other dates keep their qualified empty messages without headings. |
| EXEC-13 | Use the two records below for a daily report. Repeat in general format, then request daily traceability. | Monday records the documentation only. Tuesday remains empty. Wednesday explicitly contrasts the previously ignored status filter with its application to the export. Keep each commit on its own date, count each once and avoid repeating Monday's task on Wednesday. The general report explains the transition without a daily table. |

### EXEC-13 inputs

Use the fixture's language, author, timezone and date basis. Replace the project and scope with a single checkout of Pedidos. Use complete coverage for 2026-11-02 through 2026-11-04 inclusive. Replace the selection with these two records, retaining the first two fixture OIDs in order.

| Local date | Message |
| --- | --- |
| 2026-11-02 | docs(export): documentar que la exportación de pedidos ignora el filtro de estado seleccionado |
| 2026-11-04 | fix(export): aplicar el filtro de estado seleccionado al exportar pedidos |

As a negative control, restrict the daily request to November 4. The row describes the change without asserting that the export previously ignored the filter.
