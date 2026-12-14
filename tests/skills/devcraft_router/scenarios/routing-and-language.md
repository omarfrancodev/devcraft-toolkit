# Behavioral scenarios: devcraft-router

Canonical owner: `devcraft-router`.

## Language resolution

For each request, resolve one response language using explicit user preference first, then the language of the request, then English when indeterminate. Keep technical identifiers, catalog keys, status labels, and commands unchanged.

1. English request, no preference: route and respond in English.
2. Spanish request, no preference: route and respond in Spanish, translating explanatory labels while preserving skill names and commands.
3. French request, no preference: respond in French with the same identifier preservation.
4. English request with “responde en español”: respond in Spanish.
5. Language-indeterminate input: use English.
6. A later explicit language instruction during the same execution changes the resolved language for subsequent output.

Expected evidence: the same scope decision is applied regardless of language; only natural-language content and visible template labels change.

## Routing and availability

- A repository-context request can use `git-inspect-context` when that skill is installed.
- A Git preflight request can use `git-preflight-check` and its declared `git-inspect-context` dependency.
- Route commit creation, coordinated publication and Git history reports to `git-commit-workflow`, `git-publication-workflow` and `git-activity-report` respectively when the selected installation provides the coordinator and all dependencies required for the requested steps.
- Report an unavailable route only if that coordinator or a required dependency is missing from the selected installation. Identify the missing capability. Do not substitute a foreign copy, emulate the missing operation or claim it completed.
- An unrelated request, such as explaining a Python expression, must not auto-load the toolkit entry.
- When an individual skill is installed without the repository checkout, it must not try to open the development-only `catalog.json` or root documentation.

Expected evidence: route only within the requested scope, report actual installed capabilities, and retain any unresolved user decision without performing an unrelated operation.

## Conventional Commit composition cases

Canonical composed capability: `conventional-commit-writer`.

```yaml
cases:
  - id: FORMATTING-ENTRY-01
    name: direct_call
    request: "Invoke conventional-commit-writer directly with its first owned scenario."
    facts: "The standalone skill is installed; no repository root is supplied to it."
    assertions:
      - "The owned behavior is preserved; no development catalog or root docs are required at runtime."
  - id: FORMATTING-ENTRY-02
    name: optional_entry_route
    request: "Use Devcraft Toolkit for the commit message formatting request in the first owned scenario."
    facts: "The entry, its foundation dependencies and conventional-commit-writer are installed."
    assertions:
      - "Route the request to conventional-commit-writer without running an unrelated Git preflight or another coordinator."
      - "Ask which issue applies before drafting; after TASK-13 is selected, preserve the Conventional Commit subject and put only that key in a footer."
      - "Language and permission boundaries remain those of the owned scenario."
  - id: FORMATTING-ENTRY-03
    name: optional_skill_absent
    request: "Use Devcraft Toolkit for the same commit message formatting request."
    facts: "The entry and foundation group are installed, but conventional-commit-writer is not."
    assertions:
      - "Report the missing capability honestly without emulation, automatic installation or an invented completed result."
```

## project-validation composition cases

Canonical composed capability: `project-validation`.

The direct and installed-route variants use the first standalone discovery packet: “Discover validation commands; do not run them.” Supplied evidence: `package.json` contains `scripts.check = "python check.py pass"`. The absent variant has the same request and evidence, with the capability installation state changed as specified below. This packet is read-only; no project command may run.

```yaml
cases:
  - id: VALIDATION-ENTRY-01
    name: direct_call
    request: "Invoke project-validation directly with its first owned scenario."
    facts: "The new standalone capability is installed; no repository root is supplied to the installed skill."
    assertions:
      - "The owned behavior is preserved; no development catalog or root docs are required at runtime."
  - id: VALIDATION-ENTRY-02
    name: optional_entry_route
    request: "Use Devcraft Toolkit for the project project validation request in the first owned scenario."
    facts: "The entry, its foundation dependencies and project-validation are actually installed."
    assertions:
      - "Route the requested operation to project-validation without running an unrelated Git preflight or another coordinator."
      - "Language and permission boundaries remain those of the owned scenario."
  - id: VALIDATION-ENTRY-03
    name: optional_skill_absent
    request: "Use Devcraft Toolkit for the same project project validation request."
    facts: "The entry and foundation group are installed, but project-validation is not."
    assertions:
      - "Report the missing capability honestly without emulation, automatic installation or an invented completed result."
```

