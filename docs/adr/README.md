# Decisiones de arquitectura (ADR)

Registro de decisiones estructurales del proyecto. Cada ADR explica el contexto, la decisión, las alternativas y sus consecuencias.

## Índice

| ADR | Decisión | Estado |
|---|---|---|
| [0001](./0001-stack-python-z3.md) | Python + Z3 como núcleo; Prolog y Lean diferidos | Propuesto |
| [0002](./0002-representacion-deontica.md) | Representación deóntica híbrida con reglas reificadas | Propuesto |
| [0003](./0003-universo-consultas-cerrado.md) | Universo de consultas `Q` finito y versionado | Propuesto |
| [0004](./0004-ia-asistida-validacion-humana.md) | IA asistida con validación humana obligatoria | Propuesto |
| [0005](./0005-versionado-historico.md) | Versionado histórico inmutable del corpus y las formalizaciones | Propuesto |
| [0006](./0006-analisis-global.md) | Análisis global incremental, sin comparación por parejas | Propuesto |
| [0007](./0007-arci-no-normativa.md) | La ARCI es codificación administrativa, no norma | Aceptado |
| [0008](./0008-doble-fecha.md) | Doble fecha: ordenamiento vigente y fecha de hechos | Aceptado |
| [0009](./0009-jerarquia-desde-el-inicio.md) | Jerarquía desde el inicio con resolución controlada | Aceptado |
| [0010](./0010-relaciones-juridicas-explicitas.md) | Relaciones jurídicas explícitas y supletoriedad declarada | Aceptado |

## Cuándo crear un ADR

- Cambio de stack o de dependencia principal.
- Cambio del esquema de disposición o del vocabulario.
- Cambio de semántica de un motor.
- Cambio en el modelo de versionado o de validación.
- Cualquier decisión que afecte a la reproducibilidad.

## Plantilla

```markdown
# ADR-XXXX · Título

- **Estado:** Propuesto | Aceptado | Rechazado | Sustituido por ADR-YYYY
- **Fecha:** YYYY-MM-DD
- **Decisores:** ...
- **Relacionados:** ...

## Contexto
## Decisión
## Alternativas consideradas
## Consecuencias
### Positivas
### Negativas / costes
## Criterios de revisión
```
