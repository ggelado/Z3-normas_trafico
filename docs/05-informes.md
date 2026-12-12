# 05 · Informes y clasificación de resultados

El informe es el producto visible del sistema. Debe ser **riguroso, trazable y comprensible**, y no debe convertir un resultado formal en una conclusión jurídica.

## 1. Estructura de un hallazgo

| Campo | Contenido |
|---|---|
| `id` | Identificador estable y reproducible |
| `documento` | Norma, disposición, código ARCI o registro implicado |
| `naturaleza` | `norma`, `codificacion_administrativa` o `registro` |
| `rango` | Legal, reglamentario, autonómico, local, UE, internacional o no normativo |
| `articulo_afectado` | Identificador y referencia de la disposición |
| `version` | Versión, fecha de vigencia y snapshot |
| `fecha_corte` | Fecha del ordenamiento auditado |
| `fecha_hechos` | Fecha de comisión, cuando proceda |
| `tipo_defecto` | Motor (A–I, R, T) y subcódigo |
| `categoria` | `C1`–`C5`, `IN1`–`IN6`, `S1`–`S5`, `J1`–`J6`, `G1`–`G10`, `H1`–`H12`, `I1`–`I10`, `T1`–`T10` |
| `articulos_relacionados` | Disposiciones, normas o códigos implicados |
| `formula` | Fórmula lógica, en texto y en SMT-LIB |
| `hipotesis` | Interpretaciones asumidas, con identificador |
| `contraejemplo` | Escenario concreto, si existe |
| `explicacion` | Explicación en lenguaje natural |
| `resultado_verificacion` | `sat`, `unsat`, `unknown`, perfil, correspondencia |
| `mecanismo_prevalencia` | Jerarquía, especialidad, temporalidad o excepción, si existe |
| `incertidumbre` | Grado y causa |
| `recomendacion` | Revisión jurídica sugerida, no conclusión |
| `evidencia` | Consultas, modelos, hashes, textos y fichas |

## 2. Clasificación de resultados

| Clase | Cuándo se usa | Evidencia mínima |
|---|---|---|
| `PROBLEMA_FORMAL_DEMOSTRADO` | La contradicción o inoperancia se sigue de `F` bajo hipótesis explícitas | Prueba `unsat` + contraejemplo o core |
| `POSIBLE_PROBLEMA_JURIDICO` | El resultado sugiere una tensión que requiere calificación jurídica | Fórmula + hipótesis + explicación |
| `RELACION_LOGICA` | Implicación, equivalencia o redundancia sin defecto | Perfil o prueba de implicación |
| `NO_CONCLUYENTE` | Z3 devuelve `unknown`, el modelo es incompleto o hay hipótesis en conflicto | Consulta y motivo |
| `VERIFICADO_BAJO_HIPOTESIS` | No se detecta defecto en el universo probado | Perfil y cobertura de `Q` |

**Regla de redacción:** nunca se escribe «la norma es inválida», «el artículo es nulo» o «el reglamento contradice la ley» sin la matización «bajo la formalización e hipótesis indicadas, se detecta una posible tensión que requiere revisión jurídica».

### 2.1. Subcategorías

| Grupo | Códigos | Uso |
|---|---|---|
| Contradicciones | `C1`–`C5` | Directa, condicionada, posible, diferencia, prevalencia |
| Inoperancia | `IN1`–`IN6` | Imposibilidad, bloqueo, absorción, sin escenario, desplazamiento, consecuencia vacía |
| Resultados inesperados | `S1`–`S5` | Imposibilidad, resultado extraño, redundancia, incoherencia, revisión |
| Jerarquía y competencia | `J1`–`J6` | Lógica, conflicto aparente, jerarquía, competencia, exceso, interpretación |
| Sanciones y ARCI | `G1`–`G10` | Tipificación, conducta, condiciones, calificación, sanción, puntos, desarrollo, código, duplicidad, versión |
| Procedimiento | `H1`–`H12` | Competencia, iniciación, notificación, plazos, defensa, prescripción, resolución, recursos, ejecución |
| Conductores | `I1`–`I10` | Requisitos, vigencia, restricciones, suspensión, pérdida, puntos |
| Temporalidad | `T1`–`T10` | Versión, vigencia, derogación, remisiones, fechas |

Una misma situación puede generar varios hallazgos. No se fusionan si la evidencia y la recomendación son distintas.

## 3. Grados de incertidumbre

| Grado | Significado |
|---|---|
| `demostrado` | Resultado lógico bajo `F` y `Q` declarados |
| `condicionado` | Depende de una hipótesis interpretativa concreta |
| `probabilistico` | Proviene de una propuesta de IA no validada; nunca se presenta como verificación |
| `no_concluyente` | El motor no pudo decidir o el modelo es insuficiente |

La incertidumbre determina qué puede afirmarse y qué no.

## 4. Estructura del informe integral

