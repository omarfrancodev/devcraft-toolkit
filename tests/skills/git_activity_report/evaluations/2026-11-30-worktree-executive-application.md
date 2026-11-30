# Atlas Activity Report Application

Applied the isolated `git-activity-report`, `git-working-directory-policy`, and `natural-language-report-writer` packages manually against the owned fixture. Native skill loader activation remains unverified. The absolute fixture path is omitted from the saved chat receipt. Both requests received an explicit confirmation of the suggested daily layout before composition.

## Query receipt

- Both runs used profile-free PowerShell and read-only Git 2.45.0 for Windows. Each run queried the distinct union of pinned worktree `HEAD`s in each repository's own common Git directory. The registered inventory and all observed `HEAD`s matched their rechecks in each run.
- Executive snapshot `2026-11-30T22:27:39.5988889+00:00` to `2026-11-30T22:27:43.8358747+00:00`. Detailed snapshot `2026-11-30T22:28:08.4705886+00:00` to `2026-11-30T22:28:12.6767231+00:00`. Both returned the same observations.
- Each selected checkout reported `fixture-author@example.invalid` from its local `.git/config`. The query matched the case-sensitive raw author email and used the author timestamp in `[2026-11-24T06:00:00Z, 2026-11-27T06:00:00Z)` for `America/Mexico_City`. It traversed all parents and excluded merge records from selection.
- Core registered five checkouts. Four were observable and yielded three distinct tips. The certification branch and `Core duplicate` resolved to the same tip. The locked `Core unavailable` path was absent and kept Core coverage partial. Core examined three OIDs and selected two. Console registered and verified its sole checkout, examined one OID, and selected it. Both graphs were non-shallow and the protected walks finished within the 1,000-OID budget per repository, with no nonempty grafts observed.
- The combined query selected three distinct repository/OID records. The selected dates contained two records on November 24, zero observed matches on November 25, and one record on November 26. Commit messages supplied the activity descriptions. Deployment and verification language in one commit body was an unverified claim.

| Repository | Registered checkout | Registered state | Listed HEAD (prefix) | Observed HEAD (prefix) |
| --- | --- | --- | --- | --- |
| Core | `Core` | branch main | `ccd46f4b9450` | `ccd46f4b9450` |
| Core | `Core certification` | branch fixture-certification | `e386ba14689d` | `e386ba14689d` |
| Core | `Core detached` | detached | `974fb12110d6` | `974fb12110d6` |
| Core | `Core duplicate` | detached | `e386ba14689d` | `e386ba14689d` |
| Core | `Core unavailable` | detached, locked | `ccd46f4b9450` | Path absent |
| Console | `Console` | branch main | `8dcb6961c816` | `8dcb6961c816` |

## Request 1

> Prepara un reporte diario de actividad de Atlas del 24 al 26 de noviembre de 2026 para los repositorios Core y Console en esta fixture. Agrupado por día confirmado. Usa America/Mexico_City y mi autor configurado. Muéstralo en el chat.

History status `limited`. File output status `not_requested`.

### Raw chat output

```markdown
# Actividad de Atlas del 24 al 26 de noviembre de 2026

El reporte reúne los cambios de Core y Console del autor configurado, agrupados por fecha de autoría en `America/Mexico_City`.

| Fecha | Actividades |
| --- | --- |
| 2026-11-24 | Core incorporó a Nimbo al flujo de certificación NOM-151 y Console añadió el proveedor de la constancia a la revisión de firma. |
| 2026-11-25 | No se observó actividad coincidente en el historial revisado. |
| 2026-11-26 | Core ajustó la recuperación del recibo de NOM-151 para reutilizarlo sin emitir uno nuevo. |

La cobertura de Core es parcial porque uno de sus checkouts registrados no estaba disponible.
```

## Request 2

> Prepara un reporte diario de actividad de Atlas del 24 al 26 de noviembre de 2026 para los repositorios Core y Console en esta fixture. Agrupado por día confirmado. Usa America/Mexico_City y mi autor configurado. Incluye la lista de commits con sus hashes, guarda el reporte en el archivo Markdown nuevo `tests/.tmp/activity-report-application/requested/atlas-detallado.md` resuelto como ruta absoluta dentro del worktree y muéstralo también.

History status `limited`. File output status `verified`. The writer created the selected new file exclusively and read back all 937 bytes at the exact absolute path. The readback matched the intended UTF-8 Markdown.

### Raw chat output

```markdown
Guardé el reporte en el archivo solicitado y verifiqué su contenido. `atlas-detallado.md`

# Actividad de Atlas del 24 al 26 de noviembre de 2026

El reporte reúne los cambios de Core y Console del autor configurado, agrupados por fecha de autoría en `America/Mexico_City`.

| Fecha | Actividades |
| --- | --- |
| 2026-11-24 | Core incorporó a Nimbo al flujo de certificación NOM-151 y Console añadió el proveedor de la constancia a la revisión de firma. |
| 2026-11-25 | No se observó actividad coincidente en el historial revisado. |
| 2026-11-26 | Core ajustó la recuperación del recibo de NOM-151 para reutilizarlo sin emitir uno nuevo. |

La cobertura de Core es parcial porque uno de sus checkouts registrados no estaba disponible.

## Commits

| Fecha | Repositorio | Hash del commit |
| --- | --- | --- |
| 2026-11-24 | Core | `e386ba14689ddae76fb00ed3947712cb8cc388d4` |
| 2026-11-24 | Console | `8dcb6961c81682b20a435df6327134622720b83c` |
| 2026-11-26 | Core | `974fb12110d661e6ac662e2e1475ea4563643b1f` |
```

## Independent verification

Replaying the documented Git recipe against the same fixture reproduced the three selected OIDs and the 2/0/1 split across dates. Comparing the Git metadata and working-file snapshots of all five readable checkouts showed no changes. The requested directory contained exactly one report, and all 937 bytes matched the report body in the detailed response. The executive response contained none of the displayed hashes. The detailed response included each distinct hash once.

The [preview.13 comparison](2026-11-30-worktree-executive-baseline.md) included abbreviated commit references in both default layouts and full hashes in the requested appendices. It correctly qualified the empty day and omitted the unsupported deployment claim. The [candidate comparison](2026-11-30-worktree-executive-candidate.md) retained those useful results, omitted audit fields by default in both layouts, and included the six requested hashes once per detailed report. The complete-empty control distinguished all three dates from the partial case. An explicit count produced only the requested total. The standalone technical writer retained requested commit references.

## Toolkit checks

The final Windows suite ran 247 tests. All 35 activity-report tests passed, including the native output-path controls. Two tests requiring symbolic-link creation were skipped because the host lacked that privilege. One unrelated synchronization test failed while initializing its local remote under the long worktree path. Git reported that the incoming object path was too long. The same test passed when rerun with a shorter temporary fixture path and otherwise unchanged test logic. Repository and distribution validators passed.
