# ADR-0009 · Jerarquía desde el inicio con resolución controlada

- **Estado:** Aceptado
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [10 · Objetivo principal](../10-objetivo-principal-y-prioridades.md), [12 · Registro normativo](../12-registro-jerarquia-rango-competencia.md), [13 · Jerarquía normativa](../13-jerarquia-normativa-espanola.md)

## Contexto

La jerarquía normativa es una dimensión central del ordenamiento, pero también una fuente de dos errores opuestos:

1. ignorarla hasta fases tardías, lo que produce hallazgos ciegos al rango, la competencia y la habilitación;
2. usarla como filtro automático, que descarta contradicciones reales y se convierte en una declaración implícita de validez.

El proyecto necesita un punto intermedio: modelar la jerarquía desde la primera fase y usarla para clasificar y explicar, nunca para borrar hallazgos ni declarar invalidez.

## Decisión

1. Rango, naturaleza, competencia, reservas y habilitaciones se modelan desde la Etapa 1 y se registran en el Módulo R.
2. El motor A detecta la incompatibilidad sin descartarla. Si existe un mecanismo de prevalencia, la clasifica como `C5` y conserva la evidencia.
3. El motor F analiza desarrollo, habilitación, especialidad, supletoriedad y exceso reglamentario.
4. El Módulo R distingue seis alertas:
   - `J1` contradicción lógica;
   - `J2` conflicto normativo aparente;
   - `J3` posible infracción de jerarquía;
   - `J4` posible invasión de competencias;
   - `J5` posible exceso de potestad reglamentaria;
   - `J6` conflicto que exige interpretación jurídica.
5. Ninguna alerta declara nulidad.
6. La prevalencia se registra como `mecanismo_prevalencia` con fundamento y se explica en el informe.
7. No se presupone superioridad de la ley orgánica sobre la ordinaria ni de la norma estatal sobre la autonómica: se atiende a la reserva y a la competencia.
8. La ARCI no participa en la jerarquía.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Posponer la jerarquía a una fase final | Produce hallazgos ciegos al rango y la competencia |
| Aplicar jerarquía como filtro automático | Oculta incompatibilidades y equivale a declarar invalidez |
| Modelar solo relaciones ley–reglamento | Ignora competencia, reservas y normativa autonómica y europea |
| Usar la jerarquía como conclusión jurídica | Sustituye al jurista |

## Consecuencias

### Positivas

- El análisis nace consciente del rango y la competencia.
- Las incompatibilidades se conservan y se explican.
- El informe puede mostrar qué ocurriría con y sin prevalencia.
- Se evita la declaración automática de invalidez.

### Negativas / costes

- El registro exige fichas completas y fundamentadas.
- La clasificación jurídica es más costosa que una simple comparación de rangos.
- Un registro incompleto limita las alertas `J1`–`J6`.

## Criterios de revisión

- Si el registro no puede mantener actualizadas las fichas.
- Si la distinción `C5` y `J1`–`J6` resulta ambigua en la práctica.
- Si aparece una relación de prevalencia que el modelo no pueda expresar.
