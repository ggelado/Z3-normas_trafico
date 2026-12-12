# ADR-0005 · Versionado histórico inmutable

- **Estado:** Propuesto
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [03 · Modelo formal](../03-modelo-formal.md), [06 · Rigor](../06-rigor-y-trazabilidad.md)

## Contexto

El plan exige conservar la información histórica necesaria para estudiar las sucesivas versiones de las normas, no solo el texto consolidado actual. También exige que los resultados sean reproducibles.

Una formalización validada no puede cambiar silenciosamente: eso rompería la trazabilidad y la comparación entre ejecuciones.

## Decisión

1. Cada descarga del BOE se guarda como **snapshot inmutable** con URL, fecha de consulta y hash.
2. Cada disposición tiene `version_id`, `valid_from` y `valid_to`.
3. Los cambios generan una nueva versión; nunca se sobrescribe una versión validada.
4. Las relaciones de sucesión (`sucede_a`) enlazan versiones.
5. Todo análisis recibe una **fecha de corte** y usa solo disposiciones vigentes en esa fecha.
6. Los informes declaran el snapshot, la fecha de corte y los hashes.
7. El registro de auditoría es append-only.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Solo texto consolidado actual | Impide el estudio histórico exigido |
| Sobrescribir formalizaciones | Rompe reproducibilidad y auditoría |
| Base de datos con actualizaciones in-place | Dificulta reconstruir el pasado |
| Sin fecha de corte | Resultados no reproducibles en el tiempo |

## Consecuencias

### Positivas

- Análisis histórico posible.
- Resultados reproducibles.
- Comparación entre versiones de una misma norma.
- Trazabilidad completa de cambios.

### Negativas / costes

- Mayor volumen de almacenamiento.
- Parsing de varias versiones consolidadas.
- Gestión de referencias que cambian entre versiones.
- Complejidad en la interfaz para seleccionar fecha.

## Criterios de revisión

- Si el BOE no ofrece versiones consolidadas suficientes.
- Si el coste de parsing histórico excede el valor esperado.
- Si el volumen hace inviable el almacenamiento previsto.
