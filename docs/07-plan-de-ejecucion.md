# 07 · Plan de ejecución

El plan fundacional ordena el trabajo en nueve etapas. Aquí se concretan objetivos, entregables, criterios de salida y puertas de decisión.

> **Regla maestra:** no se construye toda la aplicación de una vez. Primero arquitectura, representación formal y prototipo; después cada motor por separado; solo entonces se amplía el corpus.

## 0. Resumen

| Etapa | Contenido | Tamaño | Depende de | Puerta |
|---|---|---|---|---|
| 0 | Documentación y decisiones iniciales | S | — | — |
| 1 | Entorno Python + Z3 y prototipo | M | 0 | G1 |
| 2 | Corpus BOE de las dos normas | L | 1 | G1 |
| 3 | Esquema y vocabulario | M | 1 | G2 |
| 4 | Bloque piloto formalizado | L | 2, 3 | G2 |
| 5 | Seis motores | L | 4 | G3 |
| 6 | Análisis global del piloto | M | 5 | G3 |
| 7 | Evaluación y corrección | M | 6 | G4 |
| 8 | Extensión al corpus completo | XL | 7 | G5 |
| 9 | Valoración de Prolog y Lean | S | 8 | G5 |

Tamaño relativo: S (días), M (semanas), L (varias semanas), XL (fase completa). No son estimaciones de calendario.

## Etapa 0 · Documentación y decisiones iniciales

**Estado:** completada.

**Entregables**

- Visión, alcance y arquitectura.
- Modelo formal y motores definidos.
- Plan de ejecución y criterios de rigor.
- ADR iniciales.
- Plantillas y esquema en borrador.

**Criterio de salida**

- El conjunto documental es coherente y permite empezar a codificar sin decisiones estructurales abiertas.

## Etapa 1 · Entorno Python + Z3 y prototipo

**Objetivo:** demostrar que la representación elegida funciona en Z3 con un conjunto mínimo.

**Tareas**

1. Crear el esqueleto del repositorio y el entorno (Python, `z3-solver`, `pytest`, `ruff`, `mypy`).
2. Implementar el modelo de disposición mínimo y su validación.
3. Traducir 5–10 disposiciones **sintéticas** a Z3.
4. Implementar un comando `check` que detecte:
   - una contradicción sembrada;
   - una redundancia sembrada;
   - una implicación sembrada.
5. Medir tiempos y documentar la codificación.
6. Validar o corregir el ADR de representación deóntica.

**Entregables**

- Repositorio ejecutable.
- Prototipo con tests verdes.
- Informe breve de la codificación y sus límites.

**Criterio de salida (G1)**

- Los tres defectos sembrados se detectan con evidencia.
- El modelo es determinista y reproducible.
- No hay decisiones de representación sin documentar.

## Etapa 2 · Corpus de las dos normas

**Objetivo:** disponer de los textos oficiales estructurados y versionados.

**Tareas**

1. Recibir y almacenar los textos que aporte el usuario, con hash y manifiesto de origen.
2. Verificar que la transcripción coincide con el BOE antes de procesarla.
3. Parsear la estructura completa de ambas normas.
4. Normalizar a un esquema común.
5. Extraer y resolver referencias cruzadas (o marcarlas como no resueltas).
6. Registrar versiones y fechas de vigencia.
7. Verificar una muestra contra el BOE.

> Los textos no se descargan ni se generan por iniciativa del agente. La Etapa 2 no se inicia hasta que el usuario los aporte.

**Entregables**

- Corpus normalizado.
- Parser con fixtures.
- Manifiesto de fuentes.
- Informe de cobertura estructural.

**Criterio de salida**

- Estructura completa detectada.
- Muestra literal validada.
- Referencias no resueltas cuantificadas y justificadas.

## Etapa 3 · Esquema y vocabulario

**Objetivo:** fijar el lenguaje con el que se formaliza el piloto.

**Tareas**

1. Implementar el JSON Schema y los modelos `pydantic`.
2. Definir sorts, predicados, acciones y constantes del bloque piloto.
3. Definir axiomas de dominio y de puente iniciales.
4. Diseñar el registro de hipótesis y el flujo de revisión.
5. Seleccionar el bloque piloto.

**Entregables**

- Esquema validado.
- Vocabulario 0.1.
- Guía de formalización.

**Criterio de salida (G2, parte 1)**

- Toda fórmula del piloto puede expresarse con el vocabulario.
- No hay predicados sin definición ni tipos.

