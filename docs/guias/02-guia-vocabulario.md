# 02 · Guía del vocabulario cerrado

Archivo núcleo: `vocabulario/rgc.yaml`. Extensiones: `vocabulario/extensiones/*.yaml`. Equivalencias: `vocabulario/alias.yaml`.
Comprobación: `python -m auditoria.autoria.lint` (valida también el propio vocabulario).

## 1. Capas

| Capa | Qué es | Ejemplo |
|---|---|---|
| **sorts** | tipos de entidades con jerarquía | `Conductor < Usuario < Persona < Entidad` |
| **enums** | conjuntos cerrados de valores | `TipoVia: autopista, autovia, …`; `CodigoSenal` por patrón (`r_301`) |
| **funciones** | magnitudes con unidad (solo en `cmp`) | `velocidad(Vehiculo)` km/h |
| **predicados** | hechos atómicos de estado | `circula_por(Vehiculo, Lugar)` |
| **acciones** | lo regulado por la modalidad | `penetrar_en(Conductor, Lugar)` |

Distinción clave: un **predicado** describe cómo es el mundo; una **acción** es lo que alguien debe, no debe o puede hacer. «Detenido» es predicado (`esta_detenido`); «detener» es acción. Un símbolo no puede ser a la vez predicado y acción.

## 2. Reglas de nombres (las comprueba el linter)

1. `snake_case`, ASCII: nada de tildes ni ñ (`via`, `senal`, `peaton`).
2. **Máximo 5 palabras.** Si necesitas más, no es atómico: descompón.
3. **Sin negación** en el nombre (`no_`, `_no_`, `sin_`). La negación es `not` o la modalidad. Para el contrario de un estado, usa `not esta_X`. Solo se admite un predicado con nombre propio cuando el contrario es un concepto jurídico distinto (p. ej. `esta_detenido` / `esta_estacionado`).
4. **Sin conectores** (`_y_`, `_o_`, `_si_`, `_cuando_`, `_salvo_`, `_siempre_`, `_aunque_`, `_mientras_`, `_ni_`).
5. **Sin números** en el nombre.
6. Predicados de estado: `es_…`, `esta_…`, `tiene_…`, `hay_…`, o verbo en 3.ª persona (`circula_por`, `conduce`). Acciones: verbo en infinitivo (`adelantar`, `ceder_paso`).
7. El primer argumento de una acción es el actor.
8. Cada entrada lleva `def:` (una frase) y `args:` con sorts/enums. Cada función lleva `unidad:`.
9. Un símbolo, un significado. Si dos artículos usan «vía», es el mismo `Via`.

## 3. Variables y constantes en las disposiciones

- Cada disposición declara `variables: {c: Conductor, …}`; los nombres son cortos (`[a-z][a-z0-9_]{0,15}`).
- El linter comprueba que el sort de la variable es compatible con la firma (un `Ciclista` vale donde se pide `Conductor`; un `Vehiculo` no vale donde se pide `Conductor`).
- Los valores de enum se escriben tal cual (`autopista`) y solo en posiciones de ese enum.
- No hay constantes numéricas en argumentos.

## 4. Cómo elegir entre las opciones

| Necesidad | Usa | No uses |
|---|---|---|
| Clasificar (vía, vehículo, luz, señal) | `tiene_tipo_*(x, valor)` con enum | un predicado por valor (`es_autopista`) |
| Medir | `funcion` + `cmp` | `velocidad_40`, `velocidad(v, 40)` |
| Lugar genérico | `Lugar` o su subsort concreto | un sort nuevo por artículo |
| Estado temporal («previsiblemente», «durante») | predicado de estado con su verbo | tiempos verbales en el nombre |
| «Persona X en lugar Y» | `esta_en(Entidad, Lugar)` | `X_esta_en_Y` |

## 5. Protocolo para ampliar el vocabulario

Solo si **ningún** símbolo existente expresa el hecho:

1. **Busca primero** (`grep` en `vocabulario/` por sinónimos y por la raíz verbal) — el 93 % de los problemas anteriores venían de no hacerlo.
2. Crea o edita **tu** archivo `vocabulario/extensiones/<unidad-o-bloque>.yaml`. Mismo esquema que `rgc.yaml`; para valores nuevos de un enum existente usa `enums_ampliar`.
3. Respeta las reglas de nombres. Escribe un `def:` útil.
4. Prefiere ampliar un enum, o un predicado existente con un valor de enum, a crear un predicado nuevo.
5. Si dos extensiones definen el mismo símbolo con distinta firma, el linter falla; con la misma firma avisa de duplicado.
6. La revisión humana acepta o rechaza extensiones. Un símbolo aceptado pasa a `rgc.yaml` y sube la versión (menor si añade, mayor si cambia una firma).

## 6. Alias

`vocabulario/alias.yaml` (`{sinonimo: canonico}`) sirve para fusionar símbolos equivalentes sin reescribir a mano: el linter **prohíbe** usar un alias dentro de una disposición y un script de reescritura sustituye por el canónico. Úsalo solo al consolidar extensiones.

## 8. Subsunciones (general ↔ particular)

Una **subsunción** declara que un concepto particular es un caso del general. Sin ella, Z3 no ve que dos disposiciones hablan del mismo supuesto y no puede detectar incompatibilidades.

Se declaran en la sección `subsunciones` de `vocabulario/rgc.yaml` o de una extensión:

```yaml
subsunciones:
  # Un valor de enum es un caso de otro valor del mismo enum.
  - id: S-VIA-AUTOPISTA
    tipo: valor
    enum: TipoVia
    particular: autopista
    general: via_para_automoviles
    justificacion: "El anexo del RGC define la autopista como vía para automóviles."
    estado: propuesta_ia

  # Un predicado implica otro (pueden cambiar la aridad si las variables están ligadas).
  - id: S-PRED-AUTOMOVIL-MOTOR
    tipo: predicado
    variables: [v]
    particular: {pred: es_automovil, args: [v]}
    general: {pred: es_vehiculo_a_motor, args: [v]}
    justificacion: "Todo automóvil es vehículo a motor (anexo del RGC)."
    estado: propuesta_ia
```

Reglas:

- `tipo: valor` se expande automáticamente a todos los predicados que clasifican ese enum (`tiene_tipo_via`, etc.).
- `tipo: predicado`: `variables` son los nombres variables; el resto de argumentos son constantes. Toda variable del general debe estar ligada en el particular.
- `justificacion` es obligatoria; `estado` es `propuesta_ia` por defecto y requiere revisión humana.
- El cierre se calcula por punto fijo, así que las cadenas (`a → b → c`) se propagan.
- No declares una subsunción dudosa para «cuadrar» el modelo: es una hipótesis y se revisa.

## 9. Estado del vocabulario núcleo

La versión núcleo contiene los sorts, enums y símbolos transversales (vehículos, vías, localización, prioridad, luces, pruebas de alcohol, eventos). Las extensiones por bloque de artículos están en `vocabulario/extensiones/`. El recuento actualizado se imprime con `python -m auditoria.autoria.vocab_stats`.
