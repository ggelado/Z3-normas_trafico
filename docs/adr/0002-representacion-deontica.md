# ADR-0002 · Representación deóntica híbrida con reglas reificadas

- **Estado:** Propuesto (se valida con el prototipo de la Etapa 1)
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [03 · Modelo formal](../03-modelo-formal.md), [ADR-0003](./0003-universo-consultas-cerrado.md)

## Contexto

El plan prohíbe reducir toda la legislación a proposiciones booleanas y exige distinguir obligación, prohibición, permiso, derecho, facultad, exención, sanción y competencia. También exige modelar excepciones y reglas de prevalencia.

Una codificación ingenua como `obligatorio(a) = a` o `permitido(a) = ¬prohibido(a)` pierde matices y produce resultados engañosos.

## Decisión

1. **Reificar la regla:** cada disposición se traduce a una guarda (`supuesto ∧ ¬excepciones`) y a una consecuencia modal.
2. **Reificar la situación:** las consecuencias se indexan por situación `s`.
3. **Predicado único `deontico(Modalidad, Accion, Situacion)`** con modalidades de primera clase (`O`, `F`, `P`, `D`, `FAC`, `EXE`, `SANC`, `COMP`).
4. **Axiomas de puente explícitos y versionados** para conectar modalidades. No se activan por defecto.
5. **Derrotabilidad explícita:** las excepciones y prevalencias desplazan reglas; no se codifican como conjunción de literales.
6. **Sanción separada:** se vincula a la infracción mediante regla propia.
7. **Dos modos de evaluación:** escenarios finitos (piloto) y simbólico (propiedades generales).

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Lógica deóntica estándar pura (SDL) | No representa bien excepciones ni conflictos no resueltos |
| Booleanización completa | Prohibida por el plan; pierde modalidades y contexto |
| Lógica de input/output | Atractiva, pero requiere implementación propia y no encaja directamente en Z3 |
| ASL / ASP | Buena para derrotabilidad, pero fuera del stack inicial |

## Consecuencias

### Positivas

- Las modalidades se preservan y se reportan.
- Las excepciones y prevalencias son explícitas y auditables.
- La reificación permite comparar consecuencias entre reglas y generar contraejemplos legibles.
- El modelo es extensible a nuevas modalidades.

### Negativas / costes

- Más axiomas que una codificación booleana.
- Riesgo de inconsistencia entre axiomas de puente si no se revisan.
- La semántica de `D`, `FAC` y `EXE` exige decisiones jurídicas finas.
- El modo simbólico puede ser indecidible en la práctica.

## Criterios de revisión

- Si el prototipo no distingue correctamente los casos de prueba de cada modalidad.
- Si los axiomas de puente generan contradicciones no deseadas.
- Si la reificación impide expresar alguna norma del piloto.
