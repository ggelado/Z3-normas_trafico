# 01 · Guía de formalización (cómo formalizar un apartado)

Referencia viva: `corpus/rgc/formalizacion/art-48.yaml` (magnitudes, grupos, excepciones, especialidad) y `art-59.yaml` (prohibición con contexto).
Comando de comprobación: `python -m auditoria.autoria.lint corpus/rgc/formalizacion/<unidad>.yaml`.

## 1. Flujo

1. Lee `corpus/rgc/fuente/unidades.json` (campo `parrafos` de tu unidad). **Nunca copies ni parafrasees el texto en el YAML**: el generador lo inserta a partir de los índices de `parrafos`.
2. Decide la **unidad de formalización**: normalmente un apartado (o una letra con entidad propia). Agrupa párrafos que forman una sola regla (cabecera + letras a, b, c). Un párrafo puede aparecer en varias disposiciones solo si el texto produce varias reglas (p. ej. una tabla).
3. Separa en cada regla: **contexto** (`supuesto`), **mandato** (`consecuencia`), **excepciones**, **modalidad**, **sujeto**.
4. Escribe los átomos con el vocabulario existente. Si falta algo, sigue el protocolo de extensión (guía 02 §5). **No inventes símbolos dentro de la disposición.**
5. Ejecuta el linter hasta 0 errores. Revisa los avisos (cada uno es o un fallo o una decisión que debes justificar en `hipotesis`).
6. Cobertura: **todos** los párrafos de la unidad deben estar en alguna disposición. Lo no deóntico se cubre con `modalidad: ninguna` + `tipo_contenido`.

## 2. Estructura de una disposición

```yaml
- id: ap1                      # [a-z0-9-], único en la unidad
  parrafos: [0]                # índices en unidades.json
  descripcion: "una línea, qué manda y a quién"
  variables: {c: Conductor, v: Vehiculo, i: Interseccion}   # sort de cada variable
  modalidad: prohibicion       # obligacion|prohibicion|permiso|derecho|facultad|exencion|sancion|competencia|ninguna
  sujeto: Conductor            # un sort del vocabulario
  supuesto: <fórmula>          # CONTEXTO en que aplica. Incondicional: {pred: tautologia, args: []}
  consecuencia:                # exactamente una de:
    accion: penetrar_en        #   lo que se manda/prohíbe/permite hacer
    args: [c, i]
    # estado: <fórmula>        #   o un estado a mantener (p. ej. un límite numérico)
  excepciones:                 # «salvo», «excepto», «no será de aplicación»
    - {id: e1, descripcion: "…", formula: <fórmula>}
  relaciones:                  # remisiones y prevalencias
    - {tipo: excepcion_de, destino: art-51, nota: "…"}
  hipotesis: ["interpretación adoptada y por qué"]
```

Fórmulas: `{pred: nombre, args: [...]}`, `{and: [...]}`, `{or: [...]}`, `{not: f}`, `{cmp: {fn, args, op, valor|contra, mas}}`. `and`/`or` llevan al menos 2 elementos.

## 3. Patrones

| El texto dice | Se escribe |
|---|---|
| «Todo conductor deberá X» | `obligacion`, `accion: X` |
| «Queda prohibido X» / «ningún conductor podrá X» | `prohibicion`, `accion: X` (**nunca** `no_X`) |
| «Podrá X» | `permiso` |
| «Tendrá derecho a / facultad de X» | `derecho` / `facultad` |
| «Quedan exentos de X» | `exencion`, `accion: X` |
| «Cuando / si / en C» | `supuesto` (`and` con C) |
| «Salvo S», «excepto S», «no será de aplicación a S» | `excepciones: [{… formula: S}]` |
| «Aun cuando C» | C **no** entra en el supuesto ni como excepción: es una aclaración de que C no exime. Anótalo en `hipotesis` |
| «A o B» | `or` |
| «Se remite al artículo N» | `relaciones: remision` (+ `modalidad: ninguna` si no añade mandato) |
| Define un término | `modalidad: ninguna`, `tipo_contenido: definicion` |
| «Las infracciones serán graves» | `modalidad: ninguna`, `tipo_contenido: clasificacion_infraccion` |
| Disposición que modifica otra norma | `ninguna` + `modificacion_normativa` |
| Descripción de forma/color/dimensiones de señales | `ninguna` + `descripcion_senal` |

### Modalidad vs. negación
La negación del mandato va en la **modalidad**, no en el nombre. «Está prohibido adelantar en curva» = `prohibicion` + `adelantar(c, v)`. La negación lógica de un hecho va con `not`. Nunca `no_adelantar`, `sin_…`, `no_…`.

