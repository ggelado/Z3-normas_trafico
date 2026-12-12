# ADR-0004 · IA asistida con validación humana obligatoria

- **Estado:** Propuesto
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [01 · Arquitectura](../01-arquitectura.md), [06 · Rigor](../06-rigor-y-trazabilidad.md), [09 · Instrucciones](../09-instrucciones-agente.md)

## Contexto

La IA puede acelerar la extracción de disposiciones, la identificación de sujetos y condiciones, la propuesta de predicados y la detección de referencias. También puede inventar contenido, confundir matices o producir formalizaciones plausibles pero incorrectas.

El plan exige que toda formalización conserve su vínculo con el texto y esté sujeta a validación humana.

## Decisión

1. La IA actúa como **proveedor de propuestas**, nunca como fuente de verdad.
2. Sus salidas se almacenan en `formalizaciones/propuestas/` con:
   - identificador del proveedor y modelo;
   - hash del prompt;
   - salida cruda;
   - fecha;
   - disposición de origen.
3. Ninguna propuesta se incorpora directamente a `formalizaciones/disposiciones/`.
4. El paso a `revisada` y `validada` requiere revisor humano identificado.
5. Los resultados que dependan de una propuesta no validada se clasifican como `probabilistico` o `no_concluyente`, nunca como demostrados.
6. El sistema debe funcionar sin proveedor de IA usando formalizaciones ya validadas.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| IA como formalizadora automática | Viola el requisito de validación y la separación de niveles |
| Sin IA | Más lento y no aprovecha la capacidad de extracción |
| IA solo para texto, no para fórmulas | Pierde valor en la propuesta de predicados |
| Validación humana opcional | Incompatible con el rigor exigido |

## Consecuencias

### Positivas

- Acelera el trabajo sin comprometer la trazabilidad.
- Las propuestas son auditables y reproducibles.
- Se puede comparar el rendimiento de distintos proveedores.
- El sistema no queda acoplado a un proveedor.

### Negativas / costes

- Cuello de botella en la revisión jurídica.
- Coste de almacenar prompts y salidas.
- Necesidad de gestionar versiones de modelos.
- Riesgo de sesgo hacia la propuesta inicial del modelo.

## Criterios de revisión

- Si la revisión humana no puede absorber el volumen.
- Si se adopta un proveedor con requisitos de privacidad específicos.
- Si la evaluación muestra que la asistencia introduce más errores que ahorro.