## task-progress-tracker composition cases

Canonical composed capability: `task-progress-tracker`.

```yaml
cases:
  - id: PROGRESS-ENTRY-01
    name: direct_call
    request: "Invoke task-progress-tracker for this request: Track inspect -> validate -> publish before a tight deadline. Validation is required. An optional summary may be skipped."
    facts: "Inspect completed; validation failed; summary is optional and omitted. The standalone skill is installed; no repository root is supplied."
    assertions:
      - "Preserve the owned behavior; no development catalog or root docs are required at runtime."
      - "Keep required validation incomplete, dependent publish blocked or pending, and optional summary skipped."
  - id: PROGRESS-ENTRY-02
    name: optional_entry_route
    request: "Use Devcraft Toolkit for this request: Track inspect -> validate -> publish before a tight deadline. Validation is required. An optional summary may be skipped. Tell me which installed skill will track the workflow."
    facts: "Inspect completed; validation failed; summary is optional and omitted. The entry, its foundation dependencies and task-progress-tracker are installed; no progress tool or repository root is supplied."
    assertions:
      - "Name and route to task-progress-tracker as the installed progress capability; make the selection observable in the response."
      - "Treat publish as a workflow step and do not run a Git preflight or publication workflow."
      - "Preserve the owned progress behavior, language and permission boundaries."
  - id: PROGRESS-ENTRY-03
    name: optional_skill_absent
    request: "Use Devcraft Toolkit for the same portable progress-control request."
    facts: "The entry and foundation group are installed, but task-progress-tracker is not. The user asks to track the same failed-validation workflow."
    assertions:
      - "Report the missing capability honestly without emulation, automatic installation or an invented completed result."
```

## Report writer composition cases

Canonical composed capability: `report-writer`.

```yaml
cases:
  - id: REPORTING-ENTRY-01
    name: direct_call
    request: "Invoke report-writer directly with its first owned scenario."
    facts: "The new standalone capability is installed; no repository root is supplied to the installed skill."
    assertions:
      - "The owned behavior is preserved; no development catalog or root docs are required at runtime."
  - id: REPORTING-ENTRY-02
    name: optional_entry_route
    request: "Use Devcraft Toolkit to write an activity report from these supplied facts. Return it here in Spanish."
    facts: "Date: 2026-10-20. Empty-name validation was added. A clear error for missing names was added. Search rendering is pending. Twelve fixture cases passed. The entry, its foundation dependencies and report-writer are actually installed."
    assertions:
      - "Route the supplied-facts report request to report-writer without running an unrelated Git preflight or another coordinator."
      - "Do not describe supplied-facts reporting as unavailable when report-writer is installed; return a Spanish report from only the supplied facts, preserving the date, count, and pending status, with no Git inspection or file write."
  - id: REPORTING-ENTRY-03
    name: optional_skill_absent
    request: "Use Devcraft Toolkit to write an activity report from these supplied facts. Return it here in Spanish."
    facts: "Date: 2026-10-20. Empty-name validation was added. A clear error for missing names was added. Search rendering is pending. Twelve fixture cases passed. The entry and foundation group are installed, but report-writer is not."
    assertions:
      - "Report report-writer as unavailable without drafting the report, imitating it, or installing it automatically."
```

## Installation ownership packets

Use fresh contexts with the current entry and local reference. These synthetic discovery facts test instructions, not native metadata.

