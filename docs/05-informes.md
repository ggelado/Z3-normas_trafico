# 05 · Informes y clasificación de resultados

El informe es el producto visible del sistema. Debe ser **riguroso, trazable y comprensible**, y no debe convertir un resultado formal en una conclusión jurídica.

## 1. Estructura de un hallazgo

Cada hallazgo contiene los campos del plan fundacional:

| Campo | Contenido |
|---|---|
| `id` | Identificador del hallazgo, estable y reproducible |
| `articulo_afectado` | Identificador y referencia de la disposición |
| `norma` | Norma de procedencia y rango |
| `tipo_defecto` | Categoría del motor (A–F) y subcódigo |
| `articulos_relacionados` | Disposiciones implicadas |
| `formula` | Fórmula lógica utilizada, en texto y en SMT-LIB |
| `hipotesis` | Interpretaciones asumidas, con identificador |
| `contraejemplo` | Escenario concreto, si existe |
| `explicacion` | Explicación en lenguaje natural, sin jerga innecesaria |
| `resultado_verificacion` | `sat`, `unsat`, `unknown`, perfil, etc. |
| `incertidumbre` | Grado y causa |
| `recomendacion` | Revisión jurídica sugerida, no conclusión |
| `evidencia` | Enlaces a consultas, modelos, hashes y textos |

## 2. Clasificación de resultados

| Clase | Cuándo se usa | Evidencia mínima |
|---|---|---|
| `PROBLEMA_FORMAL_DEMOSTRADO` | La contradicción o inoperancia se sigue de `F` bajo hipótesis explícitas | Prueba `unsat` + contraejemplo o core |
| `POSIBLE_PROBLEMA_JURIDICO` | El resultado formal sugiere una tensión que requiere calificación jurídica | Fórmula + hipótesis + explicación |
| `RELACION_LOGICA` | Implicación, equivalencia o redundancia sin defecto | Perfil o prueba de implicación |
| `NO_CONCLUYENTE` | Z3 devuelve `unknown`, el modelo es incompleto o hay hipótesis en conflicto | Consulta y motivo |
| `VERIFICADO_BAJO_HIPOTESIS` | No se detecta defecto en el universo probado | Perfil y cobertura de `Q` |

**Regla de redacción:** nunca se escribe «la norma es inválida», «el artículo es nulo» o «el reglamento contradice la ley» sin la matización «bajo la formalización e hipótesis indicadas, se detecta una posible tensión que requiere revisión jurídica».

## 3. Grados de incertidumbre

| Grado | Significado |
|---|---|
| `demostrado` | Resultado lógico bajo `F` y `Q` declarados |
| `condicionado` | Depende de una hipótesis interpretativa concreta |
| `probabilistico` | Proviene de una propuesta de IA no validada; nunca se presenta como verificación |
| `no_concluyente` | El motor no pudo decidir o el modelo es insuficiente |

La incertidumbre no es un adorno: determina qué puede afirmarse y qué no.

## 4. Estructura del informe

```markdown
# Informe de auditoría lógica

## 1. Resumen ejecutivo
- Corpus, fecha de corte, número de disposiciones
- Hallazgos por clase y por motor
- Limitaciones principales

## 2. Metodología
- Modelo formal y vocabulario (versión)
- Universo Q y escenarios
- Axiomas de puente activados
- Herramientas y versiones

## 3. Corpus y versiones
- Normas, snapshots, hashes, fechas de vigencia

## 4. Hipótesis interpretativas
- Lista con identificador, descripción y estado de validación

## 5. Hallazgos
- Agrupados por motor y severidad
- Cada uno con la estructura de §1

## 6. Contraejemplos
- Escenarios reconstruibles

## 7. Relaciones lógicas
- Grafo y tablas de implicaciones, equivalencias y redundancias

## 8. Cobertura
- Métricas por bloque y lista de lagunas

## 9. Limitaciones
- Qué no se ha modelado
- Qué resultados son relativos a Q

## 10. Anexo técnico
- Fórmulas, consultas, cores, hashes, bundle
```

## 5. Ejemplo ilustrativo (sintético)

> Los textos siguientes son ficticios y solo muestran el formato. No corresponden a ninguna norma real.

```markdown
### H-0007 · Posible conflicto no resuelto

- **Artículo afectado:** EJEMPLO-LEY:art-4.2
- **Norma:** Ley ficticia de ejemplo (rango legal)
- **Tipo:** A · Consistencia / conflicto_no_resuelto
- **Relacionados:** EJEMPLO-LEY:art-4.1, EJEMPLO-REG:art-9
- **Hipótesis:** H-03 — «arcén» se interpreta como parte de la vía
- **Fórmula:** aplicable(art-4.2, s) ∧ aplicable(art-9, s) ∧
  deontico(O, circular_por_arcen, s) ∧ deontico(F, circular_por_arcen, s)
- **Resultado:** SAT (contraejemplo encontrado)
- **Contraejemplo:** s = {sujeto: ciclista, vía: urbana, arcén: transitable}
- **Explicación:** en el escenario descrito, una disposición obliga a circular
  por el arcén y otra lo prohíbe; no consta prevalencia declarada.
- **Incertidumbre:** condicionado a H-03
- **Recomendación:** revisar la delimitación del ámbito y la relación de
  especialidad entre ambas disposiciones.
- **Evidencia:** consulta Q-0042, modelo M-0013, hashes en anexo.
```

## 6. Bundle de reproducibilidad

Toda ejecución genera:

```
informes/<run_id>/
├── informe.md
├── informe.json
├── evidencia/
│   ├── consultas.json
│   ├── modelos.json
│   ├── cores.json
│   └── perfiles.json
├── corpus.manifest.json
├── vocabulario.manifest.json
└── entorno.json
```

`run_id` se deriva del hash de las entradas, no de la fecha de ejecución.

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
6. Las limitaciones y el universo `Q` están presentes.

Un informe que no supera estas comprobaciones no se considera entregable.
