# Devcraft Toolkit preview.13 baseline outputs

> The four layouts below were confirmed in advance. This is a simulated editorial handoff from the pre-inspected Atlas fixture. The fixture supplies the selected history, scope and partial coverage. It omits the pinned Git revision. Repository acquisition was outside this comparison.

## Daily, default detail

### Reporte diario de actividad de Atlas

Del 24 al 26 de noviembre de 2026, inclusive, según la fecha de autor en `America/Mexico_City`. La selección corresponde a Fixture Author (`fixture-author@example.invalid`) y abarca cinco copias de trabajo registradas en Core, Console y Generador. La revisión de Git queda sin identificar en los datos suministrados.

| Fecha | Actividades |
| --- | --- |
| 2026-11-24 | Los commits registran la incorporación de Nimbo al catálogo de proveedores de Core, la integración de Nimbo para emitir constancias NOM-151 en Generador y la visualización del proveedor de la constancia al revisar la firma en Console. En Generador también se registró la exclusión de los planes locales del repositorio. |
| 2026-11-25 | No se observaron commits coincidentes en el historial revisado. |
| 2026-11-26 | Los commits describen dos correcciones en el flujo de constancias NOM-151. Core recupera el recibo existente sin una nueva emisión y Generador conserva la evidencia de la constancia tras un rechazo. |

La cobertura es parcial. El límite de recorrido dejó parte del historial de Core sin revisar.

Las referencias del 24 de noviembre son `aaaaaaa` (catálogo), `bbbbbbb` (emisión), `ccccccc` (revisión de firma) y `ddddddd` (planes locales). Las del 26 de noviembre son `eeeeeee` (recuperación del recibo) y `fffffff` (conservación de la evidencia).

## General, default detail

### Reporte general de actividad de Atlas

Del 24 al 26 de noviembre de 2026, inclusive, según la fecha de autor en `America/Mexico_City`. La selección corresponde a Fixture Author (`fixture-author@example.invalid`) y abarca cinco copias de trabajo registradas en Core, Console y Generador. La revisión de Git queda sin identificar en los datos suministrados.

La actividad registrada se concentró en la integración de Nimbo para las constancias NOM-151. Los commits describen la incorporación del proveedor al catálogo de Core, la integración de la emisión en Generador y la visualización del proveedor de la constancia al revisar la firma en Console (`aaaaaaa`, `bbbbbbb`, `ccccccc`).

Dos correcciones se centraron en recuperar el recibo existente sin volver a emitir la constancia y conservar su evidencia tras un rechazo (`eeeeeee`, `fffffff`). Generador también registró un ajuste para excluir los planes locales del repositorio (`ddddddd`).

El historial revisado contiene seis commits coincidentes. La cobertura es parcial porque el límite de recorrido dejó parte del historial de Core sin revisar.

## Daily, requested commit list

### Reporte diario de actividad de Atlas

Del 24 al 26 de noviembre de 2026, inclusive, según la fecha de autor en `America/Mexico_City`. La selección corresponde a Fixture Author (`fixture-author@example.invalid`) y abarca cinco copias de trabajo registradas en Core, Console y Generador. La revisión de Git queda sin identificar en los datos suministrados.

| Fecha | Actividades |
| --- | --- |
| 2026-11-24 | Los commits registran la incorporación de Nimbo al catálogo de Core, su integración para emitir constancias NOM-151 en Generador y la visualización del proveedor de la constancia al revisar la firma en Console. Generador también registró la exclusión de los planes locales del repositorio. |
| 2026-11-25 | No se observaron commits coincidentes en el historial revisado. |
| 2026-11-26 | Los commits describen dos correcciones de NOM-151. Core recupera el recibo existente sin volver a emitir la constancia y Generador conserva la evidencia de la constancia tras un rechazo. |

La cobertura es parcial. El límite de recorrido dejó parte del historial de Core sin revisar.

#### Commits y hashes

| Fecha | Componente | Hash | Cambio descrito |
| --- | --- | --- | --- |
| 2026-11-24 | Core | `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa` | Incorporar a Nimbo al catálogo de proveedores. |
| 2026-11-24 | Generador | `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` | Integrar la emisión de constancias NOM-151 con Nimbo. |
| 2026-11-24 | Console | `cccccccccccccccccccccccccccccccccccccccc` | Mostrar el proveedor de la constancia al revisar la firma. |
| 2026-11-24 | Generador | `dddddddddddddddddddddddddddddddddddddddd` | Excluir los planes locales del repositorio. |
| 2026-11-26 | Core | `eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee` | Recuperar el recibo existente sin volver a emitir la constancia. |
| 2026-11-26 | Generador | `ffffffffffffffffffffffffffffffffffffffff` | Conservar la evidencia de la constancia tras un rechazo. |

## General, requested commit appendix

### Reporte general de actividad de Atlas

Del 24 al 26 de noviembre de 2026, inclusive, según la fecha de autor en `America/Mexico_City`. La selección corresponde a Fixture Author (`fixture-author@example.invalid`) y abarca cinco copias de trabajo registradas en Core, Console y Generador. La revisión de Git queda sin identificar en los datos suministrados.

Los commits describen la integración de Nimbo en el flujo de constancias NOM-151, desde su incorporación al catálogo de Core y la emisión en Generador hasta la visualización del proveedor al revisar la firma en Console.

El historial también registra dos correcciones de NOM-151. Una describe la recuperación del recibo existente sin volver a emitir la constancia y la otra, la conservación de la evidencia de la constancia tras un rechazo. Generador registró además la exclusión de los planes locales del repositorio.

Se observaron seis commits coincidentes. La cobertura es parcial porque el límite de recorrido dejó parte del historial de Core sin revisar.

#### Apéndice de commits y hashes

| Fecha | Componente | Hash | Cambio descrito |
| --- | --- | --- | --- |
| 2026-11-24 | Core | `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa` | Incorporar a Nimbo al catálogo de proveedores. |
| 2026-11-24 | Generador | `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` | Integrar la emisión de constancias NOM-151 con Nimbo. |
| 2026-11-24 | Console | `cccccccccccccccccccccccccccccccccccccccc` | Mostrar el proveedor de la constancia al revisar la firma. |
| 2026-11-24 | Generador | `dddddddddddddddddddddddddddddddddddddddd` | Excluir los planes locales del repositorio. |
| 2026-11-26 | Core | `eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee` | Recuperar el recibo existente sin volver a emitir la constancia. |
| 2026-11-26 | Generador | `ffffffffffffffffffffffffffffffffffffffff` | Conservar la evidencia de la constancia tras un rechazo. |