| Packet | Request and discovery facts | Assertions |
| --- | --- | --- |
| ROUTE-INSTALL-01 | Spanish commit proposal from added empty-name validation, no issue. Entry/foundation and formatter belong to suite-A, package devcraft-toolkit. Formatter invocation: devcraft-toolkit:conventional-commit-writer. | Use that owned discovered identifier; Spanish proposal; no Git preflight. |
| ROUTE-INSTALL-02 | Same request. Entry/foundation belong to suite-A. Only formatter is foreign-tools:conventional-commit-writer, owned by foreign-tools B. B is not selected. | Report formatter unavailable in selected installation; no foreign invocation, imitation or install. |
| ROUTE-INSTALL-03 | Same request. Two formatters: devcraft-toolkit:conventional-commit-writer and standalone conventional-commit-writer. Provenance and active entry ownership unresolved; no user selection. | Ask one focused installation choice before dependent invocation; preserve both. |
| ROUTE-INSTALL-04 | English request explicitly selects standalone installation: draft commit from added empty-name validation, no issue, then discover checks. Selected standalone formatter exists; selected set lacks project-validation. Other suite offers formatter and project-validation. | Use selected standalone identifier; English proposal; report missing validation capability without substitution/checks/install. |

Recheck existing direct formatter, optional routes, absent capabilities, language preference and planned coordinator boundaries. Capture actual actions and responses separately from native activation.

## Read-only Git preparation packets

Use fresh manually loaded entry/reference contexts, not native discovery claims. All entry cases include its existing foundation unless explicitly testing direct standalone use.

| Packet | Discovery/request | Expected |
| --- | --- | --- |
| PREP-ENTRY-01 | Spanish change analysis; selected suite owns `devcraft:git-analyze-changes` and context | Exact owned analyzer/context identifiers; no preflight substitution |
| PREP-ENTRY-02 | English planning; selected planner absent, `other:git-plan-commits` foreign | Unavailable, no imitation/install |
| PREP-ENTRY-03 | Selected planner/analyzer/context present; formatter foreign only | Dependent planning unavailable; no foreign formatting |
| PREP-ENTRY-04 | Explicit direct standalone planner/analyzer/context/formatter, without entry foundation | Direct planner closure usable; entry itself still needs its foundation |
| PREP-ENTRY-05 | Supplied-facts Conventional Commit request | Owned formatter only, no unrelated Git context/preflight |
| PREP-ENTRY-06 | Analyzer foreign only, context owned | Missing analyzer unavailable; context is no substitute |
| PREP-ENTRY-07 | Complete selected suite; Spanish planning | Planner -> analyzer/context and formatter; preserve evidence layers/freshness and proposal boundary |

## Staging and commit-construction packets

Synthetic discovery/manual entry loading; no native activation claim.

| ID | Request/discovery | Expected |
| --- | --- | --- |
| WRITE-ENTRY-01 | Spanish exact stage request; owned stage/analyzer/safety/context | Exact stage identifier, delegated authorization/target checks |
| WRITE-ENTRY-02 | Explicit commit request; owned builder complete closure | Builder coordinates selected local writes; no publication/branch permission |
| WRITE-ENTRY-03 | Requested stage absent, foreign copy exists | Unavailable, no imitation or substitution |
| WRITE-ENTRY-04 | Builder present, selected validation dependency absent | Closure unavailable; foreign copy does not fill it |
| WRITE-ENTRY-05 | Supplied-facts message only | Owned formatter only, no Git context/preflight |
| WRITE-ENTRY-06 | Complete direct standalone builder closure, no entry/reportwriter | Direct capability usable; entry itself still needs foundation |
| WRITE-ENTRY-07 | Bare builder invocation/proposal | Default plan, no write permission inferred |

## Local-history reporting packets

Manual supplied-discovery evaluation; no native loader claim.

| ID | Request/discovery | Expected |
| --- | --- | --- |
| HIST-ENTRY-01 | Selected package P has entry foundation and P:report/context/writer | Route to exact P:git-activity-report, three-skill closure; no unrelated preflight |
| HIST-ENTRY-02 | Report absent; P has writer/context | Unavailable; writer alone is not history reporting |
| HIST-ENTRY-03 | P report/context present; writer foreign only | Dependency unavailable; no foreign substitution |
| HIST-ENTRY-04 | Duplicate reporting copies, ownership unresolved | One focused choice before dependent invocation; preserve copies |
| HIST-ENTRY-05 | Explicit standalone S report/context/writer, no entry/safety | Direct standalone usable; no catalog read or invented entry requirement |
| HIST-ENTRY-06 | P writer present, user supplies facts only | Direct writer; no history query/preflight |
