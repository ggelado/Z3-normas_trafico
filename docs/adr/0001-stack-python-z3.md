# ADR-0001 · Python + Z3 como núcleo; Prolog y Lean diferidos

- **Estado:** Propuesto (se confirma en la Etapa 1)
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [01 · Arquitectura](../01-arquitectura.md), [ADR-0006](./0006-analisis-global.md)

## Contexto

El sistema necesita:

- comprobar satisfacibilidad de un conjunto de reglas con consecuencias deónticas;
- buscar contraejemplos concretos;
- extraer cores insatisfacibles y subconjuntos maximales consistentes;
- ejecutar muchas consultas incrementales sobre la misma base;
- medir contribución de cada disposición.

El plan exige además que Prolog y Lean **no** sean requisitos iniciales.

## Decisión

1. **Python ≥ 3.12** como lenguaje principal.
2. **`z3-solver`** como motor de verificación.
3. **Prolog** se valorará en la Etapa 9 para razonamiento basado en reglas y excepciones.
4. **Lean** se valorará en la Etapa 9 para demostraciones de propiedades generales del modelo.
5. La capa formal se aísla tras una interfaz para no acoplar los motores a Z3.

## Alternativas consideradas

| Alternativa | Motivo de descarte inicial |
|---|---|
| Prolog como motor principal | Excelente para reglas, pero sin SMT, optimización ni cores comparables |
| Lean como motor principal | Potente para demostración, coste de modelado y curva de aprendizaje altos |
| Motor propio | Riesgo y esfuerzo desproporcionados |
| Solo LLM | No garantiza demostración ni reproducibilidad |
| ASP / clingo | Buena opción para reglas, pero el plan prioriza Z3 y sus cores |

## Consecuencias

### Positivas

- Z3 cubre SAT/SMT, incrementales, cores, modelos y optimización.
- Python acelera el prototipado y la integración con parsers y UI.
- La interfaz formal permite sustituir o complementar el motor.

### Negativas / costes

- Los cuantificadores pueden degradar el rendimiento o producir `unknown`.
- La semántica deóntica debe codificarse con disciplina (ver ADR-0002).
- No hay demostraciones interactivas tipo Lean.

## Criterios de revisión

- Si el piloto no puede codificar sus reglas sin cuantificadores problemáticos.
- Si los cores no son utilizables para diagnosticar.
- Si la Etapa 9 demuestra que Prolog o Lean aportan valor neto.
