# 04 · Motores de verificación

Los motores son independientes entre sí y comparten una única base formal. Cada uno formula preguntas precisas y devuelve evidencia, no opiniones.

## 0. Notación común

| Símbolo | Significado |
|---|---|
| `F` | Base formal: reglas + axiomas de dominio + axiomas de puente + jerarquía + hechos |
| `F_r` | `F` sin la disposición `r` |
| `A_r(s)` | La disposición `r` es aplicable en la situación `s` |
| `K_r(s)` | Consecuencia deóntica de `r` en `s` |
| `Q` | Universo finito de consultas `(situación, modalidad, acción)` |
| `Perfil(S)` | `{ q ∈ Q : S ⊨ q }` |

`Perfil` mide **consecuencias normativas**, no satisfacibilidad. Dos modelos pueden ser satisfacibles y aun así diferir en lo que obligan, prohíben o permiten.

> Todas las comprobaciones se realizan bajo las hipótesis registradas y el vocabulario versionado. El resultado es relativo a `F`, `Q` y la fecha de corte.

## 1. Módulo A · Consistencia global

**Pregunta:** ¿existe algún escenario en el que las disposiciones aplicables produzcan consecuencias incompatibles?

**Comprobaciones**

1. **Satisfacibilidad global:** `SAT(F)`. Si es `UNSAT`, el modelo completo es inconsistente.
2. **Conflictos no resueltos:** aunque `F` sea satisfacible, puede haber situaciones con reglas aplicables y consecuencias contrarias sin prevalencia declarada:

```text
SAT( A_r(s) ∧ A_t(s) ∧ contrarias(K_r, K_t) ∧ ¬prevalece(r, t) ∧ ¬prevalece(t, r) )
```

3. **Conflictos resueltos:** si existe prevalencia, se registran como información (conflicto aparente resuelto por jerarquía, especialidad o temporalidad), no como defecto.

**Técnica Z3**

- Asserts nombrados con `assert_and_track` para obtener *unsat cores*.
- Si el core incluye axiomas de dominio, separar la causa: ¿regla contra regla o regla contra definición?
- Cuando los cuantificadores impiden cores fiables, usar subconjuntos maximales satisfacibles (MSS) para localizar sospechosos.
- Extraer el modelo y traducirlo a un escenario legible.

**Salida**

- Conjunto mínimo de disposiciones implicadas.
- Escenario contraejemplo con hechos concretos.
- Tipo: `conflicto_global`, `conflicto_no_resuelto`, `conflicto_resuelto`.
- Fórmulas y axiomas usados.

**Límites**

- Un `UNSAT` puede deberse a una formalización errónea, no a la norma. El informe debe permitir distinguirlo.
- Los cores no son únicos. Se reporta uno minimal y se advierte.

## 2. Módulo B · Redundancia normativa

**Pregunta:** ¿qué aporta cada disposición al sistema completo?

**Definiciones**

```text
Cons(r)   = { q ∈ Q : F ⊨ (A_r → q) }          # contenido normativo propio de r
Aporte(r) = Perfil(F) Δ Perfil(F_r)              # diferencia de consecuencias al eliminar r
```

Se usa diferencia simétrica porque la retirada de una regla puede **añadir** consecuencias cuando había una excepción o una prevalencia que desplazaba a otra regla. El sistema no es necesariamente monótono.

**Clasificación**

| Clase | Criterio | Lectura |
|---|---|---|
| Redundancia lógica total | `Aporte(r) = ∅` | Eliminar `r` no cambia ninguna consecuencia en `Q` |
| Redundancia parcial | `Aporte(r) ≠ ∅` pero `Aporte(r) ⊊ Cons(r)` | Parte del contenido de `r` ya está cubierta |
| Equivalencia normativa | `Cons(r) = Cons(t)` para `r ≠ t` | Dos disposiciones expresan el mismo contenido en `Q` |
| Inclusión lógica | `Cons(r) ⊆ Perfil(F_r)` | Todo lo que exige `r` ya se deriva del resto |
| Reiteración textual | Similitud alta sin relación lógica | Observación, nunca conclusión de redundancia |

**Procedimiento**

1. Calcular `Perfil(F)` una vez.
2. Para cada `r`, calcular `Perfil(F_r)` de forma incremental (`push`/`pop`).
3. Calcular `Aporte(r)`.
4. Ordenar por tamaño del aporte y analizar primero los candidatos a redundancia total.
5. Contrastar con la función jurídica declarada de la disposición.

