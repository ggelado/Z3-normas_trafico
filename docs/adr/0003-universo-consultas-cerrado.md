# ADR-0003 · Universo de consultas `Q` finito y versionado

- **Estado:** Propuesto
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [03 · Modelo formal](../03-modelo-formal.md), [04 · Motores](../04-motores-de-verificacion.md), [ADR-0002](./0002-representacion-deontica.md)

## Contexto

La redundancia y la cobertura no son decidibles en general sobre lenguaje natural formalizado sin restricciones. El plan exige comparar **consecuencias jurídicas relevantes**, no solo satisfacibilidad, y advierte de que una disposición lógicamente implicada puede seguir teniendo función jurídica.

Se necesita un criterio finito, explícito y reproducible.

## Decisión

1. Definir un **universo finito de consultas `Q`** compuesto por `(situación, modalidad, acción)`.
2. Generar `Q` a partir de:
   - escenarios curatoriales del bloque;
   - combinaciones t-wise de predicados relevantes;
   - escenarios límite derivados de las guardas.
3. Versionar `Q` junto con el vocabulario.
4. Publicar `Q` en cada informe.
5. Expresar todos los resultados de redundancia y cobertura como **relativos a `Q`**.
6. Ampliar `Q` cuando se amplíe el corpus, con control de regresión.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Todas las fórmulas posibles | Explosión combinatoria e inviabilidad |
| Solo escenarios redactados a mano | Sesgo y cobertura insuficiente |
| Comparación textual | Prohibida por el plan; no demuestra nada |
| Consultas arbitrarias del usuario | No reproducible entre ejecuciones |

## Consecuencias

### Positivas

- Resultados comparables y reproducibles.
- Coste acotado y medible.
- La cobertura de `Q` se puede reportar como métrica.
- Los contraejemplos son concretos.

### Negativas / costes

- Un `Q` pobre produce falsos negativos y supuestas redundancias.
- Los resultados no son universales.
- `Q` debe mantenerse y revisarse como artefacto de primer nivel.
- La generación t-wise puede pasar por alto combinaciones relevantes.

## Criterios de revisión

- Si la evaluación de la Etapa 7 muestra falsos negativos atribuibles a `Q`.
- Si el coste de `|Q|` excede el presupuesto.
- Si aparece un bloque temático que requiere predicados no cubiertos.
