# ADR-0010 · Relaciones jurídicas explícitas y supletoriedad declarada

- **Estado:** Aceptado
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [03 · Modelo formal](../03-modelo-formal.md), [04 · Motores](../04-motores-de-verificacion.md), [12 · Registro normativo](../12-registro-jerarquia-rango-competencia.md)

## Contexto

Las normas del corpus no se relacionan solo por contradicción. Una ley habilita un reglamento, un reglamento desarrolla una ley, una norma general se aplica en defecto de la especial, una disposición posterior desplaza a otra y determinados códigos administrativos se corresponden con preceptos concretos.

Si estas relaciones no se declaran:

- el motor F no puede distinguir desarrollo de exceso;
- la supletoriedad se confunde con prevalencia;
- las remisiones se resuelven por texto y no por estructura;
- la auditoría sancionadora no puede comprobar qué norma rige en cada fase.

Declararlas como cadenas libres tampoco basta: se necesita un grafo tipado, validado y versionado.

## Decisión

1. Las relaciones se modelan como entidades explícitas con `tipo`, `origen`, `destino`, `nota`, `fundamento` y `estado`.
2. Tipos mínimos: `remision`, `derogacion`, `excepcion_de`, `especialidad`, `desarrollo`, `complemento`, `supletoriedad`, `habilitacion`, `modificacion`, `desplazamiento`, `aplicacion_temporal`, `correspondencia_codificacion`, `concordancia`.
3. La supletoriedad se declara con materia y fase: `supletorio(general, especial, materia, fase)`. No se presume ni se aplica a toda la relación.
4. La especialidad y la temporalidad se declaran; no se infieren por el título ni por la fecha.
5. Las relaciones no resueltas se marcan como pendientes; no se inventan.
6. El grafo se valida: destinos existentes, tipos admitidos, ausencia de ciclos inválidos y coherencia con la vigencia.
7. El motor F consume el grafo y el motor H lo usa para determinar la norma aplicable en cada fase del procedimiento.
8. Toda relación que afecte a un hallazgo se cita en su evidencia.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Relaciones implícitas por texto | No verificables ni auditables |
| Solo relaciones de jerarquía | Insuficiente para supletoriedad, especialidad y procedimiento |
| Supletoriedad global | Ignora materia y fase; produce resultados falsos |
| Inferir relaciones con IA sin validación | Convierte una propuesta en hecho jurídico |

## Consecuencias

### Positivas

- El análisis distingue desarrollo, excepción, supletoriedad y desplazamiento.
- El procedimiento puede resolverse por fases con fundamento.
- Las remisiones y correspondencias son verificables.
- La trazabilidad alcanza también a las relaciones.

### Negativas / costes

- Exige mantener y revisar el grafo.
- Una relación mal declarada contamina varios motores.
- Aumenta el coste de formalización del piloto.

## Criterios de revisión

- Si el grafo crece hasta hacer inviable su validación manual.
- Si aparecen relaciones que no encajan en los tipos previstos.
- Si la supletoriedad por fase no puede expresarse con el modelo actual.
