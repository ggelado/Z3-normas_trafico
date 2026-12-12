# 07 · Plan de ejecución

El plan ordena el trabajo en etapas con entregables, criterios de salida y puertas de decisión. La prioridad funcional es: **coherencia → depuración → sanción**, con la jerarquía analizada desde el inicio.

> **Regla maestra:** no se construye toda la aplicación de una vez. Primero arquitectura, representación formal y prototipo; después cada motor por separado; solo entonces se amplía el corpus.

## 0. Resumen

| Etapa | Contenido | Tamaño | Depende de | Puerta |
|---|---|---|---|---|
| 0 | Documentación y decisiones iniciales | S | — | — |
| 1 | Entorno Python + Z3 y prototipo | M | 0 | G1 |
| 2 | Corpus: 5 normas + ARCI | L | 1 | G1 |
| 3 | Esquema, vocabulario y registro R | L | 1 | G2 |
| 4 | Bloque piloto integrado | L | 2, 3 | G2 |
| 5 | Motores A–I, R y T | XL | 4 | G3 |
| 6 | Análisis global del piloto | M | 5 | G3 |
| 7 | Evaluación y corrección | M | 6 | G4 |
| 8 | Extensión al corpus completo | XL | 7 | G5 |
| 9 | Valoración de Prolog y Lean | S | 8 | G5 |

Tamaño relativo: S (días), M (semanas), L (varias semanas), XL (fase completa). No son estimaciones de calendario.

## Etapa 0 · Documentación y decisiones iniciales

**Estado:** completada.

**Entregables**

- Visión, alcance, arquitectura y fases.
- Objetivo principal y prioridades.
- Adenda 1: corpus y módulos sancionadores.
- Registro de jerarquía, rango y competencia.
- Fundamentos de jerarquía normativa.
- Modelo formal, motores, informes y rigor.
- Plan de ejecución, glosario e instrucciones.
- Flujo Git Flow (documentado; se activa en la Etapa 1).
- ADR iniciales.
- Plantillas y esquemas de norma, disposición e infracción validados.
- `AGENTS.md` de raíz y de documentación.

**Criterio de salida**

- El conjunto documental es coherente y permite empezar a codificar sin decisiones estructurales abiertas.

## Etapa 1 · Entorno Python + Z3 y prototipo

**Objetivo:** demostrar que la representación funciona en Z3 con un conjunto mínimo.

**Tareas**

1. Crear el esqueleto del repositorio y el entorno (Python, `z3-solver`, `pydantic`, `pytest`, `ruff`, `mypy`).
2. Implementar el modelo mínimo de disposición, infracción y ficha R.
3. Traducir 5–10 disposiciones sintéticas a Z3.
4. Implementar un comando `check` que detecte:
   - una contradicción directa y una con prevalencia (`C1`/`C5`);
   - una redundancia por eliminación;
   - una implicación;
   - una discrepancia ARCI simple;
   - una referencia temporal inválida.
5. Medir tiempos y documentar la codificación.
6. Validar o corregir el ADR de representación deóntica y el de jerarquía.

**Entregables**

- Repositorio ejecutable.
- Prototipo con tests verdes.
- Informe breve de codificación y límites.

**Criterio de salida (G1)**

- Los defectos sembrados se detectan con evidencia.
- El modelo es determinista y reproducible.
- No hay decisiones de representación sin documentar.

## Etapa 2 · Corpus: cinco normas y ARCI

**Objetivo:** disponer de las fuentes estructuradas y versionadas.

**Tareas**

1. Recibir y almacenar los textos que aporte el usuario, con hash y manifiesto.
2. Verificar literalidad contra el BOE antes de procesar.
3. Parsear la estructura completa de las cinco normas.
4. Normalizar la ARCI con versión, fecha y código.
5. Extraer y resolver referencias cruzadas.
6. Registrar versiones y fechas de vigencia.
7. Verificar una muestra contra el BOE.

**Entregables**

- Corpus normalizado.
- ARCI normalizada.
- Parser con fixtures.
- Manifiesto de fuentes.
- Informe de cobertura estructural.

**Criterio de salida**

- Estructura completa detectada.
- Muestra literal validada.
- Referencias no resueltas cuantificadas.
- La ARCI conserva versión y fecha.

> Los textos no se descargan ni se generan por iniciativa del agente. La Etapa 2 no se inicia hasta que el usuario los aporte.

## Etapa 3 · Esquema, vocabulario y registro R

**Objetivo:** fijar el lenguaje y la capa jurídica con la que se formaliza el piloto.

**Tareas**

1. Implementar los JSON Schemas y modelos `pydantic` de disposición, infracción y norma.
2. Definir sorts, predicados, acciones y constantes.
3. Definir axiomas de dominio y de puente.
4. Construir las fichas R de las cinco normas y de la ARCI.
5. Registrar competencias, reservas, habilitaciones y relaciones.
6. Diseñar el registro de hipótesis y el flujo de revisión.
7. Seleccionar el bloque piloto integrado.