**Advertencia obligatoria**

Una disposición lógicamente implicada puede cumplir una función jurídica insustituible: publicidad, competencia, remisión, régimen sancionador, interpretación o garantía. Por eso:

- el motor informa de **redundancia lógica**, no de disposición innecesaria;
- el informe incluye un campo de función jurídica;
- la calificación final es humana.

**Límites**

- El resultado es relativo a `Q`. Un `Q` pobre produce supuestas redundancias.
- Las equivalencias dependen de los axiomas de puente activados.
- La ausencia de aporte en `Q` no demuestra ausencia de aporte jurídico.

## 3. Módulo C · Disposiciones inoperantes

**Pregunta:** ¿existe alguna situación que active la disposición y permita observar su consecuencia?

**Comprobaciones**

| Código | Prueba | Interpretación |
|---|---|---|
| C1 | `UNSAT(A_r)` | Supuesto y excepciones se contradicen: nunca aplicable |
| C2 | `UNSAT(F ∧ A_r)` | El resto del modelo impide su activación |
| C3 | `UNSAT(supuesto_r ∧ ¬excepcion_r)` | Las excepciones absorben por completo la regla |
| C4 | `¬∃ s ∈ Q : A_r(s)` | Sin escenario de activación en el universo `Q` |
| C5 | `A_r` aplicable pero siempre desplazada por prevalencia | Regla sistemáticamente vencida (categoría distinta) |

**Distinciones**

- **Imposibilidad formal:** C1–C3. Es un hallazgo fuerte.
- **Carencia de escenario:** C4. Puede ser un defecto del modelo o del catálogo `Q`.
- **Desplazamiento sistemático:** C5. No es inoperancia lógica; es irrelevancia práctica bajo las prioridades declaradas.

**Salida**

- Código de la comprobación.
- Explicación de la contradicción o del vacío.
- Si procede, propuesta de escenario que la activaría.
- Marca de `revisar_modelo` cuando la causa probable es la formalización.

## 4. Módulo D · Implicaciones normativas

**Pregunta:** ¿qué consecuencias se derivan necesariamente de otras disposiciones?

**Individual**

```text
F_r ⊨ (A_r → K_r)
```

Si se cumple, el contenido de `r` ya se sigue del resto. Es un dato para redundancia, pero también una relación jurídica relevante.

**Colectiva**

Para un conjunto `C`:

```text
F_C ⊨ ⋀_{r ∈ C} (A_r → K_r)
```

No se enumeran todos los subconjuntos. Se buscan candidatos con:

- *unsat cores* de `F ∧ ¬K`;
- *minimal unsatisfiable subsets* para identificar el soporte mínimo;
- análisis de contribución (Módulo B) para priorizar.

**Salida**

- Grafo dirigido `soporte → consecuencia`.
- Fuerza: individual, colectiva, condicionada a hipótesis.
- Conjunto mínimo de soporte cuando se pueda determinar.
- Distinción entre implicación lógica y mera consecuencia textual.

## 5. Módulo E · Cobertura normativa

**Pregunta:** dentro del universo de situaciones definido, ¿qué supuestos quedan sin consecuencia normativa?

**Universo**

`U` se construye con:

1. escenarios curatoriales del bloque temático;
2. combinaciones t-wise de predicados relevantes;
3. escenarios límite derivados de las guardas.

**Comprobación**

```text
cubierto(s) ↔ ∃ r ∈ F : A_r(s) ∧ K_r(s) ≠ ∅
laguna(s)   ↔ ¬cubierto(s)
```

**Clasificación de lagunas**

| Tipo | Criterio | Acción |
|---|---|---|
| Laguna del modelo | Falta un predicado, un escenario o una formalización | Completar el modelo |
| Laguna formal relativa | `U` contiene un supuesto que ninguna regla alcanza | Reportar como hallazgo condicionado |
| Posible laguna jurídica | El vocabulario es completo y el vacío persiste | Alerta para revisión jurídica, nunca declaración |

**Métricas**

- Cobertura por bloque: `|cubiertos| / |U|`.
- Cobertura por modalidad.
- Escenarios sin sujeto, sin condición o sin consecuencia.

**Límite**

