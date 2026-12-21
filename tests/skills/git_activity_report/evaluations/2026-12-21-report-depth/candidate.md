<!-- EXEC-02 -->

# Reporte general de actividad de Atlas

**Del 24 al 26 de noviembre de 2026**
Actividad de Fixture Author en Core, Console y Generador, según la fecha de autor registrada en Git y la hora de Ciudad de México.

El trabajo del periodo se concentró en incorporar a Nimbo como proveedor para la emisión de constancias NOM-151 y en mostrar quién emitió cada constancia durante la revisión de firma. También se ajustó el proceso para recuperar recibos existentes sin repetir la emisión y conservar la evidencia de las constancias en caso de rechazo.

## Integración de Nimbo y revisión de firma

Core incorporó a Nimbo al catálogo de proveedores de certificación y Generador integró la emisión de constancias NOM-151 con este proveedor. En Console, la pantalla de revisión de firma ahora muestra qué proveedor emitió la constancia.

## Recuperación de recibos y conservación de evidencia

Cuando ya existe un recibo, Core permite recuperarlo sin volver a emitir la constancia. Por su parte, Generador conserva la evidencia asociada a la constancia incluso después de un rechazo.

## Mantenimiento del repositorio

En Generador se excluyeron los planes locales del control de versiones.

**Cobertura parcial.** La revisión del historial local de Core alcanzó el límite de recorrido, por lo que podrían faltar actividades de ese componente.

---

<!-- EXEC-01 -->

# Reporte diario de actividad de Atlas

Del 24 al 26 de noviembre de 2026. Incluye la actividad de Fixture Author registrada en el historial local de Core, Console y Generador, según la fecha de autor en la zona horaria de Ciudad de México.

| Fecha | Actividades |
| --- | --- |
| 2026-11-24 | Se incorporó Nimbo al catálogo de proveedores de certificación de Core y se integró en Generador para emitir constancias NOM-151. En Console, la pantalla de revisión de firma ahora muestra qué proveedor emitió la constancia.<br>Se excluyeron los planes locales del repositorio de Generador. |
| 2026-11-25 | No se observó actividad coincidente en el historial revisado. |
| 2026-11-26 | Se corrigió la recuperación de recibos de constancias NOM-151 en Core. Cuando ya existe un recibo, se recupera sin volver a emitirlo. En Generador, se ajustó el manejo de rechazos para conservar la evidencia de la constancia tras un rechazo. |

**Cobertura parcial.** La revisión de Core alcanzó el límite de recorrido del historial, por lo que podría faltar actividad de ese proyecto.