**Entregables**

- Esquemas validados.
- Vocabulario 0.1.
- Registro R 0.1.
- Guía de formalización.

**Criterio de salida (G2, parte 1)**

- Toda fórmula del piloto puede expresarse con el vocabulario.
- No hay predicados sin definición ni tipos.
- Cada norma tiene ficha R con rango, competencia y fundamento.

## Etapa 4 · Bloque piloto integrado

**Objetivo:** producir un conjunto pequeño, validado por un jurista, que permita probar todos los motores.

**Bloque propuesto: exceso de velocidad**

El bloque atraviesa todo el sistema:

| Fuente | Aporte |
|---|---|
| RDL 6/2015 | Tipificación y sanción |
| RD 1428/2003 | Límites y condiciones de circulación |
| RD 320/1994 | Procedimiento sancionador |
| Ley 39/2015 | Garantías generales y supletoriedad |
| RD 818/2009 | Puntos y efectos sobre la autorización |
| ARCI | Código administrativo correspondiente |

**Tareas**

1. Formalizar 30–50 disposiciones con asistencia de IA.
2. Formalizar 1–3 códigos ARCI y vincularlos a preceptos.
3. Declarar relaciones de desarrollo, supletoriedad y especialidad.
4. Revisar y validar cada formalización.
5. Registrar hipótesis y ambigüedades.
6. Construir la base Z3 y comprobar satisfacibilidad.
7. Ejecutar un expediente sintético completo.

**Entregables**

- Bloque piloto formalizado y validado.
- Registro de hipótesis.
- Base Z3 del piloto.
- Informe de formalización.
- Expediente sintético de referencia.

**Criterio de salida (G2)**

- 100 % de las disposiciones e infracciones con texto, fórmula y revisor.
- Modelo satisfacible o insatisfacibilidad explicada.
- Correspondencia ARCI validada.
- Aprobación jurídica explícita.

## Etapa 5 · Motores A–I, R y T

**Objetivo:** implementar y probar cada motor por separado, en orden de prioridad.

### 5A · Coherencia (prioridad 1)

- A · Consistencia: `C1`–`C5`, contraejemplos, prevalencia documentada.
- F · Jerarquía: desarrollo, habilitación, especialidad, supletoriedad.
- R · Registro: fichas, competencia, reservas, alertas `J1`–`J6`.
- T · Temporalidad: versiones, remisiones, dos fechas.

### 5B · Depuración (prioridad 2)

- B · Redundancia y prueba de eliminación.
- C · Inoperancia, condiciones imposibles, consecuencias vacías.
- D · Implicaciones individuales y colectivas.
- E · Cobertura y lagunas.

### 5C · Sanción (prioridad 3)

- G · Infracciones, sanciones, puntos y ARCI.
- H · Procedimiento sancionador.
- I · Conductores y autorizaciones.

**Tareas**

1. Implementar cada motor con API común y salida estructurada.
2. Crear fixtures con defectos sembrados.
3. Probar casos positivos, negativos y límite.
4. Medir falsos positivos y negativos.
5. Documentar limitaciones.

**Entregables**

- Motores A–I, R y T.
- Batería de tests.
- Informe de evaluación por motor.

**Criterio de salida (G3)**

- Cada motor detecta sus defectos y no falla en el corpus de control.
- Los resultados incluyen evidencia reconstruible.
- La jerarquía no elimina hallazgos.
- La ARCI no se usa como norma.

## Etapa 6 · Análisis global del piloto

**Objetivo:** ejecutar el pipeline completo con una orden.

**Tareas**

1. Orquestar el pipeline y el bundle de reproducibilidad.
2. Ejecutar sobre el piloto con `fecha_corte` y `fecha_hechos`.
3. Triar hallazgos con revisión jurídica.
4. Ajustar hipótesis y formalizaciones.
5. Medir tiempos y consultas.

**Entregables**

- Primer informe integral del piloto.
- Lista triada de hallazgos.
- Métricas de ejecución.

**Criterio de salida**

- Informe reproducible.
- Hallazgos clasificados correctamente.
- Ningún lenguaje de invalidez.
- Ambas fechas documentadas.

## Etapa 7 · Evaluación de calidad

**Objetivo:** medir la capacidad del sistema antes de escalar.

**Tareas**

1. Sembrar un conjunto ciego de defectos: contradicciones, redundancias, inoperancias, discrepancias ARCI, errores temporales y de procedimiento.
2. Medir precisión y exhaustividad.
3. Analizar falsos positivos y negativos.
4. Revisar formalizaciones con un jurista independiente.
5. Corregir modelo, vocabulario, registro y motores.
6. Fijar umbrales definitivos.

**Entregables**

- Informe de evaluación.
- Registro de correcciones.
- Umbrales definitivos.

**Criterio de salida (G4)**

- Se alcanzan los umbrales acordados.
- Los errores residuales están caracterizados.
- El equipo jurídico considera el piloto útil y comprensible.

## Etapa 8 · Extensión al corpus completo

