# Reglas de formalización lógica formal para Z3

Este documento establece las reglas obligatorias para formalizar disposiciones jurídicas del RD 1428/2003 (y del resto del corpus) como fórmulas Z3 en el sistema de auditoría.

## 1. Prohibición absoluta: no usar scripts con palabras clave

**Está terminantemente prohibido** usar scripts, expresiones regulares o detección por "palabras clave" para asignar modalidades, predicados o fórmulas de forma automática o semiautomática.

Ejemplos de lo que NO se debe hacer:
- Detectar "prohíbe" → asignar `modalidad: prohibicion` sin leer el texto.
- Detectar "velocidad" → asignar `pred: velocidad_maxima` sin analizar el contexto jurídico.
- Mapeos de diccionario palabra→predicado que sustituyan el análisis jurídico.

## 2. Obligatorio: análisis jurídico artículo por artículo

Cada disposición debe formalizarse **leyendo su texto completo** (campo `texto_original` del YAML) y analizando su significado jurídico real:

1. **Identificar la modalidad deóntica** (obligación, prohibición, permiso, facultad, exención, competencia) basada en el sentido jurídico del precepto, no en la presencia de una palabra.
2. **Definir predicados específicos del dominio de tráfico** que capturen los elementos fácticos y jurídicos relevantes (vehículo, conductor, vía, velocidad, tasa de alcohol, casco, cinturón, prioridad, etc.).
3. **Construir fórmulas lógicas compuestas** (`and`, `or`, `not`) que representen las condiciones, excepciones y consecuencias del precepto.
4. **Justificar cada formalización** con una explicación basada en el texto del BOE, registrada en el campo `justificacion`.

## 3. Estructura de fórmulas Z3

Las fórmulas deben seguir el AST definido en `src/auditoria/modelo/formula.py`:

- Predicado atómico: `{"pred": "nombre", "args": ["arg1", "arg2", ...]}`
- Conjunción: `{"and": [f1, f2, ...]}`
- Disyunción: `{"or": [f1, f2, ...]}`
- Negación: `{"not": f1}`

Cada fórmula debe tener **exactamente un operador** (pred, and, or o not).

## 4. Trazabilidad y estado

- Toda formalización queda en `estado_revision: "propuesta_ia"` (pendiente de validación humana).
- El campo `hipotesis` debe registrar `estado: "propuesta"` con descripción de la interpretación realizada.
- El campo `trazabilidad.hash_texto` debe contener el SHA-256 del texto original del BOE.
- **Ninguna formalización entra directamente en la base formal sin validación humana.**

## 5. Prohibición de lenguaje de invalidez

Ninguna formalización ni resultado del motor puede declarar invalidez, nulidad o derogación de una disposición. Los resultados son alertas de revisión con evidencias, nunca calificación jurídica definitiva.

## 6. Atributos numéricos en predicados (crítico para detectar contradicciones)

**Los atributos numéricos deben modelarse como argumentos de los predicados, no como texto.** Esto es fundamental para que Z3 pueda detectar contradicciones cuantitativas.

Ejemplos de lo que NO se debe hacer:
- `pred: velocidad_maxima, args: ["120 km/h"]` — el número está atrapado en un string, Z3 no puede comparar.
- `pred: tasa_alcohol, args: ["0.50 g/l"]` — idéntico problema.
- `pred: edad_conductor, args: ["menor de 18 años"]` — el umbral numérico se pierde.

Lo correcto es modelar el número como un argumento numérico separado:

```json
{"pred": "velocidad_vehiculo", "args": ["vehiculo_1", "via_autopista", 140]}
{"pred": "velocidad_maxima_permitida", "args": ["via_autopista", "turismo", 120]}
{"pred": "tasa_alcohol_sangre", "args": ["conductor_1", 0.60]}
{"pred": "tasa_alcohol_maxima_permitida", "args": ["conductor_ordinario", 0.50]}
{"pred": "edad_conductor", "args": ["conductor_1", 16]}
{"pred": "edad_maxima_conducir_moto", "args": ["motocicleta", 14]}
```

Con esto, el motor Z3 puede detectar:
- **Contradicción directa:** `velocidad_vehiculo(v1, autopista, 140) ∧ velocidad_maxima_permitida(autopista, turismo, 120)` → 140 > 120 es contradicción.
- **Umbral de menor edad:** `edad_conductor(c1, 16) ∧ edad_maxima_conducir_moto(moto, 14) ∧ ¬(16 ≥ 14)` → depende de la lógica de excepción.

