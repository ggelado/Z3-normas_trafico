# 10 · Objetivo principal y prioridades del proyecto

> **Documento rector.** Recibido el 2026-12-12. Fija la finalidad, el orden de los objetivos y las reglas que deben respetar tanto el diseño como el agente desarrollador. En caso de duda, prevalece sobre las descripciones generales de `00`–`09`; estos documentos se han actualizado para reflejarlo.

## 1. Finalidad del sistema

Desarrollar un sistema de **auditoría automatizada de la normativa española de tráfico y seguridad vial**.

No es un asistente que consulta leyes ni responde preguntas jurídicas. Es un sistema capaz de analizar **conjuntamente** todas las disposiciones incorporadas y detectar:

- defectos de coherencia;
- contradicciones e incompatibilidades;
- redundancias y disposiciones innecesarias;
- reglas inoperantes o imposibles;
- problemas en el régimen sancionador.

El análisis se realiza sobre el conjunto normativo, no mediante una revisión aislada de cada artículo.

## 2. Tres objetivos, en este orden

| Orden | Objetivo | Fase funcional |
|---|---|---|
| 1.º | Detectar contradicciones e incompatibilidades normativas | Fase de coherencia |
| 2.º | Detectar normas absurdas, innecesarias o inoperantes | Fase de depuración |
| 3.º | Auditar el régimen sancionador | Fase sancionadora |

Los tres objetivos se abordan en ese orden de prioridad, pero **la jerarquía normativa se modela desde la primera fase** (ver §3.2). Lo que se difiere es la calificación jurídica definitiva y la resolución interpretativa de los conflictos complejos, no el análisis de rango, competencia, desarrollo o habilitación.

## 3. Primer objetivo · Contradicciones e incompatibilidades

### 3.1. Qué debe detectar

- Dos disposiciones con consecuencias jurídicas incompatibles para un mismo supuesto de hecho.
- Una disposición que ordena una conducta y otra que la prohíbe, cuando ambas son aplicables al mismo sujeto, situación, ámbito y momento temporal.
- Requisitos, condiciones o excepciones incompatibles entre sí.
- Una regla general y otra especial cuya relación no esté correctamente definida.
- Disposiciones que generan resultados contradictorios al aplicarse conjuntamente.
- Contradicciones internas de una misma norma.
- Contradicciones entre disposiciones de normas diferentes.

### 3.2. Regla fundamental: jerarquía desde el principio, sin silenciar la incompatibilidad

La jerarquía normativa se incorpora **desde la primera fase**, no se difiere. El sistema modela desde el inicio:

- rango constitucional, legal, reglamentario, autonómico, local, europeo e internacional;
- relaciones de desarrollo y habilitación;
- competencia del órgano y distribución territorial;
- reservas de ley y de ley orgánica;
- especialidad y temporalidad;
- relaciones de prevalencia declaradas.

Ahora bien, la jerarquía **no se usa para borrar un hallazgo ni para declarar invalidez**. Se usa para clasificar, explicar y, cuando proceda, identificar una prevalencia provisional. El conflicto se documenta siempre, también cuando una norma superior parece imponerse.

El sistema distingue cinco categorías:

| Código | Categoría | Significado |
|---|---|---|
| `C1` | Contradicción lógica directa | Ambas disposiciones son aplicables y sus consecuencias incompatibles en el mismo supuesto |
| `C2` | Incompatibilidad normativa condicionada | La incompatibilidad solo se produce bajo determinadas condiciones o escenarios |
| `C3` | Posible conflicto | Hay indicios de tensión, pero no se demuestra incompatibilidad con el modelo |
| `C4` | Diferencia de regulación no contradictoria | Regulan de forma distinta sin consecuencias incompatibles |
| `C5` | Conflicto con prevalencia identificada | Existe jerarquía, especialidad, temporalidad o excepción aplicable, pero **el hallazgo se conserva y se explica** |

La categoría `C5` no elimina el hallazgo: lo cualifica. El mecanismo se registra como `mecanismo_prevalencia`, con su fundamento, y el informe indica qué consecuencia tendría su aplicación. La calificación jurídica definitiva sigue siendo humana.

Por tanto, la regla no es «no mirar la jerarquía», sino **no dejar que la jerarquía oculte la incompatibilidad**. El motor F se ejecuta desde el principio junto con el motor A.

### 3.3. Evidencia mínima de un hallazgo de contradicción

1. Artículos, apartados y fragmentos concretos.
2. Explicación de por qué existe la incompatibilidad.
3. Supuesto práctico o contraejemplo que lo demuestre.
4. Hipótesis interpretativas utilizadas.
5. Escenario concreto, si existe.
6. Rango, relación de desarrollo o habilitación y mecanismo de prevalencia, si concurre.

