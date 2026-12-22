# Cross-date context in activity reports

On 2026-12-21, independent Codex writers exercised [EXEC-13](../../scenarios/report-formats-and-output.md#exec-13-inputs) against the local `git-activity-report` and `report-writer` instructions. The client build number was unavailable. Each writer received only the instructions and selected facts in a fresh context, with the layout confirmed in Spanish. The baseline used `fe6a40ff3bffee058969453ff43b434e8e6e5d69`. The candidate used the same checkout with the local rule change. The simulations covered writing after history selection. They did not exercise native activation or file delivery.

## Inputs and observations

The daily request covered Pedidos from November 2 through November 4, 2026, using the two messages in EXEC-13 and complete author-date coverage in America/Mexico_City. The ordinary runs used short aliases A and B for the two records. The traceability run used the full fixture OIDs.

- Before the change, the Wednesday explanation was “Se ajustó la exportación para incluir solo los pedidos que coinciden con el estado seleccionado.” Monday described the previous behavior, but Wednesday omitted the comparison.
- After the change, the daily output below kept documentation on Monday and contrasted both states on Wednesday. The general output combined both observations without a table.
- A separate daily run requesting traceability and totals reported one commit on Monday, zero on Tuesday and one on Wednesday. It listed each OID once on its own date.
- The November 4 only run received B alone. It said “Al exportar, se incluyen solo los pedidos que cumplen el filtro de estado seleccionado.” It made no claim about the previous behavior.

## General output

### Reporte general de actividades de Pedidos

**Del 2 al 4 de noviembre de 2026** · Actividad del autor seleccionado

El 2 de noviembre se documentó que la exportación de pedidos ignoraba el filtro de estado seleccionado. El 4 de noviembre se corrigió la exportación para que incluya únicamente los pedidos que coinciden con el estado elegido.

## Daily output

### Reporte diario de Pedidos

Actividad del autor seleccionado del 2 al 4 de noviembre de 2026, según la fecha de autor en la zona horaria de Ciudad de México.

| Fecha | Actividades |
| --- | --- |
| 2026-11-02 | **Documentación de la exportación.** Se documentó que la exportación de pedidos ignoraba el filtro de estado seleccionado. |
| 2026-11-03 | No se registró actividad que coincidiera con los criterios del reporte. |
| 2026-11-04 | **Filtro de estado en la exportación.** Antes, la exportación ignoraba el estado seleccionado. Ahora aplica el filtro y solo incluye los pedidos que coinciden con ese estado. |

## Detailed daily output

### Pedidos · Reporte diario del 2 al 4 de noviembre de 2026

El reporte cubre todos los commits del autor seleccionado en el repositorio Pedidos, agrupados por fecha de autor en la zona horaria `America/Mexico_City`.

| Fecha y total de commits | Actividades |
| --- | --- |
| 2026-11-02 · 1 commit | **Documentación de la exportación.** Se documentó que la exportación de pedidos ignoraba el filtro de estado seleccionado. |
| 2026-11-03 · 0 commits | No hubo actividad que coincidiera con los criterios de este día. |
| 2026-11-04 · 1 commit | **Filtro de estado al exportar.** La exportación antes ignoraba el estado seleccionado. Con la corrección, aplica el filtro y solo incluye los pedidos que coinciden con ese estado. |

#### Trazabilidad de los commits de Pedidos

- 2026-11-02 · `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa` · Documentación del comportamiento de la exportación.
- 2026-11-04 · `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` · Corrección del filtro de estado al exportar.

## Historical comparison

The real-history rerun used the [same October 24–26 selection](../2026-12-21-period-overview/README.md#historical-input) for both layouts. The coordinator rechecked six worktrees and 163 reachable commits. All 46 selected IDs, messages and changed-file statistics matched the earlier sample. The writers worked read-only. The coordinator kept the local instruction changes, scenario and evaluation evidence outside the index.

An independent writer produced [both historical reports](reports.md). The daily output groups the work under four, three and three headings respectively. When interpreting the original outputs, staged edits take priority by default within the requested paths, and the required reviews and checks depend on the applicable merge policy. The simulated November case isolates the cross-date behavior.
