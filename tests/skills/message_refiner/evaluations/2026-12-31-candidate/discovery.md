# Folder discovery on Windows

Codex CLI 0.180.0-alpha.5.1 listed the local build on 2026-12-31. This was a discovery probe with no model turn, plugin installation or authenticated operation.

1. Use a disposable directory under `tests/.tmp/` with an empty project, a separate temporary Codex home and an isolated OS temporary directory. Copy only the complete `skills/message-refiner` folder to the project's `.agents/skills/`. A local fixture marker identifies the project root.
2. In the temporary home only, disable analytics, update checks and feedback. Trust only the fixture project. Disable overlapping user-level toolkit copies there using their observed skill paths. No host preference files change.
3. Start `codex app-server --stdio` in the fixture and exchange `initialize`, `initialized` and `skills/list` (project cwd, force reload). Match the returned path to the fixture. Compare the bytes of each discovered project SKILL.md against its source and check enabled state, scope and display label. End the disposable server.
4. Repeat with the whole source skill set in another temporary project.

| Selection | Enabled project skills | Other enabled routers | Errors | Observation |
| --- | ---: | ---: | ---: | --- |
| Message folder alone | 1 | 0 | 0 | `devcraft-toolkit:message-refiner`, repo scope, Message Refiner |
| All folders | 21 | 0 | 0 | Same owner and label, plus `devcraft-toolkit:devcraft-router` and the other 19 skills |

Both final server processes exited 0. Initial probes searching for an unqualified name found no match. Looking at project paths exposed the namespace and a separate user-scoped router. A temporary home alone did not hide that router. The final checks above isolated the project selection using only the temporary configuration. The fixture was nested under the source checkout. Neither the namespace nor project isolation is assumed for another client or top-level installation.

MR-35 covers two observations. The CLI discovered an independent folder. The text response was evaluated separately from supplied instructions. An authenticated end-to-end invocation was not exercised.
