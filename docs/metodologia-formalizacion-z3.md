# METODOLOGÍA DE FORMALIZACIÓN Z3 DEL RD 1428/2003

Este documento describe de forma cristalina y generalizable cómo se formalizan las disposiciones del Reglamento General de Circulación (RD 1428/2003) en lógica formal Z3. Es aplicable a TODO el reglamento, artículo por artículo, sin excepciones.

---

## 1. PRINCIPIO FUNDAMENTAL: PREDICADOS ATÓMICOS

Cada predicado en la base común representa **UN SOLO HECHO ATÓMICO**. Nunca se combina múltiples conceptos en un solo predicado.

### Reglas de atomicidad:

| Aspecto | Reglamento |
|---------|------------|
| Un predicado = un hecho | Cada predicado expresa exactamente un hecho atómico. No combina sujeto+verbo+objeto completo. |
| Nombres sustantivos/adjetivos | Los nombres de predicados son sustantivos o adjetivos, nunca frases verbales completas. |
| Argumentos separados | Cada elemento del hecho va como argumento separado del predicado. |
| No frases compuestas | No usar verbos compuestos ni conectivos dentro del nombre del predicado. |

### Ejemplos de corrección:

| ❌ MAL (no atómico) | ✅ BIEN (atómico) |
|---------------------|-------------------|
| `circula_por_izquierda_sin_peligro` | `circula_por(v, via, derecha)` + `sin_peligro(v, via)` |
| `tiene_velocidad_superior_40_kmh` | `tiene_velocidad(v, 40)` + `es_limite_40(via)` |
| `participante_comunica_inicio_fin` | `es_participante(p, e)` + `comunica_inicio(p)` + `comunica_fin(p)` |
| `conductor_no_penetrar_interseccion_si_quedar_detenido_obstruir` | `conductor_está_en(interseccion)` + `quedaría_detenido(conductor)` + `obstruiría_circulacion_transversal(via)` |
| `vehiculo_estacionado_en_lugar_prohibido` | `vehiculo_estacionado(v, via)` + `es_lugar_prohibido(lugar)` |
| `conductor_debe_detenerse_ante_agente` | `conductor_debe_detenerse(c, a)` + `es_agente(a)` |

### Ejemplo completo de descomposición:

Texto: "El conductor deberá detenerse ante el agente cuando éste haga la señal de brazo levantado"

**Descomposición atómica:**
1. `es_conductor(c)` - El conductor es un conductor
2. `es_agente(a)` - El agente es un agente
3. `hace_señal_brazo_levantado(a)` - El agente hace señal de brazo levantado
4. `debe_detenerse(c, a)` - El conductor debe detenerse ante el agente

**Fórmula Z3:**
```
and(
  es_conductor(c),
  es_agente(a),
  hace_señal_brazo_levantado(a),
  debe_detenerse(c, a)
)
```

---

## 2. ESTRUCTURA DE UNA FORMALIZACIÓN Z3

Cada disposición se formaliza como un objeto JSON con la siguiente estructura:

```json
{
  "id": "ES-RD-1428-2003:art-aXX",
  "texto_original": "texto completo del BOE",
  "modalidad": "obligacion|prohibicion|permiso|ninguna",
  "supuesto_formula": { "pred": "...", "args": [...] },
  "condiciones_formulas": [ { "pred": "...", "args": [...] } ],
  "excepciones_formulas": [ { "pred": "...", "args": [...] } ],
  "consecuencia_formula": { "pred": "...", "args": [...] },
  "accion_consecuencia": "nombre de la acción",
  "justificacion": "explicación con citas exactas del texto_original",
  "estado_revision": "propuesta",
  "hipotesis": { "estado": "propuesta", "descripcion": "..." }
}
```

### Operadores lógicos permitidos:

| Operador | Significado | Uso |
|----------|-------------|-----|
| `pred` | Predicado atómico | Fórmula base, un solo hecho |
| `and` | Conjunción | Todas las condiciones deben cumplirse |
| `or` | Disyunción | Al menos una condición debe cumplirse |
| `not` | Negación | Negación de un hecho |

### Estructura de cada fórmula:

Toda fórmula debe tener **exactamente un operador** (pred, and, or o not).

**Ejemplo de fórmula compuesta:**
```
and(
  pred: circula_por(v, via, derecha),
  pred: tiene_velocidad(v, 60),
  not: pred: es_límite_30(via)
)
```

---

## 3. FLUJO DE TRABAJO PASO A PASO