## Etapa 4 · Formalización del bloque piloto

**Objetivo:** producir un conjunto pequeño, validado por un jurista, que permita probar los motores.

**Selección del bloque**

Candidato principal: **velocidad** (límites, supuestos, excepciones y desarrollo reglamentario). Alternativas: prioridad de paso, señales, alcohol y drogas.

Criterios de selección:

1. Presencia clara en ley y reglamento.
2. Predicados cuantificables y comparables.
3. Excepciones y condiciones relevantes.
4. Relación de desarrollo reglamentario identificable.
5. Volumen abordable (20–40 disposiciones).

La elección definitiva se valida con criterio jurídico en esta etapa.

**Tareas**

1. Formalizar las disposiciones con asistencia de IA.
2. Revisar cada una y registrar hipótesis.
3. Validar el conjunto.
4. Construir la base Z3 y comprobar satisfacibilidad.
5. Documentar ambigüedades y decisiones.

**Entregables**

- Bloque piloto formalizado y validado.
- Registro de hipótesis.
- Base Z3 del piloto.
- Informe de formalización.

**Criterio de salida (G2)**

- 100 % de las disposiciones del bloque con texto, fórmula y revisor.
- Modelo satisfacible o insatisfacibilidad explicada.
- Aprobación jurídica explícita.

## Etapa 5 · Seis motores

**Objetivo:** implementar y probar cada motor por separado.

**Tareas**

1. Desarrollar A–F con API común y salida estructurada.
2. Crear fixtures con defectos sembrados por motor.
3. Probar casos positivos, negativos y límite.
4. Medir falsos positivos y falsos negativos.
5. Documentar limitaciones.

**Entregables**

- Seis motores.
- Batería de tests.
- Informe de evaluación por motor.

**Criterio de salida (G3)**

- Cada motor detecta sus defectos y no falla en el corpus de control.
- Los resultados incluyen evidencia reconstruible.
- Los seis motores pueden ejecutarse sobre la misma base sin interferencias.

## Etapa 6 · Análisis global del piloto

**Objetivo:** ejecutar el pipeline completo con una orden.

**Tareas**

1. Orquestar el pipeline y el bundle de reproducibilidad.
2. Ejecutar sobre el piloto.
3. Triar hallazgos con revisión jurídica.
4. Ajustar hipótesis y formalizaciones.
5. Medir tiempos y consultas.

**Entregables**

- Primer informe global del piloto.
- Lista triada de hallazgos.
- Métricas de ejecución.

**Criterio de salida**

- Informe reproducible.
- Hallazgos clasificados correctamente.
- Ningún lenguaje de invalidez.

## Etapa 7 · Evaluación de calidad

**Objetivo:** medir de verdad la capacidad del sistema antes de escalar.

**Tareas**

1. Sembrar un conjunto ciego de defectos en el piloto.
2. Medir precisión y exhaustividad.
3. Analizar falsos positivos y falsos negativos.
4. Revisar la calidad de las formalizaciones con un jurista independiente.
5. Corregir el modelo, el vocabulario y los motores.
6. Fijar umbrales de aceptación.

**Entregables**

- Informe de evaluación.
- Registro de correcciones.
- Umbrales definitivos.

**Criterio de salida (G4)**

- Se alcanzan los umbrales acordados.
- Los errores residuales están caracterizados.
- El equipo jurídico considera el piloto útil y comprensible.

## Etapa 8 · Extensión al corpus completo

**Objetivo:** formalizar y analizar el conjunto de las dos normas.

**Tareas**

1. Ampliar el vocabulario por bloques temáticos.
2. Formalizar progresivamente con revisión.
3. Ejecutar análisis por bloque y global.
4. Optimizar rendimiento y tamaño de `Q`.
5. Mantener la cobertura y la trazabilidad.

**Entregables**

- Corpus completo formalizado (o cobertura declarada).
- Informes globales.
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
| G2 | Etapa 4 | ¿El piloto está validado jurídicamente? | No implementar motores |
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
- [x] ADR iniciales
- [x] Plantillas y esquema en borrador
- [ ] Etapa 1 · entorno y prototipo
- [ ] Etapa 2 · corpus
- [ ] Etapa 3 · esquema y vocabulario definitivos
- [ ] Etapa 4 · bloque piloto
- [ ] Etapa 5 · motores
- [ ] Etapa 6 · análisis global
- [ ] Etapa 7 · evaluación
- [ ] Etapa 8 · corpus completo
- [ ] Etapa 9 · Prolog y Lean
