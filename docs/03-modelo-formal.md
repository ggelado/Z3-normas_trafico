# 03 · Modelo de representación formal

Este documento define cómo se describen las disposiciones, las infracciones y sus relaciones, y cómo se traducen a Z3. Es la pieza central del proyecto: sin un modelo estable, los motores no son comparables ni auditables.

## 1. Requisitos del modelo

1. Conservar el vínculo con el texto original y su versión.
2. Distinguir supuesto, consecuencia, modalidad, excepción y relación.
3. Soportar varias modalidades deónticas sin reducirlas a booleanos.
4. Representar infracciones, sanciones, puntos y códigos ARCI sin confundirlos con normas.
5. Modelar jerarquía, desarrollo, habilitación, supletoriedad, especialidad y temporalidad desde el inicio.
6. Ser legible y editable por humanos (YAML) y validable por máquina (JSON Schema).
7. Traducirse a Z3 de forma determinista y explicable.
8. Registrar hipótesis, estado de revisión y dos fechas de análisis.

## 2. Identificadores

Formato para disposiciones:

```
<norma>:<unidad>[@<version>]
```

Ejemplos:

```
ES-RDL-6-2015:art-13
ES-RDL-6-2015:art-13.1
ES-RDL-6-2015:da-3
ES-RD-1428-2003:art-56.2
ES-RD-1428-2003:art-56.2@2022-03-10
```

Formato para infracciones:

```
ARCI:<version>:<codigo>
```

Reglas:

- El identificador sin `@version` designa la disposición; la versión se resuelve por fecha.
- El identificador con versión es inmutable.
- Los identificadores no cambian por reformas; cambia la versión.
- Las unidades derogadas conservan identificador y marcan `valid_to`.

## 3. Esquema de disposición

| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| `id` | string | sí | Identificador estable |
| `norma` | objeto | sí | `{id, titulo, rango, boe_ref}` |
| `naturaleza` | enum | sí | `norma` (las disposiciones siempre son norma) |
| `unidad` | enum | sí | `articulo`, `apartado`, `letra`, `da`, `dt`, `dd`, `df`, `anexo` |
| `texto_original` | string | sí | Transcripción literal |
| `version` | objeto | sí | Fechas, vigencia y modificaciones |
| `sujeto` | lista | sí | Destinatarios y roles |
| `supuesto` | objeto | sí | Condición de activación |
| `condiciones` | lista | no | Requisitos adicionales |
| `consecuencia` | objeto | sí | Acción, estado o efecto jurídico |
| `modalidad` | enum | sí | Ver §4 |
| `excepciones` | lista | no | Condiciones que derrotan la regla |
| `relaciones` | lista | no | Desarrollo, supletoriedad, especialidad, etc. |
| `habilitacion` | objeto | no | Norma y materia que habilitan |
| `hipotesis` | lista | sí (puede vacía) | Interpretaciones asumidas |
| `estado_revision` | enum | sí | `borrador`, `propuesta_ia`, `revisada`, `validada`, `obsoleta` |
| `trazabilidad` | objeto | sí | Fuente, URL, fecha, hash, fragmento |

### 3.1. `version`

```yaml
version:
  version_id: "2022-03-10"
  publicacion: "2022-03-09"
  entrada_vigor: "2022-03-10"
  modificacion: "2022-03-09"
  derogacion: null
  valid_from: "2022-03-10"
  valid_to: null
  modificada_por: []
```

- `publicacion`: fecha de publicación oficial.
- `entrada_vigor`: fecha jurídica de entrada en vigor.
- `modificacion`: última modificación de la redacción.
- `derogacion`: fecha de derogación, si existe.
- `valid_from` / `valid_to`: intervalo que usa el modelo. `valid_to` es exclusivo.
- `modificada_por`: referencias a disposiciones modificativas.

La `vacatio legis` se representa con `publicacion < entrada_vigor`. El modelo no la presume: la toma de la fuente.

### 3.2. `supuesto`

No es una cadena libre: es un AST de predicados.

```yaml
supuesto:
  descripcion: "Conductor que circula por una vía urbana"
  formula:
    and:
      - pred: Conductor
        args: [x]
      - pred: CirculaPor
        args: [x, v]
      - pred: ViaUrbana
        args: [v]
```

### 3.3. `consecuencia`

```yaml
consecuencia:
  descripcion: "No superar el límite de velocidad de la vía"
  accion: "respetar_limite_velocidad"
  formula:
    pred: LimiteVelocidad
    args: [v, 50]
```

La consecuencia puede ser una acción (`accion`) o un estado (`formula`). Los motores comparan consecuencias mediante el vocabulario, no mediante el texto.