El sistema no debe inventar contradicciones ni considerar incompatible cualquier diferencia de redacción.

### 3.4. Tratamiento de la jerarquía

La jerarquía interviene en tres planos distintos, que no deben confundirse:

| Plano | Uso | Límite |
|---|---|---|
| Modelo | Declarar rango, desarrollo, habilitación y especialidad | No sustituye la interpretación |
| Detección | Clasificar el conflicto y localizar la norma prevalente | No elimina el hallazgo |
| Informe | Explicar la prevalencia y sus consecuencias | No declara invalidez |

Un reglamento que contradice una ley se reporta como conflicto jerárquico aunque la ley prevalezca. Un reglamento que desarrolla una habilitación se reporta como desarrollo, aunque introduzca restricciones: se comprueba si la restricción está habilitada. Una diferencia de regulación entre ley y reglamento no es, por sí sola, contradicción.

## 4. Segundo objetivo · Normas absurdas, innecesarias o inoperantes

### 4.1. Redundancias

- Artículos que repiten íntegramente lo establecido en otros.
- Disposiciones cuyo contenido está completamente incluido en otra.
- Normas que reproducen una regla existente sin añadir ninguna consecuencia jurídica.
- Disposiciones parcialmente redundantes.
- Reglas redactadas de forma distinta que producen exactamente los mismos efectos jurídicos.

### 4.2. Normas innecesarias

- Disposiciones que no aportan ninguna consecuencia jurídica adicional.
- Artículos cuya eliminación no modifica los resultados normativos del sistema.
- Reglas sin función identificable dentro del conjunto.
- Disposiciones vaciadas de contenido efectivo por modificaciones o regulaciones posteriores.

### 4.3. Normas inoperantes o imposibles

- Requisitos imposibles de cumplir simultáneamente.
- Supuestos de hecho que no pueden darse en el modelo.
- Reglas que nunca pueden activarse.
- Excepciones que hacen imposible la regla general.
- Condiciones mutuamente excluyentes.
- Consecuencias sin supuesto real de aplicación.

### 4.4. Normas aparentemente absurdas

El sistema puede señalar resultados ilógicos, desproporcionados o incoherentes, pero **no declara que una norma es jurídicamente absurda** solo porque el resultado parezca extraño.

Debe distinguir:

| Código | Categoría | Tratamiento |
|---|---|---|
| `S1` | Imposibilidad lógica demostrable | Hallazgo formal |
| `S2` | Resultado normativo inesperado | Alerta condicionada |
| `S3` | Redundancia o falta de utilidad aparente | Relación lógica + revisión |
| `S4` | Posible incoherencia con la finalidad de la regulación | Requiere interpretación jurídica |
| `S5` | Cuestión que necesita valoración humana | No concluyente |

La proporcionalidad o la oportunidad de una norma no son propiedades lógicas: no se demuestran con Z3.

### 4.5. Prueba de eliminación

Procedimiento obligatorio para evaluar necesidad:

1. Analizar el conjunto normativo completo.
2. Retirar virtualmente una disposición.
3. Reejecutar el análisis.
4. Comparar los resultados.
5. Determinar si la eliminación cambia alguna consecuencia normativa relevante.

No basta con comparar artículos por parejas: deben considerarse las relaciones entre varias disposiciones simultáneamente. La prueba de eliminación se implementa en el Módulo B y se apoya en el perfil de consecuencias (`Q`).

## 5. Tercer objetivo · Auditoría del régimen sancionador

### 5.1. Comprobaciones

- Cada conducta sancionada tiene base normativa identificable.
- La conducta está correctamente tipificada.
- La calificación es coherente con la normativa aplicable.
- La sanción prevista corresponde a la infracción.
- No hay sanciones contradictorias para un mismo supuesto.
- No hay duplicidades sancionadoras injustificadas.
- Agravantes, atenuantes y excepciones están contempladas.
- Las sanciones accesorias y la detracción de puntos tienen fundamento normativo.
- Competencia, procedimiento y prescripción son coherentes con el régimen sancionador.
- Las modificaciones se aplican según la fecha de comisión de los hechos y las reglas de aplicación temporal.

### 5.2. ARCI

La Relación Codificada de Infracciones (ARCI) es un instrumento de contraste y codificación, **nunca una norma jurídica** con capacidad para modificar o sustituir una disposición legal o reglamentaria.

Cada código ARCI se vincula con:

- la conducta descrita;
- el precepto que la fundamenta;
- la calificación jurídica;
- la sanción aplicable;
- los puntos, si procede;
- la versión normativa y la fecha de vigencia utilizadas.

El sistema detecta códigos sin correspondencia, descripciones incorrectas y discrepancias entre la codificación administrativa y la norma vigente.

## 6. Metodología técnica

### 6.1. Cinco niveles separados