### Paso 1: Leer el texto_original
Leer completamente el campo `texto_original` del YAML. No confiar en resúmenes ni en apartados anteriores.

### Paso 2: Identificar los hechos atómicos
Desglosar el texto en hechos atómicos independientes. Cada hecho debe ser verificable de forma independiente.

### Paso 3: Mapear a predicados de la base común
Buscar en `docs/predicados-comunes.yaml` el predicado que corresponda a cada hecho atómico. Si no existe, crear uno nuevo siguiendo las reglas de atomicidad.

### Paso 4: Construir fórmulas Z3
Combinar los predicados atómicos usando `and`, `or`, `not` según la lógica jurídica del texto.

### Paso 5: Escribir justificaciones
Cada condición, excepción y valor numérico debe tener una `justificacion` que cite **exactamente** qué fragmento del `texto_original` lo respalda.

### Paso 6: Asignar estado y hipotesis
- `estado_revision`: siempre "propuesta" (pendiente de validación humana)
- `hipotesis.estado`: siempre "propuesta"

---

## 3. REGLAS POR TIPO DE DISPOSICIÓN

### 3.1 Obligaciones
- Supuesto: condición que activa la obligación
- Condiciones: requisitos que deben cumplirse para que la obligación aplique
- Consecuencia: acción que el sujeto obligado debe realizar
- Modalidad: `obligacion`

### 3.2 Prohibiciones
- Supuesto: situación en la que aplica la prohibición
- Condiciones: circunstancias bajo las cuales está prohibido
- Excepciones: casos en los que la prohibición no aplica (usar `not`)
- Consecuencia: acción prohibida
- Modalidad: `prohibicion`

### 3.3 Permisos
- Supuesto: situación en la que aplica el permiso
- Condiciones: requisitos para que el permiso sea válido
- Consecuencia: acción que está permitida
- Modalidad: `permiso`

### 3.4 Facultades
- Similar a permisos, pero indica que el sujeto tiene la opción de actuar o no
- Modalidad: `facultad`

### 3.5 Exenciones
- Similar a prohibiciones con excepción incorporada
- Modalidad: `exencion`

---

## 4. REGLAS ESPECÍFICAS

### 4.1 Valores numéricos
Los valores numéricos SIEMPRE van como argumentos independientes del predicado, nunca como strings:

```
❌ MAL: {"pred": "tiene_velocidad", "args": ["40 km/h"]}
✅ BIEN: {"pred": "tiene_velocidad", "args": ["vehiculo_1", 40]}
```

### 4.2 Excepciones
Toda excepción ("salvo que", "excepto cuando", "no aplica cuando") se modela como:
- Fórmula `not` independiente, o
- Condición negada en el supuesto

### 4.3 Alternativas
Toda alternativa ("o bien X o bien Y", "salvo X, salvo Y") se modela como `or`.

### 4.4 Condiciones temporales/espaciales
"Cuando exista señalización", "fuera de poblado", "en calzada" → predicados independientes como condiciones.

### 4.5 Modalidades deónticas
- "deberá", "debe", "está obligado a" → `obligacion`
- "no podrá", "está prohibido", "no se permite" → `prohibicion`
- "podrá", "se permite", "está autorizado" → `permiso`
- "podrá optar por" → `facultad`
- "quedan exentos de" → `exencion`

---

## 5. IDENTIFICADORES (IDs)

Formato: `ES-RD-1428-2003:art-aXX` o `ES-RD-1428-2003:art-aXX-apY`

- `aXX` = número de artículo
- `apY` = número de apartado (opcional)
- Para anexos: `ES-RD-1428-2003:anexo-II-art-aXX`

### Ejemplos:
- Artículo 5, apartado 2: `ES-RD-1428-2003:art-a5-ap2`
- Anexo II, Artículo 3: `ES-RD-1428-2003:anexo-II-art-a3`

---

## 6. REGLAS DE DATOS Y TRAZABILIDAD

### 6.1 Campos obligatorios
Todo YAML debe contener:
- `id`: identificador estable
- `naturaleza`: siempre "norma"
- `norma`: ficha de la norma (id, título, rango, etc.)
- `unidad`: "articulo", "apartado", "letra", etc.
- `texto_original`: transcripción literal del BOE
- `version`: versión de la norma
- `sujeto`: sujeto de la disposición
- `supuesto`: supuesto con fórmula Z3
- `condiciones`: array de condiciones con fórmulas Z3
- `consecuencia`: consecuencia con fórmula Z3
- `modalidad`: obligacion/prohibicion/permiso/ninguna
- `excepciones`: array de excepciones con fórmulas Z3
- `hipotesis`: array con estado "propuesta"
- `estado_revision`: "propuesta"
- `trazabilidad`: fuente, URL, fecha, hash SHA-256 del texto