### 3.4. `excepciones`

Una excepción es una condición que **derrota** la regla, no una simple negación del supuesto:

```yaml
excepciones:
  - id: exc-vehiculos-emergencia
    descripcion: "Vehículos de emergencia en servicio urgente"
    formula:
      pred: VehiculoEmergencia
      args: [x]
    fuente: "art. X"
```

Distinción:

- **Condición negativa del supuesto:** la regla no se activa.
- **Excepción:** la regla se activaría, pero otra disposición o circunstancia la desplaza.

Ambas se traducen a guardas, pero se registran de forma distinta porque el informe debe explicar por qué.

### 3.5. `relaciones`

| Tipo | Significado |
|---|---|
| `remision` | La disposición se remite a otra |
| `derogacion` | Una disposición deroga a otra |
| `excepcion_de` | La disposición exceptúa la aplicación de otra |
| `especialidad` | Relación de especialidad declarada |
| `desarrollo` | Un reglamento desarrolla una ley |
| `complemento` | La disposición complementa el contenido de otra |
| `supletoriedad` | Una norma se aplica en defecto de la especial |
| `habilitacion` | Una norma habilita a otra |
| `modificacion` | Una disposición modifica a otra |
| `desplazamiento` | Una disposición posterior desplaza la aplicación de otra |
| `aplicacion_temporal` | Regla de aplicación en el tiempo |
| `correspondencia_codificacion` | Un código ARCI se corresponde con un precepto |
| `concordancia` | Relación interpretativa relevante, sin efecto formal |

Cada relación incluye `destino`, `nota` y, cuando proceda, `fundamento` y `version`. Las no resueltas se marcan y no se inventan.

## 4. Modalidades deónticas

| Modalidad | Lectura informal | Tratamiento formal (`deontico/3`) |
|---|---|---|
| `obligacion` | «debe hacerse A» | `deontico(O, A, S)` |
| `prohibicion` | «no debe hacerse A» | `deontico(F, A, S)` |
| `permiso` | «puede hacerse A» | `deontico(P, A, S)` |
| `derecho` | «tiene derecho a A» | `deontico(D, A, S)` |
| `facultad` | «está facultado para A» | `deontico(FAC, A, S)` |
| `exencion` | «no le alcanza una obligación» | `deontico(EXE, A, S)` |
| `sancion` | «A conlleva la sanción B» | `deontico(SANC, B, S)` |
| `competencia` | «el órgano X puede decidir sobre A» | `deontico(COMP, A, S)` |
| `ninguna` | disposición no deóntica | sin consecuencia modal |

Donde `S` es una situación reificada y `A` una acción o estado del vocabulario.

### 4.1. Por qué no se reduce todo a booleanos

- La modalidad es un **símbolo de primera clase**, no un comentario.
- `permiso` no se define automáticamente como «ausencia de prohibición».
- `derecho`, `facultad`, `exención`, `sanción` y `competencia` tienen semántica propia.
- Las excepciones y prevalencias se modelan como **derrotabilidad**.
- La sanción se vincula a la infracción mediante una regla explícita.

### 4.2. Axiomas de puente

Son fórmulas opcionales que conectan modalidades. Se guardan en el vocabulario, con identificador, justificación y estado de validación:

```text
B1: deontico(F, A, S) -> not deontico(P, A, S)
B2: deontico(O, A, S) -> deontico(P, A, S)
B3: deontico(EXE, A, S) -> not deontico(O, A, S)
B4: deontico(SANC, B, S) ∧ infraccion(A, S) -> deontico(O, B, S)
```

Ningún axioma de puente se activa por defecto sin revisión jurídica. Los informes indican qué axiomas se usaron.

## 5. Vocabulario controlado

El vocabulario es un artefacto versionado con:

- **Sorts:** `Sujeto`, `Vehiculo`, `Via`, `Situacion`, `Accion`, `Norma`, `Organo`, `Expediente`, `Autorizacion`.
- **Predicados:** nombre, aridad, tipos, definición, fuente, estado.
- **Acciones:** catálogo de acciones jurídicamente relevantes.
- **Constantes:** valores enumerados (tipos de vía, clases de permiso, fases del procedimiento).
- **Axiomas de dominio:** restricciones del mundo modelado.
- **Axiomas de puente:** ver §4.2.
- **Relaciones jurídicas:** desarrollo, supletoriedad, especialidad, temporalidad.

Reglas:

1. Un predicado nuevo requiere definición y revisión.
2. No se usan predicados ad hoc dentro de una fórmula.
3. Los predicados no se reutilizan con significados distintos.
4. El vocabulario tiene versión semántica; los cambios incompatibles suben de major.

