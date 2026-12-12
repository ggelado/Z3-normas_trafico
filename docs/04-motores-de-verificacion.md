# 04 · Motores de verificación

Los motores son independientes entre sí y comparten una única base formal. Cada uno formula preguntas precisas y devuelve evidencia, no opiniones. La jerarquía se analiza desde el inicio; la ARCI se contrasta, nunca se usa como norma.

## 0. Notación y mapa de motores

| Símbolo | Significado |
|---|---|
| `F` | Base formal: reglas + axiomas + jerarquía + supletoriedad + temporalidad + hechos |
| `F_r` | `F` sin la disposición `r` |
| `A_r(s)` | La disposición `r` es aplicable en la situación `s` |
| `K_r(s)` | Consecuencia deóntica de `r` en `s` |
| `Q` | Universo finito de consultas `(situación, modalidad, acción)` |
| `Perfil(S)` | `{ q ∈ Q : S ⊨ q }` |

| Grupo | Motores | Función |
|---|---|---|
| Globales | A · Consistencia, B · Redundancia, C · Inoperancia, D · Implicaciones, E · Cobertura, F · Jerarquía | Coherencia y depuración del sistema |
| Dominio | G · Infracciones y ARCI, H · Procedimiento, I · Conductores | Régimen sancionador y autorizaciones |
| Transversal | T · Temporalidad y remisiones | Versiones, vigencia y referencias |
| Registro | R · Registro normativo | Rango, competencia, reservas y habilitaciones |

`Perfil` mide **consecuencias normativas**, no satisfacibilidad. Dos modelos pueden ser satisfacibles y diferir en lo que obligan, prohíben o permiten.

> Todas las comprobaciones se realizan bajo las hipótesis registradas, el vocabulario versionado y las fechas declaradas. El resultado es relativo a `F`, `Q` y la fecha.

## 1. Módulo A · Consistencia y contradicciones

**Pregunta:** ¿existen disposiciones aplicables con consecuencias incompatibles?

**Comprobaciones**

1. **Satisfacibilidad global:** `SAT(F)`.
2. **Incompatibilidad directa:** existe `s` con dos reglas aplicables y consecuencias contrarias.
3. **Incompatibilidad condicionada:** solo en un subconjunto de escenarios.
4. **Posible conflicto:** indicios sin demostración completa.
5. **Diferencia no contradictoria:** regulación distinta y compatible.
6. **Prevalencia identificada:** existe jerarquía, especialidad, temporalidad o excepción aplicable.

**Taxonomía obligatoria**

| Código | Criterio | Salida |
|---|---|---|
| `C1` | `SAT(A_r ∧ A_t ∧ contrarias(K_r,K_t))` en el mismo supuesto | Contraejemplo |
| `C2` | La anterior solo bajo condiciones adicionales | Contraejemplo + condiciones |
| `C3` | Evidencia parcial; el modelo no demuestra incompatibilidad | Alerta |
| `C4` | Consecuencias compatibles | Diferencia documentada |
| `C5` | Existe `mecanismo_prevalencia` | Hallazgo + explicación del mecanismo |

**Regla de jerarquía:** el motor A no elimina `C1` porque exista una norma superior. Lo clasifica como `C5`, registra el mecanismo y conserva la evidencia. La jerarquía no oculta la incompatibilidad.

**Técnica Z3**

- Asserts nombrados con `assert_and_track` para cores.
- Si el core incluye axiomas de dominio, separar la causa.
- Cuando los cuantificadores impiden cores fiables, usar MSS.
- Extraer el modelo y traducirlo a un escenario legible.

**Salida**

- Categoría `C1`–`C5`.
- Conjunto mínimo de disposiciones implicadas.
- Escenario contraejemplo.
- Mecanismo de prevalencia, si existe, y qué consecuencia tendría.
- Fórmulas y axiomas usados.

**Límites**

- Un `UNSAT` puede deberse a una formalización errónea.
- Los cores no son únicos; se reporta uno minimal.
- La prevalencia identificada no es una calificación jurídica definitiva.

## 2. Módulo B · Redundancia y prueba de eliminación

**Pregunta:** ¿qué aporta cada disposición al sistema completo?

**Definiciones**

```text
Cons(r)   = { q ∈ Q : F ⊨ (A_r → q) }
Aporte(r) = Perfil(F) Δ Perfil(F_r)
```