La cobertura es siempre relativa a `U`. Un 100 % no demuestra que la ley regule todo; solo que el modelo lo hace en el universo probado.

## 6. Módulo F · Jerarquía normativa

**Pregunta:** ¿hay tensiones entre la norma legal y la reglamentaria que merezcan revisión?

**Relaciones modeladas**

- `rango(r)`: legal o reglamentario.
- `desarrolla(reglamento, ley)`.
- `habilita(ley, materia)`.
- `materia(r)`.
- `especial(r1, r2)`, `prevalece(r1, r2)`, `vigente(r, t)`.

**Comprobaciones**

| Código | Prueba | Alerta |
|---|---|---|
| F1 | Reglamento prohíbe u obliga donde la ley permite, sin habilitación | Posible exceso reglamentario |
| F2 | Reglamento añade requisito que restringe un derecho legal | Posible restricción no habilitada |
| F3 | Reglamento regula materia sin habilitación declarada | Posible invasión de reserva |
| F4 | Mandato legal de desarrollo sin reglamento formalizado | Desarrollo pendiente o no localizado |
| F5 | Ley posterior y reglamento anterior incompatibles sin derogación expresa | Tensión temporal |
| F6 | Especialidad aparente entre ley y reglamento | Revisar si la especialidad es válida |

**Reglas de presentación**

- Toda alerta es `alerta_de_revision`, no `invalidez`.
- Se exige indicar la habilitación invocada o su ausencia.
- La jerarquía no se aplica como axioma que borra reglas: se usa para prioridad y para explicar.

## 7. Orquestación del análisis global

```mermaid
flowchart TD
    A["Construir F y Q"] --> B{"¿SAT(F)?"}
    B -- "no" --> C["Core / MSS<br/>diagnóstico de inconsistencia"]
    B -- "sí" --> D["Perfil base"]
    D --> E["Por cada r:<br/>perfil sin r y aporte"]
    E --> F["Inoperancia C1–C5"]
    F --> G["Implicaciones individuales"]
    G --> H["Implicaciones colectivas<br/>guiadas por cores"]
    H --> I["Cobertura sobre U"]
    I --> J["Jerarquía F1–F6"]
    C --> K["Informe"]
    J --> K
```

**Pseudocódigo**

```python
F, Q = construir_base(corpus, fecha, vocabulario)
if not sat(F):
    diagnostico = explicar_inconsistencia(F)   # core / MSS
    return informe(diagnostico)

perfil_base = perfil(F, Q)
for r in reglas_ordenadas(F):
    perfil_sin_r = perfil(F - {r}, Q)          # push/pop incremental
    aporte[r] = diferencia_simetrica(perfil_base, perfil_sin_r)

inoperantes = comprobar_activabilidad(F, Q)
implicaciones = analizar_implicaciones(F, aporte)
cobertura = analizar_cobertura(F, Q, universo)
jerarquia = analizar_jerarquia(F)

return informe(...)
```

**Optimizaciones**

- Un único solver con `push`/`pop`; no recrear la base.
- Caché de consultas por hash de subconjunto y fecha.
- Orden determinista de reglas y consultas.
- Presupuesto de consultas y tiempo por motor.
- Solo analizar implicaciones colectivas de conjuntos candidatos, no de todos los subconjuntos.

**Complejidad**

El perfil por disposición cuesta `O(|Q|)` consultas; el pipeline completo es `O(n · |Q|)`, no `O(n²)` comparaciones. `n` es el número de disposiciones y `|Q|` el tamaño del universo. Ambos se miden y se acotan.

## 8. Criterios de aceptación por motor

| Motor | Test positivo | Test negativo | Caso límite |
|---|---|---|---|
| A | Dos reglas contradictorias con contraejemplo | Sistema consistente sin hallazgos | Conflicto resuelto por jerarquía |
| B | Regla duplicada detectada como total | Regla con aporte único no marcada | Excepción que hace no monótona la retirada |
| C | Regla con condiciones imposibles | Regla activable | Regla sin escenario en `Q` |
| D | Implicación individual conocida | Implicación inexistente | Soporte colectivo mínimo |
| E | Escenario sin cobertura | Universo completamente cubierto | Laguna por predicado ausente |
| F | Exceso reglamentario sembrado | Desarrollo conforme | Diferencia ley/reglamento que no es conflicto |