## 6. Modelo de infracción y ARCI

La ARCI **no es una disposición**. Se representa como un registro de codificación administrativa vinculado a preceptos.

### 6.1. Registro de infracción

| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| `id` | string | sí | `ARCI:<version>:<codigo>` |
| `naturaleza` | enum | sí | Siempre `codificacion_administrativa` |
| `codigo_arci` | string | sí | Código administrativo |
| `version_arci` | string | sí | Versión del fichero |
| `fecha_actualizacion` | date | sí | Fecha de la versión |
| `conducta` | objeto | sí | Descripción y fórmula de la conducta |
| `precepto_legal` | string | sí | Disposición legal que tipifica |
| `precepto_reglamentario` | string/null | no | Desarrollo, si existe |
| `calificacion` | enum | sí | `leve`, `grave`, `muy_grave` |
| `sancion` | objeto | sí | Tipo, cuantía y precepto |
| `perdida_puntos` | integer/null | no | Puntos detraídos |
| `fundamento_puntos` | string/null | no | Precepto que los prevé |
| `correspondencia` | objeto | sí | Resultado de G1–G10 |
| `estado` | enum | sí | `valida`, `discrepancia`, `sin_precepto`, `revisar` |
| `trazabilidad` | objeto | sí | Fuente, versión, fecha, hash |

### 6.2. Correspondencia

```text
G1  tipificacion_legal(c)
G2  conducta_corresponde(c, precepto)
G3  condiciones_corresponden(c, precepto, s)
G4  calificacion_corresponde(c, precepto)
G5  sancion_prevista(c, sancion)
G6  puntos_fundados(c, puntos)
G7  desarrollo_valido(precepto_reglamentario, precepto_legal)
G8  codigo_corresponde(c, precepto)
G9  not duplicado(c, otro)
G10 version_corresponde(c, fecha_hechos)
```

La conducta se formaliza con el mismo AST que un supuesto. La sanción y los puntos se comparan con el precepto, no con la descripción administrativa.

### 6.3. Reglas de la ARCI

1. No tiene rango legal ni reglamentario.
2. No modifica ni sustituye una norma.
3. No prevalece sobre el texto legal o reglamentario.
4. Cada código debe remitir a una disposición vigente.
5. La descripción administrativa no es fundamentación jurídica.
6. Toda discrepancia se reporta con código, precepto y versión.

## 7. Traducción a Z3

### 7.1. Estructura general

Para cada disposición `r`:

```text
guard_r(vars)  := supuesto_r(vars) ∧ ¬excepcion_r(vars)
aplicable(r, s) ↔ guard_r(vars_de(s))
aplicable(r, s) → deontico(modalidad_r, accion_r, s)
```

La base formal es la conjunción de:

1. reglas traducidas;
2. axiomas de dominio;
3. axiomas de puente declarados;
4. restricciones de jerarquía, supletoriedad y temporalidad;
5. hechos del escenario o del universo `Q`.

### 7.2. Reificación de situaciones

Una situación `s` representa un supuesto concreto o simbólico. Permite comparar consecuencias entre reglas, construir contraejemplos y separar «qué regla» de «qué consecuencia».

### 7.3. Modo escenarios (piloto)

El piloto usa un **universo finito de escenarios** `S`:

- escenarios curatoriales;
- combinaciones t-wise de predicados relevantes;
- escenarios límite derivados de las guardas;
- escenarios de infracción y de procedimiento.

Ventajas: decide sin cuantificadores, contraejemplos concretos, cobertura calculable, rendimiento predecible.

Riesgo: la completitud es relativa al catálogo. Se declara en el informe.

### 7.4. Modo simbólico (avanzado)

Para propiedades generales se conservan reglas cuantificadas:

```text
∀x,v (Conductor(x) ∧ CirculaPor(x,v) ∧ ViaUrbana(v)
       → deontico(O, respetar_limite(v), s(x,v)))
```

Se usa con presupuesto y se documentan límites de decisión. Los resultados simbólicos se distinguen de los resultados por escenarios.

### 7.5. Consultas incrementales

```python
solver.push()
solver.add(Not(consecuencia_esperada))
resultado = solver.check()
if resultado == unsat:
    ...  # se deriva
solver.pop()
```

Los asserts se nombran (`assert_and_track`) para extraer cores cuando la lógica lo permita.

## 8. Jerarquía, supletoriedad, especialidad y temporalidad

### 8.1. La jerarquía desde el inicio

Se modelan desde la primera fase:

- `rango(legal) > rango(reglamentario)`;
- `desarrolla(reglamento, ley, materia)`;
- `habilita(ley, materia)`;
- `supletorio(norma_general, norma_especial, materia, fase)`;
- `especial(r1, r2)`;
- `prevalece(r1, r2, fundamento)`;
- `vigente(r, t)`.

No se asume que toda diferencia ley/reglamento sea contradicción. El motor F analiza estas relaciones y el motor A las usa para clasificar, no para ocultar.

### 8.2. Taxonomía de conflictos

| Código | Categoría | Tratamiento |
|---|---|---|
| `C1` | Contradicción lógica directa | Hallazgo formal + contraejemplo |
| `C2` | Incompatibilidad condicionada | Hallazgo formal en el subconjunto de escenarios |
| `C3` | Posible conflicto | Alerta con evidencia parcial |
| `C4` | Diferencia no contradictoria | Se documenta como diferencia |
| `C5` | Conflicto con prevalencia identificada | Se reporta y se explica el mecanismo |

`C5` no elimina el hallazgo. El mecanismo se registra como `mecanismo_prevalencia` y el informe indica qué consecuencia tendría su aplicación. La calificación jurídica es humana.

### 8.3. Supletoriedad

`supletorio(general, especial, materia, fase)` indica que `general` se aplica en defecto de `especial` para esa materia y fase. No se presume:

- que la norma general sustituya a la especial;
- que la especial regule toda la materia;
- que la relación sea idéntica en todas las fases del procedimiento.

La determinación de qué norma rige en cada fase es un resultado del análisis, no un axioma de entrada.

### 8.4. Temporalidad

- `vigente(r, t)` usa `[valid_from, valid_to)`.
- `version_aplicable(r, t)` resuelve la redacción.
- Las reglas de aplicación temporal (retroactividad, ultractividad, régimen sancionador más favorable) se declaran y se validan; el sistema no las presume.
- Una norma derogada puede seguir siendo relevante para hechos anteriores.

## 9. Historicidad y dos fechas

- `fecha_corte`: ordenamiento que se audita.
- `fecha_hechos`: fecha de comisión de la infracción.

Ambas son parámetros independientes. La auditoría de infracciones y sanciones usa `fecha_hechos` para resolver versiones, aunque el análisis de coherencia global use `fecha_corte`.

Los informes declaran ambas fechas, el snapshot y los hashes.

## 10. Estados de dominio

### 10.1. Revisión de formalizaciones

```mermaid
stateDiagram-v2
    [*] --> borrador
    borrador --> propuesta_ia: genera propuesta
    propuesta_ia --> revisada: revisión jurídica
    revisada --> validada: aprobación
    validada --> obsoleta: nueva versión
    propuesta_ia --> borrador: rechazo
    revisada --> propuesta_ia: correcciones
```

Solo las disposiciones `validada` entran en análisis oficiales.

### 10.2. Procedimiento sancionador

```text
iniciado → instruido → resuelto → recurrido → ejecutado
```

Cada fase tiene requisitos, competencia y plazos. Los incumplimientos se reportan como incompatibilidades o alertas, no como nulidades automáticas.

### 10.3. Autorizaciones de conducción

```text
solicitada → expedida → vigente → prorrogada
                              ↘ suspendida
                              ↘ pérdida de vigencia
                              ↘ nula
```

Las transiciones tienen condiciones y consecuencias administrativas. El modelo comprueba compatibilidad, no validez jurídica.

## 11. Ejemplo

Ver [plantilla de norma](./plantillas/plantilla-norma.yaml), [ejemplo de norma](./plantillas/ejemplo-norma.yaml), [plantilla de disposición](./plantillas/plantilla-disposicion.yaml), [ejemplo de disposición](./plantillas/ejemplo-disposicion.yaml), [plantilla de infracción](./plantillas/plantilla-infraccion.yaml) y [ejemplo de infracción](./plantillas/ejemplo-infraccion.yaml). Los ejemplos son sintéticos y no reproducen normas reales.

Los esquemas ejecutables son [norma.schema.json](./esquema/norma.schema.json), [disposicion.schema.json](./esquema/disposicion.schema.json) e [infraccion.schema.json](./esquema/infraccion.schema.json).

## 12. Supuestos del modelo (resumen)

1. Vocabulario cerrado y versionado.
2. Una interpretación validada por disposición, con alternativas registradas.
3. Universo `Q` finito y declarado para redundancia y cobertura.
4. Derrotabilidad explícita; no se infiere por texto.
5. Axiomas de puente solo si están validados.
6. ARCI como codificación, nunca como norma.
7. Jerarquía, supletoriedad y temporalidad declaradas y analizadas desde el inicio.
8. Dos fechas independientes para ordenamiento y hechos.