```markdown
# Informe de auditoría lógica y jurídica

## 1. Resumen ejecutivo
- Corpus, fechas de corte y hechos, número de disposiciones
- Hallazgos por clase, motor y categoría
- Limitaciones principales

## 2. Metodología
- Modelo formal y vocabulario (versión)
- Universo Q y escenarios
- Axiomas de puente activados
- Registro normativo (versión)
- Herramientas y versiones

## 3. Corpus, registro y versiones
- Normas, snapshots, hashes, vigencias
- Fichas de rango, competencia y habilitación
- Versión ARCI y fecha de actualización

## 4. Hipótesis interpretativas
- Lista con identificador, descripción y estado

## 5. Contradicciones e incompatibilidades
- C1–C5, con contraejemplo y mecanismo de prevalencia

## 6. Redundancias, inoperancia y resultados inesperados
- B, C, D, E; S1–S5
- Prueba de eliminación y función jurídica

## 7. Jerarquía, competencia y supletoriedad
- F, R; J1–J6
- Reservas, habilitaciones y límites

## 8. Infracciones, sanciones y ARCI
- G1–G10
- Código, precepto, calificación, sanción, puntos, versión

## 9. Procedimiento sancionador
- H1–H12
- Fase, competencia, plazos, garantías, recursos

## 10. Conductores y autorizaciones
- I1–I10
- Requisitos, vigencia, suspensiones, puntos

## 11. Temporalidad y remisiones
- T1–T10
- Versión aplicable, referencias, fechas

## 12. Cobertura
- Métricas por bloque y lista de lagunas

## 13. Limitaciones
- Qué no se ha modelado
- Relatividad a Q y a las fechas

## 14. Anexo técnico
- Fórmulas, consultas, cores, hashes, bundle
```

## 5. Ejemplos ilustrativos (sintéticos)

> Los textos son ficticios y solo muestran el formato. No corresponden a ninguna norma real.

### 5.1. Conflicto con prevalencia identificada

```markdown
### H-0007 · Conflicto con prevalencia identificada

- **Documento:** EJEMPLO-LEY:art-4.2 (norma, rango legal)
- **Tipo:** A · Consistencia / `C5`
- **Relacionados:** EJEMPLO-REG:art-9 (rango reglamentario)
- **Hipótesis:** H-03 — «arcén» se interpreta como parte de la vía
- **Fórmula:** aplicable(art-4.2, s) ∧ aplicable(art-9, s) ∧
  deontico(O, circular_por_arcen, s) ∧ deontico(F, circular_por_arcen, s)
- **Resultado:** SAT (contraejemplo encontrado)
- **Contraejemplo:** s = {sujeto: ciclista, vía: urbana, arcén: transitable}
- **Mecanismo de prevalencia:** jerarquía (ley frente a reglamento);
  el reglamento no invoca habilitación para la restricción.
- **Explicación:** en el escenario descrito, una disposición obliga a circular
  por el arcén y otra lo prohíbe. La ley tiene rango superior, pero el
  conflicto se documenta y se remite a revisión.
- **Incertidumbre:** condicionado a H-03
- **Recomendación:** revisar la habilitación y la relación de especialidad.
- **Evidencia:** Q-0042, M-0013, ficha R-0002.
```

### 5.2. Discrepancia ARCI

```markdown
### H-0014 · Discrepancia de codificación ARCI

- **Documento:** ARCI:2026-01:12345 (codificación administrativa, no normativa)
- **Tipo:** G · Infracciones y ARCI / `G8`
- **Precepto:** EJEMPLO-LEY:art-7.1
- **Conducta codificada:** «no respetar la prioridad en una rotonda»
- **Conducta legal:** «no respetar la prioridad de paso»
- **Calificación ARCI:** grave
- **Calificación legal:** grave
- **Sanción ARCI:** 200 €
- **Sanción legal:** 200 €
- **Resultado:** discrepancia de descripción y código
- **Explicación:** la conducta codificada añade un supuesto no previsto en el
  precepto; el código no puede prevalecer sobre la norma.
- **Incertidumbre:** demostrado en el modelo, condicionado a la versión ARCI
- **Recomendación:** revisar la correspondencia del código y su versión.
```

## 6. Bundle de reproducibilidad

```
informes/<run_id>/
├── informe.md
├── informe.json
├── evidencia/
│   ├── consultas.json
│   ├── modelos.json
│   ├── cores.json
│   ├── perfiles.json
│   ├── correspondencias.json
│   └── relaciones.json
├── corpus.manifest.json
├── registro.manifest.json
├── arci.manifest.json
├── vocabulario.manifest.json
└── entorno.json
```

`run_id` se deriva del hash de las entradas, no de la fecha de ejecución. El bundle incluye ambas fechas y la versión de la ARCI.

## 7. Formatos

| Formato | Uso |
|---|---|
| JSON | Consumo por la interfaz y validación automática |
| Markdown | Lectura humana y control de versiones |
| HTML | Difusión (Fase VI, opcional) |
| PDF | Entrega formal (Fase VI, opcional) |

El JSON es la fuente canónica; Markdown y HTML se generan a partir de él.

## 8. Validación del informe

Antes de publicar:

1. Todo hallazgo tiene al menos una evidencia enlazada.
2. Toda fórmula referencia una disposición existente y validada.
3. Toda hipótesis citada existe en el registro.
4. Ninguna conclusión usa lenguaje de invalidez.
5. Los hashes del bundle coinciden con las entradas declaradas.
6. Las limitaciones, el universo `Q` y las dos fechas están presentes.
7. La ARCI se identifica como codificación, no como norma.
8. Toda alerta de jerarquía o competencia indica fundamento y fuente.
9. Toda discrepancia sancionadora indica versión y fecha de hechos.
10. Los mecanismos de prevalencia se describen sin declarar nulidad.

Un informe que no supera estas comprobaciones no se considera entregable.