Se usa diferencia simétrica porque retirar una regla puede **añadir** consecuencias cuando había una excepción o prevalencia que desplazaba a otra regla. El sistema no es necesariamente monótono.

**Clasificación**

| Clase | Criterio | Lectura |
|---|---|---|
| Redundancia lógica total | `Aporte(r) = ∅` | Eliminar `r` no cambia ninguna consecuencia en `Q` |
| Redundancia parcial | `Aporte(r) ≠ ∅` pero `Aporte(r) ⊊ Cons(r)` | Parte del contenido ya está cubierta |
| Equivalencia normativa | `Cons(r) = Cons(t)` | Dos disposiciones expresan el mismo contenido en `Q` |
| Inclusión lógica | `Cons(r) ⊆ Perfil(F_r)` | Todo lo que exige `r` ya se deriva del resto |
| Reiteración textual | Similitud alta sin relación lógica | Observación, nunca conclusión |

**Prueba de eliminación**

1. Analizar el conjunto completo.
2. Retirar virtualmente `r`.
3. Reejecutar.
4. Comparar perfiles.
5. Determinar si cambia alguna consecuencia relevante.

No se compara solo por parejas: se consideran las relaciones entre varias disposiciones.

**Advertencia obligatoria**

Una disposición lógicamente implicada puede cumplir una función jurídica insustituible: publicidad, competencia, remisión, régimen sancionador, interpretación o garantía. El motor informa de **redundancia lógica**; la calificación final es humana.

**Límites**

- El resultado es relativo a `Q`.
- Las equivalencias dependen de los axiomas de puente.
- La ausencia de aporte en `Q` no demuestra ausencia de aporte jurídico.

## 3. Módulo C · Inoperancia e imposibilidad

**Pregunta:** ¿puede activarse la disposición y observarse su consecuencia?

| Código | Prueba | Interpretación |
|---|---|---|
| IN1 | `UNSAT(A_r)` | Supuesto y excepciones se contradicen |
| IN2 | `UNSAT(F ∧ A_r)` | El resto del modelo impide su activación |
| IN3 | `UNSAT(supuesto_r ∧ ¬excepcion_r)` | Las excepciones absorben la regla |
| IN4 | `¬∃ s ∈ Q : A_r(s)` | Sin escenario de activación en `Q` |
| IN5 | Siempre desplazada por prevalencia | Regla sistemáticamente vencida |
| IN6 | `A_r` activable pero `K_r = ∅` | Consecuencia vacía |

**Distinciones**

- **Imposibilidad formal:** IN1–IN3, IN6.
- **Carencia de escenario:** IN4; puede ser defecto del modelo o del catálogo.
- **Desplazamiento sistemático:** IN5; no es inoperancia lógica.

**Resultado inesperado**

El motor puede señalar resultados extraños (`S2`), pero no declarar absurdidad jurídica (`S4`/`S5`). La proporcionalidad y la oportunidad no son propiedades lógicas.

## 4. Módulo D · Implicaciones

**Pregunta:** ¿qué consecuencias se derivan necesariamente de otras?

**Individual**

```text
F_r ⊨ (A_r → K_r)
```

**Colectiva**

```text
F_C ⊨ ⋀_{r ∈ C} (A_r → K_r)
```

No se enumeran todos los subconjuntos. Se buscan candidatos con:

- *unsat cores* de `F ∧ ¬K`;
- *minimal unsatisfiable subsets*;
- análisis de contribución del Módulo B.

**Salida**

- Grafo dirigido `soporte → consecuencia`.
- Fuerza: individual, colectiva, condicionada.
- Conjunto mínimo de soporte cuando se determine.
- Distinción entre implicación lógica y consecuencia textual.

## 5. Módulo E · Cobertura

**Pregunta:** dentro del universo definido, ¿qué supuestos quedan sin consecuencia normativa?

**Universo `U`**

1. escenarios curatoriales;
2. combinaciones t-wise;
3. escenarios límite;
4. escenarios de infracción y procedimiento.

**Comprobación**

```text
cubierto(s) ↔ ∃ r ∈ F : A_r(s) ∧ K_r(s) ≠ ∅
laguna(s)   ↔ ¬cubierto(s)
```

**Clasificación**

| Tipo | Criterio | Acción |
|---|---|---|
| Laguna del modelo | Falta predicado, escenario o formalización | Completar |
| Laguna formal relativa | `U` contiene un supuesto no alcanzado | Reportar condicionado |
| Posible laguna jurídica | Vocabulario completo y vacío persistente | Alerta para revisión |