### 6.2 Trazabilidad
Todo registro debe incluir:
- `estado_revision` y `trazabilidad`
- Hash SHA-256 del texto original del BOE
- URL de consulta del BOE
- Fecha de consulta
- Fragmento del texto consultado

---

## 7. REGLAS DE CODIFICACIÓN Y FORMATO

### 7.1 Archivos YAML
- Codificación: UTF-8 sin BOM
- Saltos de línea: LF (`\n`), nunca CRLF
- No editar a mano; regenerar desde scripts
- Validar contra `docs/esquema/disposicion.schema.json`

### 7.2 Archivos JSON (formalizaciones)
- Codificación: UTF-8 sin BOM
- Estructura según el esquema definido arriba
- Validar como JSON válido

### 7.3 Base común de predicados
- Archivo: `docs/predicados-comunes.yaml`
- Todo predicado usado debe estar registrado
- Cada predicado nuevo debe documentarse con descripción, args y dominio

---

## 8. REGLAS DE GIT Y COMMITS

### 8.1 Rama de trabajo
- Rama: `feature/formalizar-rgc-z3`
- Commits regulares, no un único commit final
- Prefijo: `feat:` o `feat(corpus):`

### 8.2 Git Flow
- Desde Etapa 1: Git Flow (`main`, `develop`, `feature/*`, `release/*`, `hotfix/*`)
- No merge directo a `main`
- `feature finish` → merge a `develop`
- `release start` → preparar release

---

## 9. INVARIANTES (NO SE NEGOCIAN)

1. **No inventar texto jurídico.** Si falta, usar `[texto pendiente de aportación/verificación contra BOE]`.
2. **Trazabilidad completa.** Texto → interpretación → formalización → resultado → validación humana.
3. **No declarar invalidez, nulidad ni derogación.** Los resultados son alertas de revisión.
4. **Jerarquía desde el inicio.** Se modela y se analiza desde la primera fase.
5. **Cinco categorías de conflicto:** `C1`–`C5`. No colapsar en «conflicto sí/no».
6. **ARCI no es norma.** No atribuir rango ni usar como fundamento autónomo.
7. **Dos fechas.** Distinguir fecha de corte del ordenamiento y fecha de comisión de los hechos.
8. **No concluir por similitud textual.** La redundancia se demuestra comparando consecuencias.
9. **No resolver por parejas.** El análisis es global.
10. **Hipótesis explícitas.** Toda interpretación se registra con identificador y estado.
11. **Resultados `unknown`.** No presentar como `sat` ni como `unsat`.
12. **La IA propone; el humano valida.** Ninguna propuesta entra directamente en la base formal.

---

## 10. DEFINICIÓN DE «HECHO FORMALIZADO»

Un hecho está formalizado cuando cumple TODOS los criterios:
- [ ] Requisito y criterio de aceptación cubiertos
- [ ] Tests positivos, negativos y límite
- [ ] Lint y tipado (mypy, ruff)
- [ ] Esquemas JSON/YAML validados
- [ ] Enlaces de documentación correctos
- [ ] Documentación y estado actualizados
- [ ] Supuestos e hipótesis registrados
- [ ] Trazabilidad texto → fórmula → resultado
- [ ] Sin lenguaje de invalidez
- [ ] Commit realizado

---

## 11. CÓMO AÑADIR UN NUEVO PREDICADO

1. Verificar que no existe ya un predicado con el mismo significado en `docs/predicados-comunes.yaml`
2. Añadir el predicado al archivo YAML con:
   - `pred`: nombre atómico (sustantivo/adjetivo)
   - `descripcion`: significado jurídico/fáctico
   - `args`: lista de argumentos con nombre, tipo y descripción
   - `numerico`: true si tiene argumentos numéricos
   - `dominio`: artículos donde se usa
3. Usar el nuevo predicado en las formalizaciones
4. Documentar en `justificacion` por qué se necesitaba el nuevo predicado

---

Este documento es la referencia única para todas las formalizaciones Z3 del RD 1428/2003. Cualquier duda debe resolverse consultando este documento o preguntando al humano antes de proceder.
