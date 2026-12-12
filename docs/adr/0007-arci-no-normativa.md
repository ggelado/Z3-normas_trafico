# ADR-0007 · La ARCI es codificación administrativa, no norma

- **Estado:** Aceptado
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [03 · Modelo formal](../03-modelo-formal.md), [04 · Motores](../04-motores-de-verificacion.md), [12 · Registro normativo](../12-registro-jerarquia-rango-competencia.md)

## Contexto

El corpus incorpora el fichero ARCI, una codificación administrativa de infracciones. Su formato se parece al de una norma y su uso cotidiano puede llevar a tratarla como si tipificara o sancionara por sí misma. Sin embargo, no tiene rango normativo ni puede fundamentar una sanción de forma autónoma.

Si la ARCI se modelara como disposición:

- se le atribuiría un rango que no tiene;
- podría aparecer como fuente de una obligación o prohibición;
- el análisis de jerarquía produciría resultados falsos;
- un código administrativo podría «prevalecer» sobre la ley en el modelo.

## Decisión

1. La ARCI se representa como entidad `Infraccion` con `naturaleza: codificacion_administrativa`.
2. Nunca se le asigna `rango`; el esquema de norma no la admite.
3. Cada código ARCI se vincula a un precepto legal y, si existe, a su desarrollo reglamentario.
4. La conducta codificada se formaliza con el mismo AST que un supuesto, pero se compara con el precepto, no se usa como fuente.
5. El motor G audita la correspondencia: tipificación, conducta, condiciones, calificación, sanción, puntos, desarrollo, código, duplicidad y versión.
6. Toda discrepancia se reporta como **discrepancia de codificación**, no como conflicto normativo.
7. La ARCI no participa en el grafo de jerarquía ni en las relaciones de prevalencia.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Tratar la ARCI como disposición reglamentaria | Le atribuye rango inexistente |
| Ignorarla y auditar solo normas | Pierde el contraste administrativo, que es parte del objetivo |
| Usarla como fuente de tipificación | Sustituye la ley por un catálogo |
| Modelarla como anexo de una norma | Confunde naturaleza y ubicación documental |

## Consecuencias

### Positivas

- Se evita atribuir rango a un documento administrativo.
- El contraste ARCI–norma se vuelve un resultado propio y trazable.
- La jerarquía y la prevalencia quedan limpias de ruido administrativo.

### Negativas / costes

- Hay que mantener la correspondencia código–precepto y su versión.
- Una ARCI desactualizada produce discrepancias que deben atribuirse a la versión, no a la norma.
- El esquema de infracción es adicional al de disposición.

## Criterios de revisión

- Si aparece una disposición con rango que regule la propia ARCI.
- Si el formato de la ARCI cambia y exige un modelo distinto.
- Si el motor G no puede distinguir discrepancia de codificación y conflicto normativo.