**Límite:** la cobertura es relativa a `U`. Un 100 % no demuestra que la ley regule todo.

## 6. Módulo F · Jerarquía, desarrollo y supletoriedad

**Pregunta:** ¿cómo se relacionan las normas de distinto rango y qué tensiones aparecen?

**Relaciones modeladas**

- `rango(r)`;
- `desarrolla(reg, ley, materia)`;
- `habilita(ley, materia)`;
- `supletorio(general, especial, materia, fase)`;
- `especial(r1, r2)`;
- `prevalece(r1, r2, fundamento)`;
- `vigente(r, t)`.

**Comprobaciones**

| Código | Prueba | Alerta |
|---|---|---|
| F1 | Reglamento prohíbe u obliga donde la ley permite, sin habilitación | Posible exceso |
| F2 | Reglamento añade requisito que restringe un derecho legal | Posible restricción no habilitada |
| F3 | Reglamento regula materia sin habilitación | Posible invasión de reserva |
| F4 | Mandato legal de desarrollo sin reglamento formalizado | Desarrollo pendiente |
| F5 | Ley posterior y reglamento anterior incompatibles sin derogación expresa | Tensión temporal |
| F6 | Especialidad aparente entre ley y reglamento | Revisar validez de la especialidad |
| F7 | Norma general y especial sin relación de supletoriedad declarada | Cobertura relacional |
| F8 | Prevalencia declarada sin fundamento | Revisar relación |

**Regla de presentación**

- Toda alerta es `alerta_de_revision`, no `invalidez`.
- Se indica la habilitación invocada o su ausencia.
- La jerarquía se usa para clasificar y explicar; no borra reglas ni hallazgos.
- Un reglamento que desarrolla una ley se reporta como desarrollo, aunque introduzca restricciones: se comprueba si están habilitadas.

### 6.1. Módulo R · Registro normativo

El motor F consume el registro descrito en [12 · Registro de jerarquía, rango y competencia](./12-registro-jerarquia-rango-competencia.md). El registro no es un motor de deducción: es una base de fichas y validaciones estructurales.

Aporta a F:

- `tipo_disposicion`, `rango` y `naturaleza_juridica`;
- órgano emisor y competencia;
- fundamento constitucional o legal;
- reservas de ley y de ley orgánica;
- habilitaciones y sus límites;
- relaciones jerárquicas, de desarrollo, supletoriedad y competencia;
- fuente oficial y artículos que justifican la clasificación.

**Alertas específicas**

| Código | Alerta |
|---|---|
| `J1` | Contradicción lógica detectada |
| `J2` | Conflicto normativo aparente |
| `J3` | Posible infracción de jerarquía |
| `J4` | Posible invasión de competencias |
| `J5` | Posible exceso de potestad reglamentaria |
| `J6` | Conflicto que exige interpretación jurídica |

**Reglas**

- Rango y competencia son dimensiones distintas: una norma puede tener rango reglamentario y exceder la competencia de su órgano.
- La ley orgánica no es superior en general a la ordinaria.
- La norma estatal no prevalece automáticamente sobre la autonómica.
- La ARCI no tiene rango.
- Ninguna alerta `J1`–`J6` declara nulidad.

## 7. Módulo G · Infracciones, sanciones y ARCI

**Pregunta:** ¿cada infracción tiene tipificación, calificación, sanción, puntos y código coherentes?

| Código | Comprobación | Prueba |
|---|---|---|
| G1 | Tipificación legal | `∃ d : tipifica(d, conducta)` |
| G2 | Descripción | `conducta_codigo ↔ supuesto_legal` |
| G3 | Condiciones | `condiciones_codigo ↔ condiciones_legales` |
| G4 | Calificación | `calificacion_codigo = calificacion_legal` |
| G5 | Sanción | `sancion_prevista(precepto, sancion)` |
| G6 | Puntos | `fundamento_puntos(precepto, puntos)` |
| G7 | Desarrollo | `desarrolla_valido(reg, ley, materia)` |
| G8 | Código ARCI | `corresponde(codigo, precepto)` |
| G9 | Duplicidades | `¬∃ c' : duplicado(c, c')` |
| G10 | Versión | `version_aplicable(precepto, fecha_hechos)` |