### Supuesto frente a consecuencia
El `supuesto` describe la situación (hechos del mundo); la `consecuencia` describe qué se manda. La conducta regulada nunca se repite en el supuesto. Mal: supuesto `penetra_en_interseccion`, consecuencia `no_penetrar`. Bien: supuesto `quedara_detenido_previsiblemente ∧ obstruye_circulacion_transversal`, prohibición de `penetrar_en`.

### Quién es el sujeto
Pon la persona a la que se dirige la norma en `sujeto` y como primer argumento de la acción. Si la norma impone algo a un titular o a la autoridad, el sujeto es `Titular`/`Autoridad`/`Agente`.

## 4. Magnitudes (obligatorio)

Todo número con unidad del texto se codifica con `cmp` sobre una función del vocabulario:
```yaml
consecuencia: {estado: {cmp: {fn: velocidad, args: [v], op: "<=", valor: 120}}}
supuesto: {cmp: {fn: masa_maxima_autorizada, args: [v], op: "<=", valor: 3500}}
```
- Convierte a la unidad de la función (3,5 t → 3500 kg; 1,5 m → 1.5; «20 kilómetros por hora» → 20).
- Límites relativos: `contra: {fn: limite_velocidad_general, args: [v]}` con `mas: -10`.
- «No superior a» → `<=`; «inferior a» → `<`; «al menos» → `>=`; «más de» → `>`.
- Un límite máximo es una obligación con `estado` (`velocidad <= N`); un límite mínimo, igual con `>=`.
- **Nunca** un número en el nombre ni como argumento de predicado/acción. Si falta la función, extiéndela (guía 02).
- Plazos (días, horas): función `plazo` o una nueva con su unidad.

## 5. Enumeraciones en lugar de predicados por caso

`tiene_tipo_vehiculo(v, camion)` en vez de `es_camion(v)`; `tiene_tipo_via(via, autopista)` en vez de `circula_por_autopista`. El valor debe estar en el enum; si falta, `enums_ampliar` en tu extensión.

## 5 bis. General y particular: reutiliza y relaciona

El objetivo del sistema es detectar incompatibilidades, y eso exige que los artículos **compartan átomos**. Dos reglas:

1. **Mismo hecho, mismo predicado.** No crees `es_autopista(via)` si existe `tiene_tipo_via(via, autopista)`; no crees un sinónimo por artículo. Reutiliza el átomo más general que ya exista.
2. **Lo específico debe implicar lo general.** Si una norma habla de «vías para automóviles» y otra de «autopistas», la segunda debe poder activar la primera. Esa relación se declara en `subsunciones` del vocabulario (guía 02 §8): la autopista es un valor particular de `via_para_automoviles`, y `es_automovil` implica `es_vehiculo_a_motor`.

Reglas prácticas:

- Si tu artículo regula un caso que **ya está englobado** por un concepto general usado en otro artículo, usa el predicado/enum existente y, si hace falta, añade la subsunción a tu extensión (`subsunciones:`), nunca un predicado nuevo.
- Si tu artículo es el **general**, escribe el átomo general (`tiene_tipo_via(via, via_para_automoviles)`, `es_vehiculo_a_motor(v)`), no una lista de casos particulares.
- Una subsunción es una **hipótesis jurídica**: lleva `justificacion` y `estado: propuesta_ia`. No la presentes como validada.

## 6. Grupos de vehículos o de casos

Una tabla con varias filas/columnas genera **una disposición por celda** (o por grupo con el mismo mandato), todas apuntando a los mismos `parrafos`. «Resto de…» se formaliza como negación del resto de grupos y se explica en `hipotesis`.

## 7. Conceptos jurídicos indeterminados

«Razonable», «adecuado», «peligro», «suficiente», «previsiblemente»: no se resuelven. Se modelan con un predicado atómico (p. ej. `existe_peligro`) y se anota la interpretación en `hipotesis`. El linter avisa si detecta uno sin hipótesis.

## 8. Relaciones

`excepcion_de` (este precepto cede ante otro), `especialidad`, `desarrollo`, `complemento`, `remision`, `modificacion`, `concordancia`. `destino` es una **unidad** (`art-51`, `anexo-3`, `a2-art-9`). Úsalas siempre que el texto remita a otro artículo o diga «salvo lo dispuesto en…».

## 9. Qué NO hacer

- No resumas varios apartados con una regla «general» que los repita.
- No uses acciones comodín (`cumplir_obligacion`, `ejercer_permiso`, `respetar_norma`).
- No codifiques lo que no dice el texto (por ejemplo, sanciones que están en otro precepto). Remite.
- No afirmes validez ni invalidez: son propuestas de IA pendientes de revisión humana (`estado_revision: propuesta_ia`).
- No dejes párrafos sin cubrir ni los cubras con una regla que no los refleje.
