# 03 · Modelo de representación formal

Este documento define cómo se describe una disposición y cómo se traduce a Z3. Es la pieza central del proyecto: sin un modelo estable, los motores no son comparables ni auditables.

## 1. Requisitos del modelo

1. Conservar el vínculo con el texto original y su versión.
2. Distinguir con claridad supuesto, consecuencia, modalidad y excepción.
3. Permitir relaciones entre disposiciones y entre normas.
4. Soportar varias modalidades deónticas sin reducirlas todas a booleanos.
5. Ser legible y editable por humanos (YAML) y validable por máquina.
6. Traducirse a Z3 de forma determinista y explicable.
7. Registrar hipótesis y estado de revisión.

## 2. Identificadores

Formato:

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

Reglas:

- El identificador sin `@version` designa la disposición; la versión concreta se resuelve por fecha de corte.
- El identificador con versión es inmutable.
- Los identificadores no cambian por reformas; cambia la versión.
- Las unidades derogadas conservan identificador y marcan `valid_to`.

## 3. Esquema de disposición

| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| `id` | string | sí | Identificador estable |
| `norma` | objeto | sí | `{id, titulo, rango, boe_ref}` |
| `unidad` | enum | sí | `articulo`, `apartado`, `letra`, `da`, `dt`, `dd`, `df`, `anexo` |
| `texto_original` | string | sí | Transcripción literal |
| `version` | objeto | sí | `{version_id, valid_from, valid_to}` |
| `sujeto` | lista | sí | Destinatarios y roles |
| `supuesto` | objeto | sí | Condición de activación |
| `condiciones` | lista | no | Requisitos adicionales del supuesto |
| `consecuencia` | objeto | sí | Acción, estado o efecto jurídico |
| `modalidad` | enum | sí | Ver §4 |
| `excepciones` | lista | no | Condiciones que derrotan la regla |
| `relaciones` | lista | no | Remisiones, derogaciones, especialidad, desarrollo, habilitación |
| `habilitacion` | objeto | no | Norma y materia que habilitan la disposición |
| `hipotesis` | lista | sí (puede vacía) | Interpretaciones asumidas |
| `estado_revision` | enum | sí | `borrador`, `propuesta_ia`, `revisada`, `validada`, `obsoleta` |
| `trazabilidad` | objeto | sí | Fuente, URL, fecha, hash, fragmento |

### 3.1. `supuesto`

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

### 3.2. `consecuencia`

```yaml
consecuencia:
  descripcion: "No superar el límite de velocidad de la vía"
  accion: "respetar_limite_velocidad"
  formula:
    pred: LimiteVelocidad
    args: [v, 50]
```

La consecuencia puede ser una acción (`accion`) o un estado (`formula`). Los motores comparan consecuencias mediante el vocabulario, no mediante el texto.

### 3.3. `excepciones`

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

Distinción importante:

- **Condición negativa del supuesto:** la regla no se activa.
- **Excepción:** la regla se activaría, pero otra disposición o una circunstancia la desplaza.

Ambas se traducen a guardas, pero se registran de forma distinta porque el informe debe explicar por qué.

### 3.4. `relaciones`

| Tipo | Significado |
|---|---|
| `remision` | La disposición se remite a otra |
| `derogacion` | Una disposición deroga a otra |
| `excepcion_de` | La disposición exceptúa la aplicación de otra |
| `especialidad` | Relación de especialidad declarada |
| `desarrollo` | Un reglamento desarrolla una ley |
| `habilitacion` | Una norma habilita a otra |
| `concordancia` | Relación interpretativa relevante, sin efecto formal |

Cada relación incluye `destino` (id) y `nota`. Las no resueltas se marcan y no se inventan.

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

Donde `S` es una situación reificada y `A` una acción o estado del vocabulario.

### 4.1. Por qué no se reduce todo a booleanos

El plan prohíbe expresamente reducir la legislación a proposiciones booleanas. El modelo lo evita así:

- La modalidad es un **símbolo de primera clase**, no un comentario.
- `permiso` no se define automáticamente como «ausencia de prohibición»: esa equivalencia solo se añade como **axioma de puente** validado y versionado.
- `derecho`, `facultad`, `exención`, `sanción` y `competencia` tienen semántica propia y sus relaciones se declaran.
- Las excepciones y prevalencias se modelan como **derrotabilidad**, no como conjunción de literales.
- La sanción se vincula a la infracción mediante una regla explícita, no se confunde con la obligación incumplida.

### 4.2. Axiomas de puente

Son fórmulas opcionales que conectan modalidades. Se guardan en el vocabulario, con identificador, justificación y estado de validación. Ejemplos:

```text
B1: deontico(F, A, S)              -> not deontico(P, A, S)        # prohibición excluye permiso
B2: deontico(O, A, S)              -> deontico(P, A, S)            # obligación implica permiso
B3: deontico(EXE, A, S)            -> not deontico(O, A, S)        # exención levanta obligación
B4: deontico(SANC, B, S) ∧ infraccion(A, S) -> deontico(O, B, S)   # sanción como obligación de imponer
```