**Implementación**

- G1–G6: validación estructurada + SMT para condiciones y consecuencias.
- G7: motor F.
- G8–G10: validación de correspondencia, duplicidad y versión.
- No todo se reduce a Z3: la correspondencia documental se valida con reglas explícitas y revisión.

**Salida**

- Código ARCI, precepto, versión, conducta, calificación, sanción, puntos.
- Tipo de discrepancia y evidencia.
- `sin_precepto`, `discrepancia`, `revisar` o `valida`.

**Regla:** la ARCI no prevalece sobre la norma. Una discrepancia ARCI–norma se reporta como discrepancia de codificación, no como conflicto normativo.

## 8. Módulo H · Procedimiento sancionador

**Pregunta:** ¿el procedimiento respeta competencia, requisitos, plazos y garantías?

**Modelo**

```text
iniciado → instruido → resuelto → recurrido → ejecutado
```

Cada fase tiene:

- órgano competente;
- actos y requisitos;
- plazos;
- derechos del interesado;
- régimen de nulidad o anulabilidad aplicable.

**Comprobaciones**

| Código | Comprobación |
|---|---|
| H1 | Competencia del órgano sancionador |
| H2 | Competencia del órgano instructor |
| H3 | Iniciación y requisitos de la denuncia |
| H4 | Identificación del responsable |
| H5 | Notificaciones |
| H6 | Cómputo de plazos |
| H7 | Derecho de defensa, alegaciones y prueba |
| H8 | Prescripción y caducidad |
| H9 | Resolución y motivación |
| H10 | Recursos y revisión |
| H11 | Ejecución de sanciones |
| H12 | Norma aplicable por fase (especial vs. supletoria) |

**Relaciones**

RDL 6/2015, RD 320/1994 y Ley 39/2015. El sistema determina qué regulación resulta aplicable en cada fase y cuándo opera la normativa general. No presume que la Ley 39/2015 sustituya al procedimiento especial.

**Salida**

- Fase afectada.
- Norma aplicable y fundamento.
- Incompatibilidad o alerta.
- Evidencia y plazo concreto.

## 9. Módulo I · Conductores y autorizaciones

**Pregunta:** ¿son coherentes los requisitos legales y reglamentarios de las autorizaciones de conducción?

**Modelo de estados**

```text
solicitada → expedida → vigente → prorrogada
                              ↘ suspendida
                              ↘ pérdida de vigencia
                              ↘ nula
```

**Comprobaciones**

| Código | Comprobación |
|---|---|
| I1 | Correspondencia entre requisitos legales y reglamentarios |
| I2 | Condiciones de obtención |
| I3 | Vigencia y prórrogas |
| I4 | Restricciones y adaptaciones |
| I5 | Suspensión y pérdida de vigencia |
| I6 | Nulidad y pérdida de validez |
| I7 | Aptitudes psicofísicas y pruebas |
| I8 | Relación con infracciones y puntos |
| I9 | Consecuencias administrativas |
| I10 | Incompatibilidades entre condiciones |

**Relaciones**

RDL 6/2015, RD 1428/2003, RD 818/2009 y, cuando proceda, normativa europea.

**Salida**

- Estado de la autorización.
- Requisito o condición incompatible.
- Norma de origen y versión.
- Alerta de revisión, nunca declaración de nulidad.

## 10. Módulo T · Temporalidad y remisiones

**Pregunta:** ¿la versión aplicable corresponde a la fecha y las remisiones son válidas?

| Código | Comprobación |
|---|---|
| T1 | `version_aplicable(r, fecha)` existe y es única |
| T2 | Vigencia `[valid_from, valid_to)` correcta |
| T3 | Vacatio legis y entrada en vigor |
| T4 | Derogaciones y desplazamientos |
| T5 | Remisiones a disposiciones vigentes |
| T6 | Remisiones a artículos o apartados existentes |
| T7 | Remisiones desactualizadas o derogadas |
| T8 | Coherencia entre fecha de corte y fecha de hechos |
| T9 | Aplicación temporal en materia sancionadora declarada |
| T10 | Snapshot y versión usados en el informe |

**Dos fechas**

- `fecha_corte`: ordenamiento auditado.
- `fecha_hechos`: fecha de comisión.

Una auditoría puede usar `fecha_corte` para el conjunto y `fecha_hechos` para infracciones y sanciones. Ambas se declaran.

