# ADR-0008 · Doble fecha: ordenamiento vigente y fecha de hechos

- **Estado:** Aceptado
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [03 · Modelo formal](../03-modelo-formal.md), [04 · Motores](../04-motores-de-verificacion.md), [05 · Informes](../05-informes.md)

## Contexto

Una auditoría del ordenamiento vigente y una auditoría de un expediente sancionador no responden a la misma pregunta. La primera usa la redacción vigente en una fecha de corte. La segunda debe aplicar la redacción vigente **cuando se cometieron los hechos**, que puede ser anterior y puede verse afectada por retroactividad o por el régimen sancionador más favorable.

Un único parámetro de fecha obliga a elegir entre ambas y produce resultados jurídicamente incorrectos en la otra.

## Decisión

1. El modelo recibe dos parámetros independientes:
   - `fecha_corte`: ordenamiento que se audita;
   - `fecha_hechos`: fecha de comisión.
2. `vigente(r, t)` resuelve la versión de cada disposición con `[valid_from, valid_to)`.
3. La coherencia global, la jerarquía y la cobertura usan `fecha_corte`.
4. La auditoría de infracciones, sanciones, puntos, procedimiento y conductores usa `fecha_hechos` para la versión aplicable.
5. Las reglas de aplicación temporal (retroactividad, ultractividad, régimen más favorable) no se presumen: se declaran y se validan.
6. Todo informe declara ambas fechas, el snapshot y los hashes.
7. El bundle de reproducibilidad incluye las dos fechas y las versiones resueltas.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Una sola fecha | No distingue ordenamiento y hechos |
| Solo fecha de hechos | No permite auditar el ordenamiento vigente |
| Solo fecha de corte | Ignora la versión aplicable al expediente |
| Resolver versiones fuera del modelo | Rompe la trazabilidad y la reproducibilidad |

## Consecuencias

### Positivas

- Se pueden reproducir auditorías históricas.
- La versión aplicable queda explícita y auditable.
- El informe distingue claramente ambas preguntas.

### Negativas / costes

- El esquema y el pipeline manejan dos fechas en todas las capas.
- Las formalizaciones deben cubrir versiones históricas, no solo la vigente.
- Aumenta el tamaño del corpus y de `Q`.

## Criterios de revisión

- Si la legislación aplicable exige una tercera fecha (por ejemplo, entrada en vigor de una reforma procesal).
- Si el régimen de retroactividad no puede expresarse con las reglas actuales.
- Si el coste de mantener versiones históricas resulta inasumible.