Ningún axioma de puente se activa por defecto sin revisión jurídica. Los informes indican qué axiomas se usaron.

## 5. Vocabulario controlado

El vocabulario es un artefacto versionado con:

- **Sorts:** `Sujeto`, `Vehiculo`, `Via`, `Situacion`, `Accion`, `Norma`, `Organo`.
- **Predicados:** nombre, aridad, tipos, definición, fuente, estado.
- **Acciones:** catálogo de acciones jurídicamente relevantes.
- **Constantes:** valores enumerados (p. ej. tipos de vía).
- **Axiomas de dominio:** restricciones del mundo modelado (p. ej. una vía no es urbana e interurbana a la vez).
- **Axiomas de puente:** ver §4.2.

Reglas:

1. Un predicado nuevo requiere definición y revisión.
2. No se usan predicados ad hoc dentro de una fórmula.
3. Los predicados no se reutilizan con significados distintos.
4. El vocabulario tiene versión semántica; los cambios incompatibles suben de major.

## 6. Traducción a Z3

### 6.1. Estructura general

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
4. restricciones de jerarquía y prevalencia;
5. hechos del escenario o del universo `Q`.

### 6.2. Reificación de situaciones

Una situación `s` representa un supuesto concreto o simbólico. Esto permite:

- comparar consecuencias entre reglas;
- construir contraejemplos legibles;
- consultar la misma acción en contextos distintos;
- separar «qué regla» de «qué consecuencia».

### 6.3. Modo escenarios (piloto)

El piloto usa un **universo finito de escenarios** `S`, generado de forma explícita:

- escenarios curatoriales redactados por el equipo jurídico;
- combinaciones t-wise de predicados relevantes del bloque;
- escenarios límite derivados de las guardas de las reglas.

Ventajas: decide sin cuantificadores, contraejemplos concretos, cobertura calculable, rendimiento predecible.

Riesgo: la completitud es relativa al catálogo. Se declara en el informe.

### 6.4. Modo simbólico (avanzado)

Para propiedades generales se conservan las reglas cuantificadas:

```text
∀x,v (Conductor(x) ∧ CirculaPor(x,v) ∧ ViaUrbana(v) → deontico(O, respetar_limite(v), s(x,v)))
```

Se usa con presupuesto y se documentan límites de decisión. Los resultados simbólicos se distinguen de los resultados por escenarios.

### 6.5. Consultas incrementales

El solver se crea una vez. Para probar una disposición:

```python
solver.push()
solver.add(Not(consecuencia_esperada))
resultado = solver.check()
if resultado == unsat:
    ...  # se deriva
solver.pop()
```

Los assert se nombran (`assert_and_track`) para extraer cores cuando la lógica lo permita.

## 7. Jerarquía, especialidad y temporalidad

No se asume que toda diferencia ley/reglamento sea contradicción. Se modelan relaciones:

- `rango(legal) > rango(reglamentario)` para conflictos de validez.
- `especial(r1, r2)` declarada, no inferida por texto.
- `prevalece(r1, r2)` declarada o derivada de reglas explícitas.
- `vigente(r, t)` por intervalos `[valid_from, valid_to)`.

Un conflicto se marca como **resuelto** si existe una relación de prevalencia aplicable, y como **no resuelto** si no. En ambos casos se reporta: lo resuelto también es información útil.

La jerarquía se usa para:

- ordenar la aplicación de reglas;
- explicar por qué un conflicto no es un defecto;
- alertar de posibles excesos reglamentarios.

Nunca se usa para declarar automáticamente la invalidez de una norma.

## 8. Historicidad

- Cada registro tiene `valid_from` y `valid_to` (nulo si vigente).
- Los cambios generan nueva versión; no se sobrescribe.
- El análisis recibe una fecha de corte `t` y solo considera disposiciones vigentes en `t`.
- Se conservan las relaciones de sucesión (`sucede_a`) para estudiar reformas.
- Los informes históricos declaran la fecha y el snapshot usados.

## 9. Estados de revisión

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

Solo las disposiciones `validada` entran en análisis oficiales. Las demás pueden usarse en modo exploratorio, claramente etiquetado.

## 10. Ejemplo completo

Ver [plantilla de disposición](../plantillas/plantilla-disposicion.yaml) y [ejemplo ilustrativo](../plantillas/ejemplo-disposicion.yaml). El ejemplo es sintético y no reproduce ninguna norma real: sirve para mostrar la mecánica del esquema.

## 11. Supuestos del modelo (resumen)

1. Vocabulario cerrado y versionado.
2. Una interpretación validada por disposición, con alternativas registradas.
3. Universo `Q` finito y declarado para redundancia y cobertura.
4. Derrotabilidad explícita; no se infiere por texto.
5. Axiomas de puente solo si están validados.
6. Lo no formalizado se declara fuera del modelo.