**Objetivo:** formalizar y analizar el conjunto de las cinco normas y la ARCI.

**Tareas**

1. Ampliar el vocabulario y el registro por bloques.
2. Formalizar progresivamente con revisión.
3. Ejecutar análisis por bloque y global.
4. Optimizar rendimiento y tamaño de `Q`.
5. Mantener cobertura y trazabilidad.

**Entregables**

- Corpus completo formalizado o cobertura declarada.
- Informes integrales.
- Métricas de escalado.

**Criterio de salida (G5)**

- Cobertura declarada y justificada.
- Rendimiento dentro de presupuesto.
- Sin regresiones en los casos de prueba.

## Etapa 9 · Valoración de Prolog y Lean

**Objetivo:** decidir si aportan valor real.

**Criterios**

- ¿Hay reglas que Z3 no exprese con claridad?
- ¿Se necesitan demostraciones de propiedades generales?
- ¿El coste de mantenimiento se justifica?
- ¿Mejora la explicabilidad?

**Entregables**

- Informe de viabilidad.
- Prototipo acotado, si procede.
- ADR de decisión.

**Criterio de salida**

- Decisión motivada: adoptar, posponer o descartar.

## Puertas de decisión

| Puerta | Después de | Pregunta | Si falla |
|---|---|---|---|
| G1 | Etapa 1 | ¿La representación funciona y detecta defectos? | Rediseñar codificación antes de seguir |
| G2 | Etapa 4 | ¿El piloto está validado jurídicamente y la ARCI corresponde? | No implementar motores |
| G3 | Etapa 6 | ¿Los motores funcionan juntos y el informe es útil? | Corregir motores, no ampliar corpus |
| G4 | Etapa 7 | ¿La calidad es suficiente? | Iterar; no escalar |
| G5 | Etapa 8 | ¿El corpus completo es viable? | Limitar alcance declarado |

## Registro de riesgos

| Riesgo | Prob. | Impacto | Mitigación |
|---|---|---|---|
| La codificación deóntica no captura bien las normas | Media | Alto | Prototipo temprano; ADR revisable; validación jurídica |
| Cuantificadores hacen Z3 inviable | Media | Alto | Modo escenarios finitos; presupuesto; medición |
| Parser del BOE frágil | Alta | Medio | Fixtures, verificación literal, muestreo |
| La IA inventa contenido jurídico | Alta | Alto | Propuestas separadas; validación obligatoria; fuente |
| El universo `Q` es incompleto | Alta | Medio | Generación t-wise; revisión; declarar límites |
| Exceso de falsos positivos | Media | Alto | Evaluación en Etapa 7; triaje jurídico |
| Deriva de alcance | Media | Medio | Puertas G1–G5; etapas cerradas |
| Pérdida de trazabilidad al escalar | Media | Alto | Esquema obligatorio; tests de integridad |
| ARCI desactualizada | Alta | Alto | Manifiesto de versión; G10; revisión |
| Relaciones de competencia mal declaradas | Media | Alto | Registro R; fundamento y revisión |
| Complejidad del procedimiento | Alta | Alto | Modelo por fases; piloto acotado |
| Corpus histórico incompleto | Media | Medio | Declarar cobertura; no suplir con suposiciones |

## Definición de «hecho» (Definition of Done)

Una tarea está hecha cuando:

1. El código pasa tests y lint.
2. La documentación afectada está actualizada.
3. Hay evidencia de prueba (test o informe).
4. Los supuestos nuevos están registrados.
5. El cambio está commiteado con mensaje descriptivo.
6. No se ha introducido una conclusión jurídica automática.

## Estado actual

- [x] Documentación inicial (Etapa 0)
- [x] Objetivo principal y Adenda 1
- [x] Registro de jerarquía, rango y competencia
- [x] Fundamentos de jerarquía normativa
- [x] Flujo Git Flow documentado
- [x] ADR iniciales
- [x] Plantillas y esquemas de norma, disposición e infracción
- [x] `AGENTS.md` de raíz y documentación
- [ ] Etapa 1 · entorno y prototipo
- [ ] Etapa 2 · corpus y ARCI
- [ ] Etapa 3 · esquema, vocabulario y registro
- [ ] Etapa 4 · bloque piloto
- [ ] Etapa 5 · motores
- [ ] Etapa 6 · análisis global
- [ ] Etapa 7 · evaluación
- [ ] Etapa 8 · corpus completo
- [ ] Etapa 9 · Prolog y Lean

## Preparado para comenzar

La Etapa 1 puede iniciarse sin los textos legales, usando disposiciones sintéticas. La Etapa 2 queda bloqueada hasta que el usuario aporte las fuentes.

Durante la Etapa 0 se commitea directamente sobre la rama principal. Git Flow se activa al inicio de la Etapa 1 ([14 · Flujo de trabajo](./14-flujo-git-flow.md)).

La comprobación de que la definición está cerrada se mantiene en [15 · Matriz de requisitos](./15-matriz-de-requisitos.md).