**Reglas para atributos numéricos:**
1. Usar números enteros o decimales como argumentos independientes del predicado, nunca embebidos en strings.
2. Usar nombres de predicado que indiquen la relación numérica: `velocidad_maxima_permitida`, `tasa_alcohol_maxima_permitida`, `distancia_minima_entre_vehiculos`, `edad_minima_conducir`, etc.
3. Cuando un precepto establece "no superior a X", modelar el límite como predicado separado con el valor numérico, para que Z3 pueda comparar.
4. Documentar en `justificacion` el valor numérico exacto extraído del texto del BOE.

## 7. Matrices del lenguaje castellano (normas para preservar matices)

El español jurídico contiene construcciones que, si se simplifican, pierden matices decisivos para la detección de conflictos con Z3. Cada formalización debe conservar los matices del texto original sin reducirlos a fórmulas genéricas.

### 7.1. Condicionados y conexiones lógicas

| Construcción castellana | Operador Z3 | Cómo modelar |
|-------------------------|-------------|--------------|
| "si ... entonces ..." | `and` + `not`/`or` | Antecedente como condición del supuesto; consecuente como consecuencia deóntica. |
| "salvo que ..." / "excepto cuando ..." | `not` | La excepción se modela como fórmula negada en el supuesto o como fórmula de excepción independiente. |
| "no aplica cuando ..." | `not` | Modelar la condición de no-aplicabilidad negada. |
| "u ... u ..." / "o bien ... o bien ..." | `or` | Cada alternativa como disyunción en el supuesto. |
| "y" (conjunción de condiciones) | `and` | Cada condición como fórmula independiente en conjunción. |

**Regla:** Nunca colapsar varias condiciones en una sola fórmula atómica. Cada condición, excepción y alternativa debe ser una fórmula independiente combinada con `and`/`or`/`not`.

### 7.2. Cuantificadores y plurales

- "todos los vehículos" → modelar con una variable de vehículo y la condición aplicada a cada instancia.
- "cualquier vehículo" → idéntico, cuantificación universal implícita.
- "un vehículo" / "un conductor" → constante existencial (un individuo concreto del universo finito).
- "ningún vehículo" → `not` sobre el predicado de existencia.

### 7.3. Temporales y espaciales

- "cuando exista señalización" → predicado `existe_senalizacion(via, tipo)` como condición.
- "fuera de poblado" → predicado `es_fuera_de_poblado(via)` como condición.
- "en calzadas con dos carriles" → predicado `tiene_dos_carriles(calzada)` como condición.
- "en caso de emergencia" → predicado `es_emergencia(situacion)` como condición o excepción.

### 7.4. Modalidades deónticas y su matices

- **Obligación:** "deberá", "debe", "está obligado a" → `deontico(obligacion, accion, situacion)`.
- **Prohibición:** "no podrá", "está prohibido", "no se permite" → `deontico(prohibicion, accion, situacion)`.
- **Permiso:** "podrá", "se permite", "está autorizado" → `deontico(permiso, accion, situacion)`.
- **Facultad:** "podrá optar por", "tiene la opción de" → `deontico(facultad, accion, situacion)`.
- **Exención:** "quedan exentos de", "no se aplica a" → `deontico(exencion, accion, situacion)` o excepción con `not`.

### 7.5. Reglas para no perder matices

1. **Cada apartado es una formalización separada.** Si un artículo tiene apartados 1., 2., 3., cada uno genera su propia fórmula Z3 con supuesto, condiciones y consecuencia propias.
2. **No simplificar condiciones.** "salvo en caso de emergencia", "cuando exista señalización", "fuera de poblado" deben aparecer como fórmulas independientes.
3. **Toda excepción como `not` o condición negada.** Nunca omitir una excepción por considerar que es "menor".
4. **Justificación exacta.** Cada condición, excepción y valor numérico debe citar en `justificacion` la parte exacta del `texto_original` del BOE que la respalda.
5. **No usar predicados genéricos.** `circula`, `cumplir_norma` etc. no capturan matices. Usar predicados específicos: `circula_por_acera`, `excede_velocidad_maxima`, `usa_casco_homologado`, etc.

## 8. Vocabulario

Los predicados y acciones deben ser coherentes entre disposiciones. Si se introduce un nuevo predicado, debe ampliarse el vocabulario declarado y documentarse su significado.

## Referencias

- [03 · Modelo formal](./03-modelo-formal.md) — esquema de disposición y fórmulas Z3
- [04 · Motores de verificación](./04-motores-de-verificacion.md) — cómo se usan las fórmulas en Z3
- [10 · Objetivo principal](./10-objetivo-principal-y-prioridades.md) — invariantes del proyecto