**Salida**

- Disposición y versión aplicable.
- Referencia rota o desactualizada.
- Fecha y norma de referencia.
- Impacto en los motores A–I.

## 11. Correspondencia con las comprobaciones A–L de la Adenda 1

| Código | Comprobación | Dónde se implementa |
|---|---|---|
| A | Consistencia global | A |
| B | Contradicciones entre rangos | A + F |
| C | Contradicciones internas | A |
| D | Redundancias e implicaciones | B + D |
| E | Disposiciones inoperantes | C |
| F | Condiciones imposibles | C |
| G | Correspondencia infracciones–sanciones | G |
| H | Correspondencia ARCI–preceptos | G |
| I | Procedimiento especial vs. general | H + F |
| J | Coherencia temporal | T |
| K | Remisiones incorrectas | T |
| L | Posibles lagunas | E + G + H |

## 12. Orquestación del análisis global

```mermaid
flowchart TD
    A["Construir F, Q y relaciones"] --> B["Jerarquía, supletoriedad y versiones"]
    B --> C{"¿SAT(F)?"}
    C -- "no" --> D["Core / MSS<br/>diagnóstico"]
    C -- "sí" --> E["Perfil base"]
    E --> F["Por cada r:<br/>perfil sin r y aporte"]
    F --> G["Inoperancia"]
    G --> H["Implicaciones"]
    H --> I["Cobertura"]
    I --> J["Infracciones, ARCI,<br/>procedimiento y conductores"]
    J --> K["Temporalidad y remisiones"]
    D --> L["Informe"]
    K --> L
```

**Pseudocódigo**

```python
F, Q, relaciones = construir_base(corpus, fecha_corte, fecha_hechos, vocabulario)
registro = cargar_registro(corpus)                  # R
verificar_registro(registro)                        # R
verificar_relaciones(relaciones, registro)          # F, T
if not sat(F):
    return informe(explicar_inconsistencia(F))      # A

perfil_base = perfil(F, Q)
for r in reglas_ordenadas(F):
    perfil_sin_r = perfil(F - {r}, Q)               # push/pop
    aporte[r] = diferencia_simetrica(perfil_base, perfil_sin_r)

inoperantes = comprobar_activabilidad(F, Q)         # C
implicaciones = analizar_implicaciones(F, aporte)   # D
cobertura = analizar_cobertura(F, Q, universo)      # E
jerarquia = analizar_jerarquia(F, relaciones)       # F
infracciones = auditar_infracciones(F, arci, fecha_hechos)  # G
procedimiento = auditar_procedimiento(F, fecha_hechos)      # H
conductores = auditar_conductores(F)                # I
temporal = auditar_temporalidad(F, fechas)          # T

return informe(...)
```

**Optimizaciones**

- Un único solver con `push`/`pop`.
- Caché por hash de subconjunto, fechas y versión.
- Orden determinista.
- Presupuesto de consultas y tiempo por motor.
- Implicaciones colectivas guiadas por cores, no por enumeración.

**Complejidad**

El perfil por disposición cuesta `O(|Q|)` consultas; el pipeline es `O(n · |Q|)`, no `O(n²)` comparaciones. `n` es el número de disposiciones y `|Q|` el tamaño del universo. Las comprobaciones documentales de ARCI añaden un coste lineal sobre los códigos.

## 13. Criterios de aceptación por motor

| Motor | Test positivo | Test negativo | Caso límite |
|---|---|---|---|
| A | Dos reglas contradictorias con contraejemplo | Sistema consistente | Conflicto con prevalencia (`C5`) |
| B | Regla duplicada detectada como total | Regla con aporte único | Excepción que hace no monótona la retirada |
| C | Condiciones imposibles | Regla activable | Regla sin escenario en `Q` |
| D | Implicación individual conocida | Implicación inexistente | Soporte colectivo mínimo |
| E | Escenario sin cobertura | Universo cubierto | Laguna por predicado ausente |
| F | Exceso reglamentario sembrado | Desarrollo conforme | Diferencia que no es conflicto |
| G | Código ARCI sin precepto | Correspondencia completa | Discrepancia de versión |
| H | Plazo o competencia incompatible | Procedimiento conforme | Norma especial vs. supletoria |
| I | Requisito incompatible | Autorización conforme | Suspensión y pérdida de vigencia |
| T | Referencia derogada | Referencias vigentes | Vacatio legis |