```mermaid
flowchart LR
    T["1. Texto normativo original"] --> I["2. Interpretación jurídica propuesta"]
    I --> F["3. Formalización lógica"]
    F --> R["4. Resultado del análisis automatizado"]
    R --> H["5. Validación humana"]
    H -. "revisión" .-> I
```

No se confunde el texto de una norma con su formalización. La formalización conserva trazabilidad hasta artículo, apartado, letra y versión.

### 6.2. Base común y consultas globales

Todas las disposiciones formalizadas y validadas se incorporan a una base de conocimiento común. El sistema ejecuta consultas globales sin que el usuario seleccione pares de artículos.

Debe estudiar las relaciones entre todas las disposiciones y buscar automáticamente:

- contradicciones;
- incompatibilidades;
- redundancias;
- implicaciones;
- reglas inoperantes;
- condiciones imposibles;
- consecuencias duplicadas;
- problemas de cobertura y coherencia.

### 6.3. Tecnología subordinada a los objetivos

La selección de motor de razonamiento y verificación formal se subordina a estos objetivos, no al revés. Z3 es el motor inicial; Prolog y Lean se valoran más adelante.

## 7. Reglas que debe respetar el agente

1. No inventar el contenido de ninguna disposición.
2. No dar por vigente una redacción sin comprobar su versión temporal.
3. No confundir una contradicción lógica con un conflicto jurídico de jerarquía.
4. No resolver automáticamente los conflictos mediante jerarquía, especialidad o temporalidad durante la primera fase.
5. No considerar redundantes dos artículos por usar expresiones parecidas.
6. No declarar innecesaria una disposición sin comprobar qué consecuencias desaparecen al retirarla.
7. No confundir ausencia de aplicación conocida con imposibilidad de aplicación.
8. No emitir conclusiones definitivas de nulidad, derogación o invalidez a partir de un resultado lógico.
9. Señalar expresamente las hipótesis interpretativas necesarias.
10. Si una regla no puede formalizarse con seguridad, señalarlo y pedir revisión en lugar de inventar una interpretación.

## 8. Resultado esperado

El informe de auditoría incluye:

1. Contradicciones detectadas.
2. Incompatibilidades condicionadas.
3. Redundancias totales y parciales.
4. Disposiciones aparentemente innecesarias.
5. Disposiciones inoperantes o imposibles.
6. Posibles incoherencias o resultados absurdos.
7. Auditoría de infracciones y sanciones.
8. Artículos y apartados afectados.
9. Fragmentos originales.
10. Formalización lógica utilizada.
11. Explicación del razonamiento.
12. Ejemplo o contraejemplo.
13. Grado de certeza y necesidad de revisión jurídica.

El informe diferencia defectos demostrados formalmente de alertas que requieren interpretación jurídica.

## 9. Prioridad y secuencia

La prioridad absoluta es la **fiabilidad, la trazabilidad y la capacidad de analizar globalmente** el conjunto normativo.

| Fase funcional | Contenido | Se amplía después a |
|---|---|---|
| 1. Coherencia | Contradicciones, incompatibilidades y **análisis de jerarquía desde el inicio** | — |
| 2. Depuración | Redundancia, necesidad, inoperancia, resultados inesperados | — |
| 3. Sanción | Tipificación, calificación, sanción, puntos, ARCI | — |
| 4. Interpretación avanzada | Casos dudosos, calificación jurídica y resolución de conflictos complejos | Solo tras validar 1–3 |

La jerarquía se trata desde la fase 1. Lo que se difiere es la **calificación jurídica definitiva** y los casos que requieren interpretación, no el análisis de rango, desarrollo, habilitación o especialidad.

No se empieza construyendo un sistema excesivamente complejo ni incorporando todas las ramas del Derecho.

## 10. Criterios de aceptación de la fase de coherencia

- Todo hallazgo indica artículos, apartados, fragmentos y versión.
- Toda contradicción directa tiene contraejemplo reconstruible.
- Ninguna contradicción se oculta invocando jerarquía.
- Todo conflicto ley/reglamento se analiza también desde la jerarquía y la habilitación.
- Las diferencias no contradictorias se clasifican como tales.
- Los falsos positivos se miden y se revisan.
- El informe distingue `C1`–`C5`, el mecanismo de prevalencia y el grado de certeza.

## 11. Relación con el resto de la documentación

- [11 · Adenda 1](./11-adenda-1-corpus-ampliado.md): corpus y módulos adicionales.
- [03 · Modelo formal](./03-modelo-formal.md): cómo se representa la detección sin resolución.
- [04 · Motores](./04-motores-de-verificacion.md): módulos y taxonomías.
- [05 · Informes](./05-informes.md): clasificación y lenguaje.
- [07 · Plan de ejecución](./07-plan-de-ejecucion.md): secuencia por prioridades.
