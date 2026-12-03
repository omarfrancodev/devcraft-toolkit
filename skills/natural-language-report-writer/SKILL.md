---
name: natural-language-report-writer
description: Use when a user asks to turn supplied facts or evidence into an activity report, progress update, or summary for a specific audience or format, including a report requested as a local file.
---

# Natural-Language Report Writer

Turn the evidence supplied with the request into a clear report. Resolve language, audience, purpose, structure and level of detail.

## Choose the output

| Request or state | Output |
| --- | --- |
| Report content or chat only | Return the report in the conversation. |
| Explicit save and exact usable local destination | Write that report only and verify matching readback. |
| Explicit save without a selected destination, or existing file without replacement permission | Ask for the destination or permission before writing. Preserve useful draft content when the evidence permits. |

Do not choose a path, create directories or companion files, or post externally.

- Use an explicit language instruction for the report when present. Otherwise use the language of the user's request; use English only when the language is indeterminate. An explicit instruction such as “answer in Spanish” takes precedence even when the surrounding request is in English.
- Use only supplied facts or information deliberately inspected within the user's authorized scope. Keep completed work, ongoing work, open items, and uncertainty distinct. Preserve dates, numbers, names, filenames, identifiers, and technical details without inventing impact, authorship, tests, or completion.
- Follow the user's requested format and audience first. When no structure is requested, use the bundled English template as a starting point, translate visible headings into the resolved language, and omit optional sections that have no supported content. Keep template placeholder keys unchanged in the source file and replace them in rendered output.
- If evidence is missing or conflicting, state the limitation or preserve the conflict. Ask a focused question only when the uncertainty prevents a useful, accurate report. A failed write or readback is reported as a failure.

Use [report-quality.md](references/report-quality.md) for evidence, language, structure, and file-output decisions. The starter structure is in [report.md](assets/report.md).
